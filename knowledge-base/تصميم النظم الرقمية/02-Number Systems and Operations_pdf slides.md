# 02-Number Systems and Operations_pdf slides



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


Number Systems and
Operations
Lesson 2:


## Page 3


Outlines:
1. Decimal Numbers
2. Binary numbers and Operations
3. 1’s and 2’s Complement
4. Signed Binary Numbers and Operations
5. Hexadecimal Numbers
6. BCD Numbers
3


## Page 4


Summary
Decimal Numbers
With decimal system the above number can be expressed as the following
sum of products
(تابورضم عومجم)
:
9 x 1,000 + 2 x 100 + 4 x 10 + 5 x 1
or
(9 x 103) + (2 x 102) + (4 x 101) + (5 x 100)
9245
4


## Page 5


Summary
Decimal Numbers
Express the number 480.52 as the sum of
values of each digit.
480.52 = (4 x 102) + (8 x 101) + (0 x 100)
+ (5 x 10-1) + (2 x 10-2)
5


## Page 6


Summary
Decimal Numbers
The column weights of integer decimal numbers are powers
of ten that increase from right to left beginning with 100 =1:
…105 104 103 102 101 100.
For fractional decimal numbers, the column weights are
negative powers of ten that decrease from left to right:
. 10-1 10-2 10-3 10-4 …
6


## Page 7


Summary
Decimal Numbers
• The position of each digit in a number system is assigned a weight based on
the base of the system.
•ماظنلا ساسأل اقفو ًانزو ىطعُت يددع ماظن يا يف مقر لك ةناخ
• The base of decimal numbers is ten, because only ten symbols (0 through 9)
are used to represent any number.
•ساسأ
10
(
0
9
) ددع يا نع ريبعتلل.
7


## Page 8


Summary
Binary Numbers
• Binary has a base of two and uses the digits 0 and 1 to represent
quantities.
• The column weights of binary numbers are powers of two that
increase from right to left beginning with 20 =1:
…25 24 23 22 21 20.
• For fractional binary numbers, the column weights are negative
powers of two that decrease from left to right:
22 21 20. 2-1 2-2 2-3 2-4 …
8


## Page 9


Summary
Binary Numbers
A binary counting sequence for numbers
from zero to fifteen is shown.
0
0 0 0 0
1
0 0 0 1
2
0 0 1 0
3
0 0 1 1
4
0 1 0 0
5
0 1 0 1
6
0 1 1 0
7
0 1 1 1
8
1 0 0 0
9
1 0 0 1
10
1 0 1 0
11
1 0 1 1
12
1 1 0 0
13
1 1 0 1
14
1 1 1 0
15
1 1 1 1
Decimal
Number
Binary
Number
Notice the pattern of zeros and ones in
each column.
9


## Page 10


Summary
Binary Conversions
• Convert the binary number 100101.01 to decimal.
• Start by writing the column weights; then add the weights
that correspond to each 1 in the number.
25 24 23 22 21 20. 2-1 2-2
32 16 8 4 2 1 . ½ ¼
1 0 0 1 0 1. 0 1
32
+4
+1
+¼ = 37¼
10


## Page 11


Summary
Binary Conversions
Convert the decimal number 49 to binary.
49
2
24
1
12
0
3
0
6
0
1
1
0
1
You can convert decimal to any other base by repeatedly dividing by
the base.
11
هيلع ليوحتلا بولطملا ماظنلا ساسا ىلع ةيلاتتم ةمسق
ةمسقلا يقاوب
ةمسقلا جتاون
هليوحت دارملا يرشعلا ددعلا


## Page 12


Summary
You can convert a decimal fraction to binary by repeatedly
multiplying the fractional results of successive
multiplications by 2. The carries form the binary number.
Convert the decimal fraction 0.188 to binary by
repeatedly multiplying the fractional results by 2.
0.188 x 2 = 0.376
0.376 x 2 = 0.752
carry = 0
carry = 0
0.752 x 2 = 1.504
0.504 x 2 = 1.008
0.008 x 2 = 0.016
carry = 1
carry = 1
carry = 0
Answer = .00110 (for five significant digits)
MSB
Binary Conversions
12


## Page 13


Summary
Binary Addition
The rules for binary addition are
0 + 0 = 0
Sum = 0, carry = 0
0 + 1 = 1
1 + 0 = 0
1 + 1 = 10
Sum = 1, carry = 0
Sum = 1, carry = 0
Sum = 0, carry = 1
When an input carry = 1 due to a previous result, the rules
are
1 + 0 + 0 = 01
1 + 0 + 1 = 10
Sum = 1, carry = 0
Sum = 0, carry = 1
1 + 1 + 0 = 10
1 + 1 + 1 = 11
Sum = 0, carry = 1
Sum = 1, carry = 1
13


## Page 14


Summary
Binary Addition
Add the binary numbers 00111 and 10101 and show
the equivalent decimal addition.
0 1 1 1
00111
7
10101
21
11100
= 28
14


## Page 15


Summary
1’s Complement
The 1’s complement of a binary number is just the inverse
of the digits. To form the 1’s complement, change all 0’s to
1’s and all 1’s to 0’s.
For example, the 1’s complement of 11001010 is
00110101
In digital circuits, the 1’s complement is formed by using
inverters:
1
1
0
0
1
0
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
15


## Page 16


Summary
2’s Complement
The 2’s complement of a binary number is found by
adding 1 to the 1’s complement.
Recall that the 1’s complement of 11001010 is
00110101 (1’s complement)
To form the 2’s complement, add 1:
+1
00110110 )2’s complement)
16


## Page 17


Summary
Signed Binary Numbers
• There are several ways to represent signed binary numbers. In all cases, the
MSB
(تبلا
تاذ
نزولا
ربكالا)
in a signed number is the sign bit, that tells you if
the number is positive or negative.
• In computers, positive numbers are stored in true form (with a 0 for the sign
bit) and negative numbers are stored in 2’s complement form (with a 1 for
the sign bit).
For example, the positive number 58 is written using 8-bits as 00111010 (true form).
Sign bit
Magnitude bits
17


## Page 18


• Negative numbers are written as the 2’s complement of the corresponding
positive number.
• Show how to write the negative number -49 within 8-bits signed binary form
1- Get the positive of the number in binary with 8-bits :
4910 = 00110001
2- Get the first complement of the number of the 1st step


3- Add 1 to the number of the 2nd step
11001110 + 1 =
11001111
Summary
Signed Binary Numbers
1’s complement
Sign bit
Magnitude bits
18


## Page 19


Summary
Signed Binary Numbers
•نع ريبعتلل ةيئانثلا تاناخلا ددع سفن مادختسا بجي ةراشا وذ يئانث يددع ماظن يا يف
ددع يا.
•
magnitude هعم لماعتلا عقوتم
•نودب يئانث ماظنل
ةراشا
8-bits unsigned binary
وه هنعريبعتلا=28 - 1
255
•نودب يئانث ماظنل
ةراشا
ـبn
n-bits unsigned binary وه هنعريبعتلا نكمي ددعربكا نإف2n - 1
•وذ يئانث ماظنل
ةراشا
8-bits signed binary
127 =27 -1امنيب
وه بلاس رادقم ربكا=27
128
•وذ يئانث ماظنل
ةراشا
ـبn
8-bits signed binary
2n-1 -1امنيب
2n-1
19


## Page 20


Summary
Additions with Signed Numbers
• Rules for addition: Add the two signed numbers. Discard any final carries.
The result is in signed form.
• Examples:
00011110 = +30
00001111 = +15
00101101 = +45
00001110 = +14
11101111 = −17
11111111 = −1
11111000 = −8
11111101 = −3
111110111 = −9
Discard carry
20
+
+
+


## Page 21


Summary
Arithmetic Operations with Signed Numbers
01
01
10
000000 = +128
10000001 = −127
000001 = +129
10000001 = −127
000001 = −126
100000010 = +2
Note that if the number of bits required for the answer is
exceeded, overflow will occur. This occurs only if both
numbers have the same sign. The overflow will be
indicated by an incorrect sign bit.
Two examples are:
Wrong! The answer is incorrect
and the sign bit has changed.
Discard carry
21
+


## Page 22


Summary
Subtraction with Signed Numbers
100001111 = +15
Discard carry
00011110 = +30
11110001 = −15
Rules for subtraction: 2’s complement the subtrahend and
add the numbers. Discard any final carries. The result is in
signed form.
Repeat the examples done previously, but subtract:
00011110
00001110
11111111
00011111 = +31
00001110 = +14
00010001 = +17
100000111 = +7
Discard carry
11111111 = −1
00001000 = +8
(+30)
(+14)
(−1)
−00001111 –(+15) −11101111 –(−17)
−11111000 –(−8)
2’s complement subtrahend and add:
22


## Page 23


Summary
Hexadecimal Numbers
Hexadecimal uses sixteen characters to
represent numbers: the numbers 0 through 9
and the alphabetic characters A through F.
Hexadecimal is a weighted number system.
The column weights are powers of 16, which
increase from right to left.
0
0
0000
1
1
0001
2
2
0010
3
3
0011
4
4
0100
5
5
0101
6
6
0110
7
7
0111
8
8
1000
9
9
1001
10
A
1010
11
B
1011
12
C
1100
13
D
1101
14
E
1110
15
F
1111
Decimal Hexadecimal Binary
23
163 162 161 160.
4096 256 16 1 .
Column weights{


## Page 24


Summary
Hexadecimal Numbers
16
Express 1A2F16 in decimal.
Start by writing the column weights:
1
A
2
F
1(4096) + 10(256) +2(16) +15(1) = 670310
0
0
0000
1
1
0001
2
2
0010
3
3
0011
4
4
0100
5
5
0101
6
6
0110
7
7
0111
8
8
1000
9
9
1001
10
A
1010
11
B
1011
12
C
1100
13
D
1101
14
E
1110
15
F
1111
Decimal Hexadecimal Binary
24
163
162 161 160.


## Page 25


Summary
Hexadecimal Numbers
Express 670310 in hexadecimal.
25
6703
16هيلع ليوحتلا بولطملا ماظنلا ساسا ىلع ةيلاتتم ةمسق
ةمسقلا يقاوب
ةمسقلا جتاون
1A2F


## Page 26


Summary
Hexadecimal Binary Conversations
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
A
B
C
D
E
F
0000
0001
0010
0011
0100
0101
0110
0111
1000
1001
1010
1011
1100
1101
1110
1111
Decimal Hexadecimal Binary
Large binary number can easily be
converted to hexadecimal by grouping bits 4 at a
time from right to left and writing the equivalent
hexadecimal character.
Express 11001011000001110 2
in hexadecimal:
Group the binary number
11001011000001110 2
by 4-bits starting from the right. Thus,
26
E
0
6
9
1


## Page 27


Summary
BCD
Decimal
Binary
BCD
0
0000
0000
1
0001
0001
2
0010
0010
3
0011
0011
4
0100
0100
5
0101
0101
6
0110
0110
7
0111
0111
8
1000
1000
9
1001
1001
10
1010
00010000
11
1011
00010001
12
1100
00010010
13
1101
00010011
14
1110
00010100
15
1111
00010101
Binary coded decimal (BCD) is a
weighted code that is commonly
used in digital systems when it is
necessary to show decimal
numbers such as in clock displays.
The table illustrates the
difference between straight binary and
BCD. BCD represents each decimal
digit with a 4-bit code. Notice that the
codes 1010 through 1111 are not used in
BCD.
27


## Page 28


Summary
BCD
You can think of BCD in terms of column weights in
groups of four bits. For an 8-bit BCD number, the column
weights are: 80 40 20 10 8 4 2 1.
What are the column weights for the BCD number
1000 0011 0101 1001?
8000 4000 2000 1000  800 400 200 100  80  40 20  10
8 4 2 1
Note that you could add the column weights where there is
a 1 to obtain the decimal number. For this case:
8000 + 200 +100 + 40 + 10 + 8 +1 = 835910
28


## Page 29


1. For the binary number 1000, the weight of the column
with the 1 is
a. 4
b. 6
c. 8
d. 10
© 2008 Pearson Education
29


## Page 30


2. The 2’s complement of 1000 is
a. 0111
b. 1000
c. 1001
d. 1010
© 2008 Pearson Education
30


## Page 31


3. The fractional binary number 0.11 has a decimal value of
a. ¼
b. ½
c. ¾
d. none of the above
© 2008 Pearson Education
31


## Page 32


4. The hexadecimal number 2C has a decimal equivalent
value of
a. 14
b. 44
c. 64
d. none of the above
© 2008 Pearson Education
32


## Page 33


6. When two positive signed numbers are added, the result
may be larger that the size of the original numbers, creating
overflow. This condition is indicated by
a. a change in the sign bit
b. a carry out of the sign position
c. a zero result
d. smoke
© 2008 Pearson Education
33


## Page 34


7. The number 1010 in BCD is
a. equal to decimal eight
b. equal to decimal ten
c. equal to decimal twelve
d. invalid
© 2008 Pearson Education
34