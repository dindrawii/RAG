from dotenv import load_dotenv
from chromadb import PersistentClient
from litellm import completion
from pydantic import BaseModel
from pathlib import Path
from openai import OpenAI
import time


load_dotenv(override=True)

MODEL = "openai/gpt-4.1-nano"
EMBEDDING_MODEL = "text-embedding-3-small"

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = str(BASE_DIR / "preprocessed_db")

collection_name = "docs"

RETRIEVAL_K = 8
FINAL_K = 6

openai_client = OpenAI()

SYSTEM_PROMPT = """
You are a knowledgeable, friendly assistant representing the company Insurellm.
You are chatting with a user about Insurellm.

Your answer will be evaluated for accuracy, relevance and completeness, so make sure it only answers the question and fully answers it.

If the answer is not in the provided context, say that you don't know based on the available context.

For context, here are specific extracts from the Knowledge Base that might be directly relevant to the user's question:

{context}

With this context, please answer the user's question. Be accurate, relevant and complete.
"""


class Result(BaseModel):
    page_content: str
    metadata: dict


def normalize_text(value) -> str:
    """
    Convert Chroma document values into safe plain text.
    Handles strings, lists, tuples, dicts, and None.
    """

    if value is None:
        return ""

    if isinstance(value, str):
        return value

    if isinstance(value, (list, tuple)):
        return "\n".join(normalize_text(item) for item in value)

    if isinstance(value, dict):
        return "\n".join(
            f"{key}: {normalize_text(val)}"
            for key, val in value.items()
        )

    return str(value)


def normalize_question(message) -> str:
    """
    Convert Gradio input into a normal string.
    Handles plain strings and Gradio multimodal list format.
    """

    if isinstance(message, str):
        return message.strip()

    if isinstance(message, list):
        texts = []

        for item in message:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    texts.append(str(item.get("text", "")))
                elif "text" in item:
                    texts.append(str(item.get("text", "")))
            elif isinstance(item, str):
                texts.append(item)

        return " ".join(texts).strip()

    if isinstance(message, dict):
        if "text" in message:
            return str(message["text"]).strip()
        return str(message).strip()

    return str(message).strip()


print("DB_NAME:", DB_NAME)
print("DB exists:", Path(DB_NAME).exists())

chroma = PersistentClient(path=DB_NAME)

try:
    collection = chroma.get_collection(collection_name)
except Exception as e:
    raise RuntimeError(
        f"Could not find Chroma collection '{collection_name}' in {DB_NAME}. "
        f"Check your DB path or rebuild the vector database."
    ) from e

print("Collection name:", collection_name)
print("Collection count:", collection.count())


def fetch_context_unranked(question: str) -> list[Result]:
    """
    Retrieve chunks from Chroma using the same OpenAI embedding model
    used when the vector database was created.
    """

    question = normalize_question(question)

    print("\n========== FETCH_CONTEXT_UNRANKED ==========")
    print("Question:", question)
    print("DB_NAME:", DB_NAME)
    print("DB exists:", Path(DB_NAME).exists())
    print("Collection count:", collection.count())

    if collection.count() == 0:
        print("WARNING: Collection is empty. No RAG chunks can be retrieved.")
        print("===========================================\n")
        return []

    query_embedding = openai_client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=question,
    ).data[0].embedding

    print("Embedding length:", len(query_embedding))

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=RETRIEVAL_K,
        include=["documents", "metadatas", "distances"],
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    print("Documents returned:", len(documents))
    print("Distances:", distances)

    chunks = []

    for i, (document, metadata) in enumerate(zip(documents, metadatas), start=1):
        text = normalize_text(document)

        print(f"\n--- Retrieved raw document {i} ---")
        print("Type:", type(document))
        print("Metadata:", metadata)
        print("Preview:", text[:300])

        if not text.strip():
            print("Skipped because text is empty.")
            continue

        chunks.append(
            Result(
                page_content=text,
                metadata=metadata or {},
            )
        )

    print("Chunks returned from unranked:", len(chunks))
    print("===========================================\n")

    return chunks


def fetch_context(question: str, history: list[dict] | None = None) -> list[Result]:
    """
    Simple reliable retrieval.
    No query rewrite.
    No reranking.
    """

    question = normalize_question(question)

    try:
        chunks = fetch_context_unranked(question)
        print(f"[fetch_context] Retrieved {len(chunks)} chunks")
        return chunks[:FINAL_K]

    except Exception as e:
        print("\n========== FETCH CONTEXT ERROR ==========")
        print(type(e).__name__)
        print(repr(e))
        print("=========================================\n")
        return []


def make_rag_messages(
    question: str,
    history: list[dict],
    chunks: list[Result],
) -> list[dict]:
    """
    Build messages for the final RAG answer.
    """

    question = normalize_question(question)

    context = "\n\n".join(
        f"Extract from {chunk.metadata.get('source', 'the knowledge base')}:\n"
        f"{normalize_text(chunk.page_content)}"
        for chunk in chunks
    )

    if not context.strip():
        context = "No relevant context was retrieved from the knowledge base."

    system_prompt = SYSTEM_PROMPT.format(context=context)

    return (
        [{"role": "system", "content": system_prompt}]
        + history
        + [{"role": "user", "content": question}]
    )


def build_context_display(chunks: list[Result]) -> str:
    """
    Build markdown for the website's Relevant Context panel.
    """

    if not chunks:
        return "No chunks retrieved."

    context_display = ""

    for i, chunk in enumerate(chunks, start=1):
        source = chunk.metadata.get("source", "unknown source")
        text = normalize_text(chunk.page_content)

        context_display += f"### Chunk {i}\n"
        context_display += f"**Source:** {source}\n\n"
        context_display += text[:1200]

        if len(text) > 1200:
            context_display += "\n\n... [truncated]"

        context_display += "\n\n---\n\n"

    return context_display


def extractive_fallback_answer(question: str, chunks: list[Result]) -> str:
    """
    Lightweight fallback answer if the LLM call fails.
    """

    question = normalize_question(question)

    if not chunks:
        return (
            "I couldn't find enough relevant context to answer that question. "
            "Please check whether the Chroma database contains documents."
        )

    keywords = {
        token.strip("?.!,:;()[]{}\"'").lower()
        for token in question.split()
        if len(token.strip("?.!,:;()[]{}\"'")) > 3
    }

    scored_sentences = []

    for chunk in chunks:
        text = normalize_text(chunk.page_content).replace("\n", " ")

        for sentence in text.split(". "):
            normalized = sentence.lower()
            score = sum(1 for keyword in keywords if keyword in normalized)

            if score > 0:
                scored_sentences.append(
                    (
                        score,
                        sentence.strip(),
                        chunk.metadata.get("source", ""),
                    )
                )

    if not scored_sentences:
        best = chunks[0]
        snippet = normalize_text(best.page_content).strip().replace("\n", " ")

        return (
            f"Based on the retrieved context from "
            f"{best.metadata.get('source', 'the knowledge base')}: "
            f"{snippet[:500]}"
        )

    scored_sentences.sort(key=lambda item: item[0], reverse=True)

    top_sentences = []
    seen = set()

    for _, sentence, source in scored_sentences:
        if sentence in seen:
            continue

        seen.add(sentence)

        if source:
            top_sentences.append(f"{sentence} ({source})")
        else:
            top_sentences.append(sentence)

        if len(top_sentences) >= 3:
            break

    return "Based on the retrieved context: " + " ".join(top_sentences)


def answer_question(
    question: str,
    history: list[dict] | None = None,
) -> tuple[str, list[Result]]:
    """
    Answer a user question using RAG.
    Returns:
    - answer
    - retrieved chunks
    """

    question = normalize_question(question)

    if history is None:
        history = []

    start = time.time()
    chunks: list[Result] = []

    try:
        chunks = fetch_context(question, history)
        mid = time.time()

        print("\n========== RETRIEVED CHUNKS ==========")

        if not chunks:
            print("No chunks retrieved.")

        for i, chunk in enumerate(chunks, start=1):
            source = chunk.metadata.get("source", "unknown source")
            text = normalize_text(chunk.page_content)

            # print(f"\n--- CHUNK {i} ---")
            # print(f"Source: {source}")
            # print(f"Length: {len(text)} characters")
            # print(text[:1000])

            if len(text) > 1000:
                print("... [truncated]")

        print("======================================\n")

        messages = make_rag_messages(question, history, chunks)

        response = completion(
            model=MODEL,
            messages=messages,
            timeout=45,
        )

        answer = response.choices[0].message.content.strip()

    except Exception as e:
        mid = time.time()
        print("\n========== ANSWER QUESTION ERROR ==========")
        print(type(e).__name__)
        print(repr(e))
        print("==========================================\n")
        answer = extractive_fallback_answer(question, chunks)

    end = time.time()

    print(
        f"[Insurellm] total={end - start:.2f}s, "
        f"fetch_context={mid - start:.2f}s, "
        f"answer_step={end - mid:.2f}s"
    )

    return answer, chunks