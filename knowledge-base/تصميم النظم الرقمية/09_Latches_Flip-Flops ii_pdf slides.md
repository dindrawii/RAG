# 09_Latches_Flip-Flops ii_pdf slides



## Page 1


1
Latches and Flip-Flops(2)
Lesson 2:


## Page 2


Setting and Resetting Active-HIGH S-R latch
The active-HIGH S-R latch will be reset
when “0” is applied to S and ”1” is applied
to R.
0
0
1
The active-HIGH S-R latch will be set
when “1” is applied to S and ”0” is
applied to R.
0
0
1


## Page 3


Stable Condition and Invalid Condition of Active-
HIGH S-R latch
The active-HIGH S-R latch is in a stable
(latched) condition when both inputs are
LOW.
Q
Q’
The active-HIGH S-R latch will invalid state
(Q = 0 and ത𝑄 = 0) when both inputs are
HIGH.
(0+Q)’= Q’
(0+Q’)’= Q
0
0


## Page 4


Set and Reset Active-LOW S-R latch
To SET the latch (Q = 1), a LOW
signal “0” is applied to the ҧ𝑆
input and “1” is applied to ത𝑅 .
To RESET the latch (Q = 0), a LOW
signal “1” is applied to the ത𝑅 input
and “0” is applied to ҧ𝑆 .
1
1


## Page 5


Stable and Invalid Conditions of Active-LOW S-R
latch
The active-LOW S-R latch is in a stable
(latched) condition when both inputs are
HIGH.
The active-HIGH S-R latch will enter invalid
state (Q = 1 and ത𝑄 = 1) when both inputs
are LOW.
Q
Q’
(1.Q)’=Q’
(1.Q’)’=Q
1
1


## Page 6


Summary of S-R Latch
Inputs
Output
Comment
ҧ𝑆
ത𝑅
Qt+1 ത𝑄t+1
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
No change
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
No change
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
0
0
Invalid condition


## Page 7


J-K_Latch
•جالزمJ-K
R
-S
.
J وK هاندأ لكشلا يف حضوم وه امك.
•انه ةبوغرم ريغلا ةلاحلا نم صلختلا مت دقل:
J-K
toggled
Q=1
(
set
)
Q=0
(
reset
)،سكعلاب سكعلاو.
J
K
J
K


## Page 8


Truth Tale of J-K Latch
Inputs
Output
Comment
J
K
Qt+1
ത𝑄t+1
0
0
Qt
ത𝑄t
No change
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
ത𝑄t
Qt
Toggle


## Page 9


D Latch
•جالزمD
R
-S
K
-Jهاندأ لكشلا يف حضوم وه امك.
D
D
Inputs
Output
Comment
D
Qt+1
ത𝑄t+1
0
0
1
Latch RESET
1
1
0
Latch SET


## Page 10


T Latch
•جالزمT
R
-S
K
-Jهاندأ لكشلا يف حضوم وه امك.
T
T
Inputs
Output
Comment
T
Qt+1
ത𝑄t+1
0
Qt
ത𝑄t
No change
1
ത𝑄t
Qt
Latch Toggled
T


## Page 11


Gated Latch ةباوبلا جالزم
•ك كمتلا لخدم ىمسي يفاضإ لخدم ىلع يوتحت نأ نكمي ةقباسلا تاجالزملا عاونا لك
نيEN
لخدمل جالزملا بيجتسي ىتح اًعفترم نوكي نأ بجي يذلاو/تانايبلا لخادم.
R
S
EN
J
K
EN
T
EN


## Page 12


Truth Tables of all Gated Latches
EN
D
Qt+1
Comment
0
X
Qt
No change
1
0
0
RESET
1
1
1
SET
EN
S
R
Qt+1
0
X
X
Qt
No change
1
0
0
Qt
No change
1
0
1
0
Latch RESET
1
1
0
1
Latch SET
1
1
1
1
Invalid
EN
T
Qt+1
Comment
0
X
Qt
No change
1
0
Qt
No change
1
1
Q’t
Toggle
EN
J
K
Qt+1
0
X
X
Qt
No change
1
0
0
Qt
No change
1
0
1
0
Latch RESET
1
1
0
1
Latch SET
1
1
1
1
Toggle


## Page 13


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Latches
Determine the Q output for the
D latch, given the inputs shown.
EN
Q
D
Notice that the Enable is not active during these times, so
the output is latched.
Q
Q
D
EN
Example


## Page 14


Flip-Flop بالقلا
•بالقلاو جالزملا هباشتي ةماعلا ةفيظولا ةيحان نم. الالزملل نوكي ام برقأ وه بالقلا
تالخدملل هب بيجتسي يذلا تيقوتلا يف فلتخي نكلو ،ةباوبلا.
•
rising edge
falling edge
EN
ـلاclock
.


## Page 15


Positive and Negative edge triggered Flip Flop
•
positive-edge triggered Flip Flop
•
negative-edge triggered Flip Flop
D
Q
C
Q
(a) Positive edge-triggered
D
Q
C
Q
(b) Negative edge-triggered
Dynamic
input
indicator


## Page 16


Positive Edge Detector


## Page 17


جالزملل ةفاحلا فشاك ةفاضا
•جالزملل ةفاح فشاك ةرئاد ةفاضا دنع
Flip
Flop
•
ةبجوم ةدعاصلا
كعلاو ،
س سكعلاب س.
positive-edge triggered Flip Flop


## Page 18


Inputs
Comments
1
1
1
1
CLK
K
J
Outputs
1
Q
Q
Q0
Q0
Q0
Q0
0
SET
Toggle
0
0
0
0
0
1
RESET
No change
D flip flop
D flip flop
Positive-edge J-K flip flop


## Page 19


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Flip-flops
Determine the Q output for the J-K
flip-flop, given the inputs shown.
Example
CLK
Q
K
J
CLK
K
J
Q
Q
Notice that the outputs change on the leading edge of the clock.
Solution
Set
Toggle
Set
Latch


## Page 20


Flip-Flop Asynchronous Inputs
•
flip-flopsـلا لخدم عم ةنمازتم ريغ لخادم كلتمتclock
Qةطباهلا وا ةدعاصلا ةفاحلا راظتنا نودب لخادملا كلت ةلاحب ايروف رثأتي.
•
preset (PRE)
set
clear (CLR)
reset
asynchronous
active low
.
CLK
K
J
Q
Q
PRE
CLR


## Page 21


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Q
Flip-flops
Flip-flops
Determine the Q output for the J-K
flip-flop, given the inputs shown.
Example
CLK
K
J
Q
Q
PRE
CLR
Solution
Set
Toggle
Reset
Toggle
Set
Set
Reset
Latch
CLK
K
J
PRE
CLR
Example


## Page 22


_No readable text found on this page._