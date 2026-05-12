# 07-Functions of Combinational Logic-2



## Slide 1


Lesson 7:

Functions and Circuits of Combinational Logic-2دوال ودوائر المنطق التوافقي 2


## Slide 2


Summary

Decoder


## Slide 3


Summary

Decoder

Construct a 5-to-32 decoder from two 74HC154 decoders


## Slide 4


Summary

Decoder

Construct a 5-to-32 decoder from two 74HC154 decoders
Solution:


## Slide 5


Summary

Binary to 7-segment Decoderالمفكك الثنائي الى سباعي-الجزيئات

Another useful decoder is the 74LS47. This is a BCD-to-seven segment display with active LOW outputs.


## Slide 6


Summary

BCD to 7-segment Decoder

كون جدول الحقيقة لدالة مفكك الشفرة 74LS47  (BCD to 7-segment Decoder)


## Slide 7


BCD to 7-segment Decoder

كون جدول الحقيقة لدالة مفكك الشفرة 74LS47  (BCD to 7-segment Decoder)


## Slide 8


Summary

Encoders المشفرات (المرمزات)

في المشفر Encoder يتم  تفعيل اشارة دخل واحدة من مداخل عديدة، وكل اشارة مفعلة في الدخل تعطي خرج من عدة بتات. أدناه مثال لمشفر عشري الى ثنائي.

1

1

0

0


## Slide 9


Summary

Encoders المشفرات (المرمزات)

في المشفر Encoder يتم  تفعيل اشارة دخل واحدة من مداخل عديدة، وكل شارة مفعلة في الدخل تعطي خرج من عدة بتات. أدناه مثال لمشفر عشري الى ثنائي.

1

1

0

0


## Slide 10


Summary

Encoders المشفرات (المرمزات)

في المشفر Encoder يتم  تفعيل اشارة دخل واحدة من مداخل عديدة، وكل شارة مفعلة في الدخل تعطي خرج من عدة بتات. أدناه مثال لمشفر عشري الى ثنائي.

1

1

0

0


## Slide 11


Summary

Encoders

الشريحة التكاملية 74HC147 هي مثال لمشفر عشري-الى-ثنائي. للشريحة تسعة مداخل ذات تفعيل منخفض، وتقوم بتحويل الدخل المفعل الى خرج ثنائي ذي تفعيل منخفض.

اذا تم تفعيل اكثر من دخل على مداخل الشريحة 74HC147 فسيتم انتخاب الدخل الذي يعطي ناتج اكبر. مثال: اذا تم تفعيل الدخل (3) والدخل (7) فان الشريحة ستهمل الدخل (3) وتعتبر ان الدخل المفعل هو (7) فقط.
هذه النوع من المشفرات يسمى بمشفر الاولوية priority encoder

Decimal input

BCD output

GND

VCC

74HC147


## Slide 12


Summary

Encoders

VCC

BCD complement of key press

Keyboard encoder

HPRI/BCD

74HC147

مثال لاستخدام الشريحة 74HC147 في لوحة مفاتيح لتحويل ضغطة اي مفتاح لعدد ثنائي مكافيء.
لاحظ ان خرج الشريحة ذو تفعيل منخفض، ولذا فان الخرج سيكون المكمل للعدد الثنائي المقابل للمفتاح المضغوط


## Slide 13


Summary

Code convertersمحول الشفرات

هناك العديد من انواع محولات الشفرة. يمكن مثلا التحويل بين شفرة الكود الثنائي والكود الرمادي Gray كما في الجدول أدناه


## Slide 14


Summary

Code convertersمحول الشفرات

ادناه مثالان لمحولا شفرة؛ الاول محول شفرة ثنائي-الى-رمادي binary-to-Gray، والثاني رمادي-الى-ثنائي Gray-to-binary

Example

Show the conversion of binary 0111 to Gray and back.

Solution

0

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

0

1

1

1

B1

B2

B3

B0

G0

G1

G2

G3

B1

B2

B3

B0

G0

G1

G2

G3

Gray-to-Binary

Binary-to-Gray


## Slide 15


Summary

Code convertersمحول الشفرات

تمرين: حاول تصميم محولي شفرات باربعة بتات لكل من:
Code converter Binary-to-Gray 
Gray-to-Binary code converter
الشكلين ادناه يوضحان التصميم. حاول الوصول لنفس النتيجة


## Slide 16


يقوم الناخبMUX  باختيار خط بيانات واحد من خطين أو أكثر من خطوط ادخال البيانات Data inputs ويقوم بتوجيه البيانات الى الخط المحدد في الإخراج Data output. يتم تحديد خط البيانات المنتخب بواسطة منتخبات البيانات Data select.

Summary

Multiplexerالناخب (المجمع)

Data 
select

Data 
inputs

Data 
output

D1

D0

D2

D3

S1

S0

1

0

Question

Which data line is selected if S1S0 = 10?


## Slide 17


الناخب 2-to-1 Mux له دخلا بيانات data inputs، ودخل واحد للاختيار data select، وخرج واحد data output

Summary

2-to-1 Multiplexer


## Slide 18


Summary

Design of 2-to-1 Multiplexer


## Slide 19


Summary

Design of 2-to-1 Multiplexer

Q = S’y + Sx


## Slide 20


Summary

4-to-1 Multiplexer


## Slide 21


Mux Design Example

Construct a 8-1 Mux with two 4-1 Mux and one 2-1 Mux
كون 8-1 Mux باستخدام اثنين من 4-1 Mux وواحد 2-1 Mux


## Slide 22


Mux Design Example

نفذ الدالة f(x,y,z) = x’yz’ + xy’z + xyz’ باستخدام 8-1 Mux

يمكن ان نعبر عن الدالة بهذه الطريقة:


## Slide 23


الموزع DMUX يقوم بعكس عملية الناخب، حيث يوجه البيانات الآتية من مدخل البيانات الوحيد single data input الى واحد من عدة مخارج بيانات multiple data outputs بناء على قيمة منتخبات البيانات data selectors 
الموزع يكون له دخل بيانات واحد (1) و 2n مخرج بيانات، و n منتخب بيانات

Summary

Demultiplexerالموزع


## Slide 24


سنقوم بتصميم 1-to-4 DMUX
الموزع يكون له دخل بيانات واحد (1) و 4 مخارج بيانات، و 2 منتخب بيانات

Summary

Design of Demultiplexerالموزع


## Slide 25


Summary

Design of Demultiplexerالموزع

Y0= S1’ S0’  A

Y1= S1’ S0   A

Y2= S1  S0’  A

Y3= S1  S0   A


## Slide 26


_No readable text found on this slide._


## Slide 27


1. For the full-adder shown, assume the input bits are as shown with A = 0, B = 0, Cin = 1. The Sum and Cout will be
	a. Sum = 0 Cout = 0
	b. Sum = 0 Cout = 1
	c. Sum = 1 Cout = 0 
	d. Sum = 1 Cout = 1

© 2008 Pearson Education

Quiz

0

1

0

Sum

Cout


## Slide 28


2. The output will be LOW if
	a. A < B
	b. A > B

	c. both a and b are
	    correct
	d. A = B

© 2008 Pearson Education

Quiz

A1
B1

A2
B2

A3
B3

A4
B4

Output


## Slide 29


3.  If you expand two 4-bit comparators to accept two 8-bit numbers, the output of the least significant comparator is
	a. equal to the final output

	b. connected to the cascading inputs of the most  
                significant comparator

	c. connected to the output of the most significant 
                comparator
	d. not used

© 2008 Pearson Education

Quiz


## Slide 30


4. Assume you want to decode the binary number 0011 with an active-LOW decoder. The missing gate should be
	a. an AND gate
	b. an OR gate
	c. a NAND gate
	d. a NOR gate

© 2008 Pearson Education

Quiz

A1

A0

A2

A3

X

?


## Slide 31


5. Assume you want to decode the binary number 0011 with an active-HIGH decoder. The missing gate should be
	a. an AND gate
	b. an OR gate
	c. a NAND gate
	d. a NOR gate

© 2008 Pearson Education

Quiz

A1

A0

A2

A3

X

?


## Slide 32


6. The 74138 is a 3-to-8 decoder. Together, two of these ICs can be used to form one 4-to-16 decoder. To do this, connect 
	a. one decoder to the LSBs of the input; the other 	 	    decoder to the MSBs of the input
	b. all chip select lines to ground
	c. all chip select lines to their active levels
	d. one chip select line on each decoder to the input MSB

© 2008 Pearson Education

Quiz


## Slide 33


7. The decimal-to-binary encoder shown does not have a zero input. This is because

	a. when zero is the input,
 	    all lines should be LOW
	b. zero is not important

	c. zero will produce 
	    illegal logic levels

	d. another encoder is used
	    for zero

© 2008 Pearson Education

Quiz

A1

A0

A2

A3

1

2

3

4

5

6

7

8

9


## Slide 34


8. If the data select lines of the MUX are S1S0 = 11, the output will be
	a. LOW
	b. HIGH
	c. equal to D0
	d. equal to D3

© 2008 Pearson Education

Quiz

Data 
select

Data 
inputs

Data 
output

D1

D0

D2

D3

S1

S0