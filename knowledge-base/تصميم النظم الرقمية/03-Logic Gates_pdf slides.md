# 03-Logic Gates_pdf slides



## Page 1


l Rights Reserved
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. Al
Digital
Fundamentals
Tenth Edition
Floyd
Chapter 2
© 2008 Pearson Education
1


## Page 2


Logic Gates
ةيقطنملا تابوبلا
Lesson 3:


## Page 3


Basic Logic Gates ا
تاباوبل
ةيقطنملا
ةيساسالا
•مقر تالخدم ىلع ادج ةطيسب تايلمع ذفنت ةيمقر رئاود يه ةيساسالا ةيقطنملا تابوبلا
digital
inputs
(رثكا وا دحاو لخد)
(
0
1
)
(
0
1
).
•
A
،
B
،
C
،
...
X
،
Y
،
Z
تاجرخملا.
•م نوكتت ةيمقرلا ةزهجالا لكو ،يمقر ماظن يا تايدجبا لثمت ةيساسالا ةيقطنملا تابوبلا
ةنكمم ءانب ةدحو رغصأك ةيمقر.
A
B
X
C


## Page 4


The inverter performs the Boolean NOT operation. When the input is LOW, the
output is HIGH; when the input is HIGH, the output is LOW.
سكاعلا
ذفني
ةيلمعNOT
(ينايلوبلا). امدنع
نوكي
لخدلا
اضفخنم
حبصي
جرخلا،سكعلاو
سكعلاب.
The Inverter
A
X
Input
A
X
Output
LOW (0)
HIGH (1)
HIGH (1)
LOW(0)
The NOT operation (complement) is shown with an overbar.
Thus, the Boolean expression for an inverter is X = A.
ةيلمع رهظتNOT
(ا
ةلمكمل) يولع طيرشب.
X = A
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
سكاعلا ةباوب


## Page 5


The Inverter
A
X
Example waveforms:
A
X
A group of inverters can be used to form the 1’s complement
of a binary number:
Binary number
1
0
0
0
1
1
0
1
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
0
1
1
1
0
0
1’s complement
1
0


## Page 6


The AND gate produces a HIGH output when all inputs are
HIGH; otherwise, the output is LOW. For a 2-input gate,
the truth table is
Summary
The AND Gate
The AND operation is usually shown with a dot between the
variables but it may be implied (no dot). Thus, the AND
operation is written as X = A .B or X = AB.
Inputs
Output
A
B
X
0
0
0
0
1
0
1
0
0
1
1
1
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 7


Example waveforms:
A
B
X
Summary
The AND Gate
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
00000011
If the binary number 10100011 is ANDed with the mask 00001111,
what is the result?
10100011
00001111
By ANDing each two
equivalent position bits we get:


## Page 8


Multiple Inputs AND Gate
ةباوبAND
لخادملاA
B
C
D
X
0
0
0
0
0
0
0
0
1
0
0
0
1
0
0
0
0
1
1
0
0
1
0
0
0
0
1
0
1
0
0
1
1
0
0
0
1
1
1
0
1
0
0
0
0
1
0
0
1
0
1
0
1
0
0
1
0
1
1
0
1
1
0
0
0
1
1
0
1
0
1
1
1
0
0
1
1
1
1
1
•
AND
"
0
" مكاحلا وه
•
AND
د ديدحت نودب رثكا وا نيلخد.


## Page 9


The OR gate produces a HIGH output if any input is HIGH;
if all inputs are LOW, the output is LOW. For a 2-input gate,
the truth table is
Summary
The OR Gate
The OR operation is shown with a plus sign (+) between the
variables. Thus, the OR operation is written as X = A + B.
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
1
A
X
B
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 10


Summary
The OR Gate
A
B
X
Example waveforms:
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 11


Multiple Inputs OR Gate
“
OR
" لخادملا ةددعتم
A
B
C
D
X
0
0
0
0
0
0
0
0
1
1
0
0
1
0
1
0
0
1
1
1
0
1
0
0
1
0
1
0
1
1
0
1
1
0
1
0
1
1
1
1
1
0
0
0
1
1
0
0
1
1
1
0
1
0
1
1
0
1
1
1
1
1
0
0
1
1
1
0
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
1
1
•
ب باوب
ةORملا لخدلا
عفتر“
1
" مكاحلا وه


## Page 12


The NAND gate produces a LOW output when all inputs
are HIGH; otherwise, the output is HIGH. For a 2-input
gate, the truth table is
Summary
The NAND Gate
Inputs
Output
A
B
X
0
0
1
0
1
1
1
0
1
1
1
0
The NAND operation is shown with a dot between the
variables and an overbar covering them. Thus, the NAND
operation is written as X = A .B (Alternatively, X = AB.)
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
X
A
B


## Page 13


Summary
The NAND gate is particularly useful because it is a
“universal” gate – all other basic gates can be constructed
The NAND Gate
Example waveforms:
A
B
X
from NAND gates.
How would you connect a 2-input NAND gate
to form a basic inverter?
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
X
A
B


## Page 14


Multiple Inputs NAND Gate
لخادملاA
B
C
D
X
0
0
0
0
1
0
0
0
1
1
0
0
1
0
1
0
0
1
1
1
0
1
0
0
1
0
1
0
1
1
0
1
1
0
1
0
1
1
1
1
1
0
0
0
1
1
0
0
1
1
1
0
1
0
1
1
0
1
1
1
1
1
0
0
1
1
1
0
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
1
0
•
AND
NAND
"
0
" مكاحلا وه


## Page 15


The NOR gate produces a LOW output if any input is
HIGH; if all inputs are HIGH, the output is LOW. For a
2-input gate, the truth table is
Summary
The NOR Gate
Inputs
Output
A
B
X
0
0
1
0
1
0
1
0
0
1
1
0
A
X
B
The NOR operation is shown with a plus sign (+) between
the variables and an overbar covering them. Thus, the NOR
operation is written as X = A + B.
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 16


Summary
The NOR Gate
Example waveforms:
A
B
X
The NOR operation will produce a LOW if any input is HIGH.
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 17


Multiple Inputs NOR Gate
"وأ"
لخادملا
A
B
C
D
X
0
0
0
0
1
0
0
0
1
0
0
0
1
0
0
0
0
1
1
0
0
1
0
0
0
0
1
0
1
0
0
1
1
0
0
0
1
1
1
0
1
0
0
0
0
1
0
0
1
0
1
0
1
0
0
1
0
1
1
0
1
1
0
0
0
1
1
0
1
0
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
•
OR
NOR
“
1
" مكاحلا وه


## Page 18


Summary
The XOR Gate
The XOR gate produces a HIGH output only when both
inputs are at opposite logic levels. The truth table is
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
0
A
X
B
The XOR operation is written as X = AB + AB.
Alternatively, it can be written with a circled plus sign
between the variables as X = A + B.
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 19


Summary
The XOR Gate
Example waveforms:
A
B
X
Notice that the XOR gate will produce a HIGH only when exactly one
input is HIGH.
If the A and B waveforms are both inverted for the above
waveforms, how is the output affected?
There is no change in the output.
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 20


Multiple Inputs XOR Gate
“
XOR
" لخادملا ةددعتم
A
B
C
D
X
0
0
0
0
0
0
0
0
1
1
0
0
1
0
1
0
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
1
0
1
0
0
1
1
0
0
0
1
1
1
1
1
0
0
0
1
1
0
0
1
0
1
0
1
0
0
1
0
1
1
1
1
1
0
0
0
1
1
0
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
1
0
•
ب باوب
ةXOR
1لا ددع ناك اذا"
1
" ايدرف لخدلا يف


## Page 21


Summary
The XNOR Gate
The XNOR gate produces a HIGH output only when both
inputs are at the same logic level. The truth table is
Inputs
Output
A
B
X
0
0
1
0
1
0
1
0
0
1
1
1
A
X
B
The XNOR operation shown as X = AB + AB. Alternatively,
the XNOR operation can be shown with a circled dot
.
between the variables. Thus, it can be shown as X = A
B.
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 22


Summary
The XNOR Gate
Example waveforms:
A
B
X
Notice that the XNOR gate will produce a HIGH when both inputs are the
same. This makes it useful for comparison functions.
If the A waveform is inverted but B remains the same, how is
the output affected?
The output will be inverted.
A
B
X
Floyd, Digital Fundamentals, 10th ed
© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Page 23


23


## Page 24


24


## Page 25


1. The truth table for a 2-input AND gate is
Inputs
Output
A
B
X
0
0
1
0
1
0
1
0
0
1
1
0
© 2008 Pearson Education
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
1
a.
b.
c.
d.
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
0
Inputs
Output
A
B
X
0
0
0
0
1
0
1
0
0
1
1
1


## Page 26


2. The truth table for a 2-input NOR gate is
a.
© 2008 Pearson Education
b.
c.
d.
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
0
Inputs
Output
A
B
X
0
0
0
0
1
0
1
0
0
1
1
1
Inputs
Output
A
B
X
0
0
1
0
1
0
1
0
0
1
1
0
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
1


## Page 27


3. The truth table for a 2-input XOR gate is
a.
© 2008 Pearson Education
b.
c.
d.
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
0
Inputs
Output
A
B
X
0
0
0
0
1
0
1
0
0
1
1
1
Inputs
Output
A
B
X
0
0
1
0
1
0
1
0
0
1
1
0
Inputs
Output
A
B
X
0
0
0
0
1
1
1
0
1
1
1
1


## Page 28


5. The symbol
is for a(n)
a. OR gate
b. AND gate
c. NOR gate
d. XOR gate
A
B
X
© 2008 Pearson Education


## Page 29


6. Alogic gate that produces a HIGH output only when
all of its inputs are HIGH is a(n)
a. OR gate
b. AND gate
c. NOR gate
d. NAND gate
© 2008 Pearson Education


## Page 30


7. The expression X = A + B means
a. A OR B
b. A AND B
c. A XOR B
d. A XNOR B
© 2008 Pearson Education


## Page 31


8.A2-input gate produces the output shown. (X represents
the output.) This is a(n)
a. OR gate
b. AND gate
c. NOR gate
d. NAND gate
A
B
X
© 2008 Pearson Education


## Page 32


9.A2-input gate produces a HIGH output only when the
inputs agree. This type of gate is a(n)
a. OR gate
b. AND gate
c. NOR gate
d. XNOR gate
© 2008 Pearson Education