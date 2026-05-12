# LectureNo(4)



## Page 1


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره1
Purpose
•Overview
to Input
Function &
Operators
Agenda
•Input Function(scanf())
•Arithmetic Operators
•Relational
(Comparison)
Operators
)
,>
==
,
=!
<,
(
•Logical
Operators
)
,||,&&
(!
•Assignment operators
(x+= 1
(
•Special operator
)x=y>5? 10:100
;(
Limit
• 2 Hours


## Page 2


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره2
#include <stdio.h>
void main (){
int i = -10;
unsigned int ui = 10;
float x = 3.56;
double y = 3.52;
char ch = ‘A';
printf ("signed integer %d\n", i);
printf ("unsigned integer %u\n",ui);
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره3
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
printf ("This is wrong! %u",i);
printf ("See what happens when you get the ");
printf ("character wrong!");
printf ("Hexadecimal %x %x\n",i,ui);
printf ("Octal %o %o\n",i,ui);
printf ("Float and double %f %f\n",x,y);
printf ("
ditto
%e %e\n",x,y);
printf ("single character %c\n",ch);
printf("The code for %c is %d\n",ch,ch);
}
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره4
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك


## Page 3


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره3
Unformatted Functions
getchar():for input one character.
char x;
x=getchar();
5
gets():for input array of characters.
char x[20];
gets(x);
Formatted Functions
scanf();
gets formatted input from the keyboard.
A C library function in the <stdio.h> library
Takes a format string and parameters, much like
printf
The format string specifiers are nearly the same
as those used in printf
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
6خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
scanf() Syntax :
scanf(“format”,address);
scanf(“%type”,&var);
&:The address of the variable
Examples:
scanf(“%d”,&x);/* reads a decimal integer */
scanf ("%f", &rate); /* reads a floating point value */
Example:
int n1, n2;  float f;
scanf("%d%d%f",&n1,&n2,&f);
Use white spaces to separate numbers when input.
5      10      20.3
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك-


## Page 4


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره4
#include <stdio.h>
void main (){
int i = 0;
char ch = '*';
float x = 0;
scanf ("%d %c %f",&i,&ch,&x);
printf ("%d %c %f\n",i,ch,x);
}
7خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
Note:
Output statement before any
input statement
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
If you are reading into a long or a double, you
must precede the conversion specifier with an l
(a lower case L)
8خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
int x;
long y;
float a;
double b;
printf(“Enter an integer,long,float and double
numbers”);
scanf("%d %ld %f %lf", &x, &y, &a, &b);
printf("%d %ld %f %lf", x, y, a,b);
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Example:


## Page 5


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره5
Example of readings integer value and value of
the double type
9خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
#include <stdio.h>
void main (){
int i;
double d;
printf("Enter int value: ");
scanf ("%d",&i);
printf(Enter a double value:”);
scanf ("%lf",&d);
printf (“\n You entered %d and %0.1lf\n",i,d);
}
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
The basic building blocks of computation used
10خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Expression creates by combining operators
with operands(variables or literal values)
Operators can be classified into three categories:
Unary
Act on single operands
Binary
Act on two operands
Ternary
Act on three operands


## Page 6


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره6
Symbols to connect between variables or
constants to make a relationship
11خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Arithmetic Operators(+,*,-,%,/)
Relational Operators (Comparison)
(<,==,!=,>)
Logical Operators(&&,||,!)
Assignment operators(x+=1)
Special operator(x=y>5?10:100;)
Operators: +   - *    /   %
12
Use * for multiplication and / for division
Integer division yields an integer quotient—
any fractional part in integer division is
simply discarded without rounding(truncates
remainder).
7 / 5 evaluates to 1
Modulus operator(%) returns the remainder
7 % 5 evaluates to 2
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره


## Page 7


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره7
13
1. Initialize
variables
2. Input
2.1Sum
3. Print
Program
Output
*/declaration /*
printf( "Enter first integer\n" );
scanf( "%d", &integer1 );
/* prompt */
/* read an integer */
printf( "Enter second integer\n" ); /* prompt */
scanf( "%d", &integer2 );
sum = integer1 + integer2;
printf( "Sum is %d\n", sum );
/* read an integer */
/* assignment of sum */
/* print sum */
return 0;
/* indicate that program ended successfully */
1
/* Fig. 2.5: fig02_05.c
2
Addition program */
3#include <stdio.h>
4
5
int main()
6
{
7
int integer1, integer2, sum;
8
9
10
11
12
13
14
15
16
17 }
Enter first integer
45
Enter second integer
72
Sum is 117
14خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره


## Page 8


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره8
15
unary operators
Increment and Decrement Operators
increment operand by one.
Two ways
Changes the value before execution of a
statement
int a=5;
b=++a;  // value of  b=6; a=6;
Pre-increment/decrement
++x; , --x;
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
16
Increment and Decrement Operators
Changes the value after execution of a
statement
Post-increment/decrement
x++; , x--;
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
int   a=5;
b=a++;  // value of  b=5; a=6;
int a=8,b=2,x=8,y=2,sum1,sum2;
sum1 =a+(++b);
sum2=x+(y++);
printf(“%d\n%d\n”,sum1,sum2);


## Page 9


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره9
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
int var1, var2 = 5, var3 = 6;
var1 = var2++ * --var3;
--operator preceding var3 takes effect
ignore the ++ operator that follows var2
until the calculation is completed
int c=7;
printf(“%d \n ”,c);
printf(“%d \n ”, c++);
printf(“%d\n ”, c);
printf(“%d\n ”, c);
printf(“%d\n ”, ++c);
printf(“%d\n ”, c);
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره18


## Page 10


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره10
Assigning single expression to several variables
all variables are assigned the same value of
expression
variable1 = variable2 = variable3 = ... variablen = expression;
int x, y, z;
x = y = z = 6;
Arithmetic assignment operators
+=    -=    *=    /=   %=
Combines arithmetic operation and assignment
in one operator
variable += expression
variable = variable + expression
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره19


## Page 11


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره11
You can use parentheses in expressions to group
them
Open ( and close ) parentheses should match
Rule 1: Parenthesized sub-expressions are
evaluated first
inside to out
Rule 2: Within an expression/sub expression if
there are several operators, use operator
precedence,
evaluate   *  /  %   before  +  -
21خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
Rule 3: If the operators are in the same
expression/sub expression and at the same
precedence level, then associativity  rule applies
evaluate operators from  left-to-right
Examples
(5 - 3 * (7 - 3)) * 8
-56
10/2 * 6 / 2 +(5 -3 *(2 - 1))
17
22خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره


## Page 12


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره12
A condition is an expression that can be either
true or false.
Conditions can be formed using the
equality operators (== and !=)
relational operators (>, <, >= and <=)
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره24


## Page 13


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره13
Beware of
mistaking the
assignment = for
the equality ==
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره25
Examples:
Expression
Meaning
Value
8 < 15
8 is less than 15
true
6 != 6
6 is not equal to 6
false
2.5 > 5.8
2.5  is greater than 5.8
false
5.9 <= 7.5
5.9 is less than or
equal to 7.5
true
ماألذ النجاح بعد المشقة
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره26


## Page 14


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره14
Logical or Boolean operators enable you to
combine logical expressions
Operands must be logical values
The results are logical values (true or false)
A unary operator
Binary operators
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره27
The ! operator (logical not)
The not operator reverses the logical value of
the one operand
The || operator (logical or)
If either or both of the operands are true, the
comparison is true
The comparison is false only if both operands
are false
The && operator (logical and)
If both operands are true, the result is true
If either or both operands is false, the
comparison is false
28خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره


## Page 15


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره15
We must know the order in which to apply the
operators
12 > 7 || 9 * 5 >= 6 && 5 < 9
Highest
Lowest
Order of
Precedence
29
The ? (ternary condition) operator has the
following form:
expression1 ? expression2: expression3
30خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
For example to assign the maximum of a and b to
z:
z = (a>b) ? a : b;


## Page 16


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره16
All operators have a priority, and high priority
operators are evaluated before lower priority ones.
Operators of the same priority are evaluated from
left to right, so that
It is necessary to be careful of the meaning of such
expressions as a + b * c
We may want the effect as either
(a + b) * c
or
a + (b * c)
31خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Token
s
Operat
or
Associat
es
()
parentheses
left-to-right
* / %
multiplicative
left-to-right
+ -
additive
left-to-right
< <= > >=
relational
left-to-right
== !=
equality/inequality
left-to-right
&&
logical and
left-to-right
||
logical or
left-to-right
?:
conditional
right-to-left
+= -=*= /= %=
assignment
right-to-left


## Page 17


24/03/1442
خذ من اﻷمس خبرة ..ومن اليوم عبرة ..
وامﻸ قلبك باﻷمل
في بكره17
Write program to receive three numbers
from users and find the average of them.
33خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Write a program that receives voltage
and resistance from the user and then
calculates the current
34خذ من اﻷمس خبرة ..ومن اليوم عبرة ..وامﻸ قلبك باﻷمل في بكره
ذهبك دينك،وحليك أخﻼقك,ومالك أدبك
Note :
Voltage=resistance*current