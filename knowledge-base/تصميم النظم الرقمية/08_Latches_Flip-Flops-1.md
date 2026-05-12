# 08_Latches_Flip-Flops-1



## Page 1


1
Latches and Flip-Flops(1)
Lesson 1:


## Page 2


Review: Basic Logic Gates ل ةعجارم ةيساسالا


## Page 3


Inventor سكاعلا


## Page 4


AND Gate فطعلا ةباوب


## Page 5


Multiple Inputs AND Gate لخادملا ةددعتم فطعلا ةباوب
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
NAND
"
0
" مكاحلا وه


## Page 6


NAND Gate ةيفنملا فطعلا ةباوب


## Page 7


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


## Page 8


OR Gate
"وأ"


## Page 9


Multiple Inputs OR Gate
"وأ" لخادملا ةددعتم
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
OR
NOR
“
1
" مكاحلا وه


## Page 10


NOR Gate
"وأ" ةيفنملا


## Page 11


Multiple Inputs OR Gate
"وأ" لخادملا ةددعتم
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


## Page 12


Complex Logic Functions
• The three basic logic functions AND, OR, and NOT can be combined to
form various other types of more complex logic functions, such as
comparison, arithmetic, code conversion, encoding, decoding, …
Logic diagram for a 4-stage look-ahead carry adder


## Page 13


Qt
A
B
C
X
Y
Z
Combinational Circuits and Sequential Circuits
ةيعباتتلارئاودلاو ةيقفاوتلا رئاودلا
•
لا تالخدملا ىلع اهيف جرخلا دمتعي ةيمقرلا رئاودلا نم عون يه
طقف ةيلاح.
•ةظفاح رصانع ىلع يوتحت ال ةيقفاوتلا ةرئادلا.
•
ا تالخدملا ىلع اهجرخ دمتعي يتلا ةيمقرلا رئاودلا نم عون يه
current stateةيمقرلا ةرئادلل
•تلا ةرئادلا
لسلس
ي
ةيعباتت
ةظفاحرصانعو.
X,Y,Z = f (A, B, C, …)
X,Y,Z = f (Qt,A, B, C, …)


## Page 14


Latch جالزملا
•
latch
(ةيئانث رارقتسالاbistable
)
(يئادتباbasic
) بوساحلا ةركاذ لاكشأ نم.
•
latch
1
0ددحم تقو يف. "
1
"
Set
"
0
"
Reset
.
latch
output ايروف
iputs ةقبطملا.
•
latch –هعون بسح-
one or two lnputs
،
two
outputs
complementary يناثلل.


## Page 15


S-R Latch
•جالزم SR
(Set-Reset) ةيساسألا عاونالا طسبا وه.
NOR
NAND
.
•
NOR
،
HIGH inputلوقنو ؛ "يلاع طشن"
active high
•
NAND
،
LOW inputلوقنو ؛ "ضفخنم طشن"
active low


## Page 16


Setting Active-HIGH S-R latch
When the latch is initially set (Q=1) and
applying ”1” to S input and ”0” to R input.
The active-HIGH S-R latch will be set when “1” is applied to S and ”0”
is applied to R.
0
When the latch is initially reset (Q=0) and
applying ”1” to S input and ”0” to R input.
0
0
1
0
1


## Page 17


Resetting Active-HIGH S-R latch
When the latch is initially set (Q=1) and
applying ”0” to S input and ”1” to R input.
The active-HIGH S-R latch will be reset when “0” is applied to S and
”1” is applied to R.
0
When the latch is initially reset (Q=0) and
applying ”0” to S input and ”1” to R input.
0
0
1
0
1


## Page 18


Set and Reset Active-HIGH S-R latch
To SET the latch (Q = 1), a HIGH
signal “1” is applied to the S
input and “0” is applied to R.
To RESET the latch (Q = 0), a HIGH
signal “1” is applied to the R input
and “0” is applied to S.
0
0


## Page 19


Stable Condition of Active-HIGH S-R latch
When the latch is initially set (Q=1) and
applying ”0” to both inputs.
The active-HIGH S-R latch is in a stable (latched) condition when both
inputs are LOW.
1
0
When the latch is initially reset (Q=0) and
applying ”0” to both inputs.
1
0
0
1
0
1


## Page 20


Invalid Condition of Active-HIGH S-R latch
The active-HIGH S-R latch will invalid state (Q = 0 and ത𝑄 = 0) when
both inputs are HIGH.
0
0


## Page 21


Truth Tale for an Active High S-R Latch
Inputs
Current
State
Output
Comment
S
R
Qt
Qt+1
ത𝑄t+1
0
0
0
0
1
No change, latch remains in the current state
0
0
1
1
0
No change, latch remains in the current state
0
1
0
0
1
Latch RESET
0
1
1
0
1
Latch RESET
1
0
0
1
0
Latch SET
1
0
1
1
0
Latch SET
1
1
0
1
1
Invalid condition
1
1
1
1
1
Invalid condition


## Page 22


Truth Tale for an Active High S-R Latch
Inputs
Output
Comment
S
R
Qt+1
ത𝑄t+1
0
0
Qt
ത𝑄t
No change, latch remains in the current state
0
1
0
1
Latch RESET
1
0
1
0
Latch SET
1
1
1
1
Invalid condition


## Page 23


Setting Active-LOW S-R latch
When the latch is initially set (Q=1) and
applying ”0” to ҧ𝑆 input and ”1” to ത𝑅 input.
The active-LOW S-R latch will be set when “0” is applied to ҧ𝑆 and ”1”
is applied to ത𝑅.
0
When the latch is initially reset (Q=0) and
applying ”0” to ҧ𝑆 input and ”1” to ത𝑅 input.
0
1
0
1
1
1


## Page 24


Resetting Active-LOW S-R latch
When the latch is initially set (Q=1) and
applying ”1” to ҧ𝑆 input and ”0” to ത𝑅 input.
The active-LOW S-R latch will be reset when “1” is applied to ҧ𝑆 and
”0” is applied to ത𝑅.
0
When the latch is initially reset (Q=0) and
applying ”1” to ҧ𝑆 input and ”0” to ത𝑅 input.
0
1
0
1
1
1


## Page 25


Set and Reset Active-LOW S-R latch
To SET the latch (Q = 1), a LOW
signal “0” is applied to the ҧ𝑆
input and “1” is applied to ത𝑅 .
To RESET the latch (Q = 0), a LOW
signal “1” is applied to the ത𝑅 input
and “0” is applied to ҧ𝑆 .
0
0


## Page 26


Stable Condition of Active-LOW S-R latch
When the latch is initially set (Q=1) and
applying ”1” to both inputs.
The active-LOW S-R latch is in a stable (latched) condition when both
inputs are HIGH.
1
0
When the latch is initially reset (Q=0) and
applying ”1” to both inputs.
1
0
0
1
0
1


## Page 27


Invalid Condition of Active-LOW S-R latch
The active-LOW S-R latch will enter invalid state (Q = 1 and ത𝑄 = 1)
when both inputs are LOW.
1
1


## Page 28


Truth Tale for an Active-LOW S-R Latch
Inputs
Current
State
Output
Comment
ҧ𝑆
ത𝑅
Qt
Qt+1
ത𝑄t+1
0
0
0
1
1
Invalid condition
0
0
1
1
1
Invalid condition
0
1
0
1
0
Latch SET
0
1
1
1
0
Latch SET
1
0
0
0
1
Latch RESET
1
0
1
0
1
Latch RESET
1
1
0
0
1
No change, latch remains in the current state
1
1
1
1
0
No change, latch remains in the current state
Truth Tale for an Active-LOW S-R Latch


## Page 29


Truth Tale for an Active LOW S-R Latch
Inputs
Output
Comment
ҧ𝑆
ത𝑅
Qt+1
ത𝑄t+1
0
0
1
1
Invalid condition
0
1
1
0
Latch SET
1
0
0
1
Latch RESET
1
1
Qt
ത𝑄t
No change, latch remains in the current state


## Page 30


_No readable text found on this page._