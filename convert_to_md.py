from pathlib import Path
import fitz  # PyMuPDF
from pptx import Presentation


INPUT_FOLDER = Path("input_files")
OUTPUT_FOLDER = Path("knowledge-base")

SUPPORTED_EXTENSIONS = {".pdf", ".pptx"}


def clean_text(text: str) -> str:
    """
    Basic cleanup for extracted text.
    Removes empty lines and extra spaces.
    """
    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:
        line = line.strip()
        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def convert_pdf_to_markdown(pdf_path: Path) -> str:
    """
    Convert a text-based PDF file to Markdown.
    """
    doc = fitz.open(pdf_path)

    markdown = [f"# {pdf_path.stem}\n"]

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text")
        text = clean_text(text)

        if text:
            markdown.append(f"\n## Page {page_number}\n")
            markdown.append(text)
        else:
            markdown.append(f"\n## Page {page_number}\n")
            markdown.append("_No readable text found on this page._")

    doc.close()

    return "\n\n".join(markdown)


def extract_text_from_shape(shape) -> str:
    """
    Extract text from a PowerPoint shape, including normal text boxes and tables.
    """
    texts = []

    if hasattr(shape, "text") and shape.text.strip():
        texts.append(shape.text.strip())

    if hasattr(shape, "has_table") and shape.has_table:
        rows = []

        for row in shape.table.rows:
            cells = []
            for cell in row.cells:
                cell_text = cell.text.strip().replace("\n", " ")
                cells.append(cell_text)

            rows.append(cells)

        if rows:
            header = "| " + " | ".join(rows[0]) + " |"
            separator = "| " + " | ".join(["---"] * len(rows[0])) + " |"

            body = []
            for row in rows[1:]:
                body.append("| " + " | ".join(row) + " |")

            table_markdown = "\n".join([header, separator] + body)
            texts.append(table_markdown)

    return "\n\n".join(texts)


def convert_pptx_to_markdown(pptx_path: Path) -> str:
    """
    Convert a PowerPoint .pptx file to Markdown.
    """
    presentation = Presentation(pptx_path)

    markdown = [f"# {pptx_path.stem}\n"]

    for slide_number, slide in enumerate(presentation.slides, start=1):
        markdown.append(f"\n## Slide {slide_number}\n")

        slide_texts = []

        for shape in slide.shapes:
            extracted_text = extract_text_from_shape(shape)

            if extracted_text:
                slide_texts.append(extracted_text)

        if slide_texts:
            markdown.append("\n\n".join(slide_texts))
        else:
            markdown.append("_No readable text found on this slide._")

    return "\n\n".join(markdown)


def get_output_path(input_file: Path) -> Path:
    """
    Build the matching output path while preserving the folder structure.

    Example:
    input_files/week1/lecture1.pdf
    becomes:
    markdown_output/week1/lecture1.md
    """
    relative_path = input_file.relative_to(INPUT_FOLDER)
    output_path = OUTPUT_FOLDER / relative_path
    output_path = output_path.with_suffix(".md")

    return output_path


def convert_file_to_markdown(file_path: Path):
    """
    Convert one PDF or PPTX file to Markdown.
    """
    suffix = file_path.suffix.lower()

    if suffix == ".pdf":
        markdown = convert_pdf_to_markdown(file_path)

    elif suffix == ".pptx":
        markdown = convert_pptx_to_markdown(file_path)

    else:
        print(f"Skipping unsupported file: {file_path}")
        return

    output_path = get_output_path(file_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")

    print(f"Converted: {file_path} -> {output_path}")


def main():
    if not INPUT_FOLDER.exists():
        print(f"Input folder does not exist: {INPUT_FOLDER}")
        return

    files = [
        file_path
        for file_path in INPUT_FOLDER.rglob("*")
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    if not files:
        print("No PDF or PowerPoint files found inside input_files or its subfolders.")
        return

    print(f"Found {len(files)} files to convert.\n")

    for file_path in files:
        try:
            convert_file_to_markdown(file_path)
        except Exception as error:
            print(f"Failed to convert: {file_path}")
            print(f"Error: {error}")
            print("-" * 60)

    print("\nDone.")


if __name__ == "__main__":
    main()