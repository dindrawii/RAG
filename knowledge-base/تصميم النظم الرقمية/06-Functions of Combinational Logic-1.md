# 06-Functions of Combinational Logic-1



## Page 1


Functions & Circuits of
Combinational Logic-1
دوال ودوائر المنطق التوافق ي
1
Lesson 6:


## Page 2


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed1
1. Combinational Logic Circuits
. Combinational Logic Circuits Combin
Combinational logic (time
time-independent logic
independent logic ) is a type of digital logic
) is a type of digital logic which is
which is implemented by Boolean circuits, where the output is a pure function
function of the present input only.الدوائر التوافقية
(الدوائر التوافقية(الدوائر المستقلة ز )الدوائر المستقلة زمنيا )هي نوع من الدوائر المنطقية
بلاهي نوع من الدوائر المنطقية
ةينايلوالب
يتلاوليانية ريغ ال لخدلا ىلع اهيف جرخلا دمتعيالتي
.يعتمد الخرج فيها على الدخل ال غير.
2


## Page 3


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed2
2. Sequential logic circuits.
. Sequential logic circuits.
In contrast, sequential logic is a type of logic circuit whose output
depends on the present value of its input signals and on the sequence
of past inputs.
في المقابل، الدوائر التتابعية هي نوع من الدوائر المنطقية
البولياني
ة التي يعتمد
الخرج فيها على الدخل الحالي باإلضافة الى تسلسل المدخالت السابقة.
3


## Page 4


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Half adder is a cc that can add two binary inputs.
الجامع النصفي هي دائرة توافقية تستطيع جمع عددين ثن
ائيين.
Half adder has two binary inputs (A and B) and two
binary outputs (Carry out and Sum).
للجامع النصفي دخالن ثنائيان(
A, B
)
، وخرجان ثنائيان(
S, Co
)
Half-Adder الجامع النصفي
Outputs
Inputs
A
B
C
out S
0
0
1
1
0
1
0
1
0
0
0
1
0
1
1
0
A
B
S
Cout
A
B
Cout
S
= A   B
A  𝐵+
𝐴B
Co =
S =
AB


## Page 5


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Full-Adder الجامع الكامل
Full adder is a cc that can add three bits.
الجامع الكامل هي دائرة توافقية تستطيع جمع ثالثة اعداد ث
نائية.
A full adder has three binary inputs (A, B, and Cin) and
two binary outputs (Cout and Sum).
للجامع الكامل ثالثة مداخل ثنائية(
A, B, Cin
)
، وخرجان ثنائيان(
S, Cout
)
Outputs
Inputs
A B
C
out
S
Cin
0
1
0
1
0
1
0
1
0
0
0
0
0
0
1
1
1
1
0
0
1
1
1
1
0
0
0
1
0
1
1
0
0
1
1
0
1
1
0
1
A
BCin
S
S
A
BCin
Cout
=AB + 𝐵𝐶+ AC
Cout
=
𝐴 𝐵𝐶+
𝐴B  𝐶+ A  𝐵 𝐶+ ABC
A
B
Cout
S
Cin
= A
B
C


## Page 6


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Full-Adder
يمكن تركيب الجامع الكامل
من دائرتي جامع نصفي كما موضح.
A full-adder can be constructed from two half adders as shown:
A
B
S
Cout
S
A
B
S
Cout
S
A
B
Sum =
(X)         C
(A      B)      C
Cout
Cin
= AB + (A  𝐵+  𝐴B )C
= AB + (A  𝐵+  𝐴B ) Ci
= ABCi +AB  𝐶𝑖+ A  𝐵Ci +  𝐴BCi
= ABCi +AB  𝐶i + ABCi +A  𝐵Ci + ABC+  𝐴BCi
= AB(C+
𝐶) + ACi (B+  𝐵) + BCi (A+
𝐴)
= AB+ ACi + BCi
X
AB
Y
= AB + (Y)


## Page 7


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Full-Adder
A
B
S
Cout
S
A
B
S
Cout
SExampleSolut
في الدائرة الموضحة، وضّح المخرجات الوسيطة
(مخرجات الجامع النصفي االول )والمخرجات النهائي ة
(
مخرجات الجامع النصفي الثاني، وبوابةOR
)
1
1
0
1
0
مخرجات الجامع النصفي االول:
S =1, Cout = 0.
1
0
1
Sum
Cout
مخرجات الجامع النصفي الثاني:
Sum =0, Cout = 1
خرج بوابةOR
:
Cout = 1


## Page 8


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Full-Adder
Outputs
Inputs
A B
C
out
S
Cin
0
1
0
1
0
1
0
1
0
0
0
0
0
0
1
1
1
1
0
0
1
1
1
1
0
0
0
1
0
1
1
0
0
1
1
0
1
1
0
1
A
B
S
Cout
S
A
B
S
Cout
S
1
1
0
1
0
1
0
1
Sum
Cout
Notice that the result from the previous example can be read directly
on the truth table for a full adder.
النتيجة في المثال السابق يمكن قراءتها مباشرة من جدول الحقيقة لدائرة الجامع
الكامل


## Page 9


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Parallel Adder جامع التوازي
لجمع عددين ثنائين، يتألف كل عدد منهما من بت واحدة :نستخدم جامع نصفي.
لجمع ثالثة اعداد ثنائية، يتألف كل عدد منهما من بت واحدة :نستخدم جامع كامل.
لجمع عددين ثنائيين يتألف كل عدد منهما من عدة بتات :
؟؟؟
لحسن الحظ، يمكن استخدام نفس الطريقة الرياضية المستخدمة في جمع ا العداد
متعددة االرقام(الخانات)؛
يتم جمع رقمي كل خانتين متكافئتين مع المحم ول من
جمع الخانتين السابقتين.
S0
C1
S1
C2
S2
S3
C3
COUT
Cin = 0


## Page 10


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
4-Bit Parallel Adder
الجامع المتوازي4
-
بت
في الجامع المتوازي يتم ربط عدة جوامع كاملة، وكل جامع يقوم بجمع بتي مرحلة
مع المحمول من المرحلة السابقة .
A B
S
Cout
Cin
A B
S
Cout
Cin
A B
S
Cout
Cin
A B
S
Cout
Cin
A1
B1
S1
Cin
S2
S3
C1
C2
C3
Cout
A2
B2
A3
B3
A0
B0
S0


## Page 11


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Adder Expansion تمديد الجامع
Cascading التعقيب
باستخدامm
جامع متوازي ذي سعةn
، يمكن تكوين جامع واحد كبير بسعةm x n
بتوظيف تقنية التعقيبCascading


## Page 12


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Parallel Subtractor الطارح المتوازي
بدال من تصميم دائرة طرح، سنقوم باجراء تعديل على دائرة الجامع المتو ازي
لتقوم بعملية الطرح.
A – B
= A + (-B)
=A + B’ + 1


## Page 13


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Comparators المقارن
المقارنcomparatorيقوم بمقارنة عددين ثنائيين، ويعطي نتيجة تتعلق بالع القة بينهما
(تساوي، ال تساوي )
او(تساوي، اكبر من، اصغر من.)
ابسط شكل للمقارن هو بوابةXNORExampleSolution
كيف يمكن اختبار تساوي عددين سعة كل منهما4بت؟


## Page 14


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Design of 1-bit Comparator
تصميم مقارن1
-
بت
سنقوم بتصميم مقارن لتحديد العالقة(يساوي، اكبر من، اصغر من )بين عددين ثنائيين
سعة كل واحد منهما1
-بت.
اوال سنقوم بعمل جدول حقيقةTTوفقا للمطلوب في التصميم
عدد المدخالت هي2
(الحظ ان كل بت تمثل مدخل )
ودعنا نسمهاA, B
دعنا نجعل للدائرة ثالثة مخرجات(
x, y, z
)
بحيث يدل كل خرج على احدى حاالت نتيجة
المقارنة، كتالي:
اذا كان االول اكبر من الثاني فان الخرجx
يكون1
،
وبقية المخارج تكون0
اذا كان االول اصغر من الثاني فان الخرجy
يكون1
،
وبقية المخارج تكون0
اذا كان االول يساوي الثاني فان الخرجz
يكون1
،
وبقية المخارج تكون0
دعنا اآلن نصمم جدول الحقيقة


## Page 15


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Design of 1-bit Comparator
تصميم مقارن1
-
بت
سنقوم بتصميم مقارن لتحديد العالقة(يساوي، اكبر من، اصغر من )بين عددين ثنائيين
سعة كل واحد منهما1
-بت.
Inputs
Outputs
A
B
X
A > B
Y
A < B
Z
A = B
0
0
0
1
1
0
1
1
0
0
1
0
0
1
0
0
1
0
0
1


## Page 16


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Design of 1-bit Comparator
تصميم مقارن1
-
بت
X = AB’
Y = A’B
Z = A’B’ + AB


## Page 17


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Designing of 2-bit Comparator
تصميم مقارن2
-
بت


## Page 18


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Designing of 2-bit Comparator
تصميم مقارن2
-
بت


## Page 19


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Designing of 2-bit Comparator
تصميم مقارن2
-
بت


## Page 20


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Designing of 2-bit Comparator
تصميم مقارن2
-
بت


## Page 21


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Designing of 2-bit Comparator
تصميم مقارن2
-
بت


## Page 22


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
4-bit Comparator
المقارن4
-
بت
Outputs
A1
A0
A2
A3
B1
B0
B2
B3
Cascading
inputs
COMP
A = B
A < B
A > B
A = B
A < B
A > B
0
0
3
3
A
A
The IC shown is the
4-bit 74LS85.


## Page 23


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Comparators Expansion تمديد المقارنات
يمكن تمديد سعة المقارن باستخدام التعقيبcascading
المقارن ذو الرتبة االدنى تثبت فيه القيمة1
عند الدخل“A=B”
Outputs
A1
A0
A2
A3
B1
B0
B2
B3
COMP
A = B
A < B
A > B
A = B
A < B
A > B
0
0
3
3
A
A
A5
A4
A6
A7
B5
B4
B6
B7
+5.0 V
COMP
A = B
A < B
A > B
A = B
A < B
A > B
0
0
3
3
A
A
LSBs
MSBs


## Page 24


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoder مفكك الشفرة
المفكك(فاك الشفرة )
Decoder
يختبر ظهور
نمط
ثنائي معين على مداخله.
أدناه يظهر مفككان بسيطان، كالهما يختبر وجود الشفرة الثنائية0011
،
أحداهما ذو خرج
ذو تفعيل عاليactive high، واآلخر ذو تفعيل منخفضactive low
A1
A0
A2
A3
X
Active HIGH decoder for 0011
A1
A0
A2
A3
X
Active LOW decoder for 0011


## Page 25


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoders
A0 = 0
A1 = 1
A2 = 0
A3 = 1
1
افترض ان خرج مفكك الشفرة ادناه كان1
،
ما هي
itseuQمدخالته؟


## Page 26


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
n-to-2
n  Decoders
إحدى أكثر الدوال الرقمية شهرة واستخداما هي دوالn-to-2n decoders


## Page 27


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
2-to-4 Decoder


## Page 28


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Active High and Active Low output Decoders
المفككات ذوات الخرج ذي التفعيل العالي، وذوات الخرج ذي التفعيل المنخفض
•
نالحظ دائما انه مهما كان عدد المخارجoutputs
،في اي مفكك شفرة
فدائما يوجد خرج واحد فقط يأخذ قيمة مختلفة وهذا يكون هو الخرج
المفعل.
•
لو كان مفكك الشفرة بخرج ذي تفعيل مرتفعActive high output
فان الخرج المفعل تكون قيمته1
وبقية المخارج تكون0.
•
أما لو كان مفكك الشفرة بخرج ذي تفعيل منخفضActive low
output
فان الخرج المفعل تكون قيمته0
وبقية المخارج تكون1.


## Page 29


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Active High and Active Low output Decoders
المفككات ذوات الخرج ذي التفعيل العالي، وذوات الخرج ذي التفعيل المنخفض
•جدول الحقيقة أدناه يوضح دالة مفكك شفرة ذو خرج ذي تفعيل من
خفض
•الشكل ادناه يوضح الطريقة التي يرسم بها مفكك الشفرة ذو الخ رج ذي
التفعيل المنخفض


## Page 30


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
3-to-8 Decoder and 4-to-16 Decoder


## Page 31


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoder with High Enable input


## Page 32


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoder with Low Enable input


## Page 33


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoders
Bin/Dec
A0
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
4-bit binary
input
Decimal
outputs
A1
A2
A3
1
1
0
1
1
1
1
1
1
1
1
1
1
1
0
1
1
1
1
1Question
For the input shown,
what is the output?


## Page 34


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoders
Bin/Dec
A0
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
4-bit binary
input
Decimal
outputs
A1
A2
A3
1
1
0
1
1
1
1
1
1
1
1
1
1
1
0
1
1
1
1
1Question
For the input shown,
what is the output?


## Page 35


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Decoders
الشريحة التكاملية74HC154
هي مفكك شفرة
4-to16 decoder
.
ذات خرج ذو تنشيط
منخفضactive low outputs
، ومدخلي
تفعيل ذوا تنشيط منخفضactive low
Enable
(CS1, CS2)
CS2
A1
A0
A2
A3
15
12
13
14
1
2
3
4
9
10
11
5
6
7
8
0
&
4
8
1
2
CS1
X/Y
EN
74HC154


## Page 36


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed