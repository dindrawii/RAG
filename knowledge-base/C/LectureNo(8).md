# LectureNo(8)



## Slide 1


Repetition Structure (Loops)

Lecture 8


## Slide 2


PAL


## Slide 3


The Essentials of Repetition

Loop
Group of instructions computer executes  repeatedly while some condition remains  true

الفشل الحقيقى هو ان تكف عن المحاولة

Counter-controlled repetition
Definite repetition: know how many times  loop will execute
Control variable used to count repetitions
Use For loop or while or do/while

3


## Slide 4


The Essentials of Repetition

Conditional -controlled repetition
Indefinite repetition
Used when number of repetitions not known
Two types :
while
do/while

الفشل الحقيقى هو ان تكف عن المحاولة

4


## Slide 5


Format when using for loops
for ( initialization; loop Conditional-test ; increment)

statement;

Initialization .Give an initial value to the  control variable.
Executed only once before the loop begins.

No semicolon (;)  after last expression

Counter-controlled Repetition

الفشل الحقيقى هو ان تكف عن المحاولة

5


## Slide 6


Counter-controlled Repetition

Structure
A condition that tests for the final value of the  control variable (i.e., whether looping should  continue)
Continue if the condition true .
Performed each time the loop is repeated.

An increment (or decrement) by which the  control variable is modified each time through  the loop

الفشل الحقيقى هو ان تكف عن المحاولة

6


## Slide 7


Execution Diagram

START

Initialise

body of loop

increment

STOP

false
test
true

الفشل الحقيقى هو ان تكف عن المحاولة

7


## Slide 8


for loop

Example:
Prints the integers from one to ten

for(counter = 1;counter <= 10;counter++ )  printf( "%d\n", counter );

الفشل الحقيقى هو ان تكف عن المحاولة

8


## Slide 9


Examples

#include<stdio.h>
main() /* display the integers 0 through 9 */
{
int i;  for(i=1;i<=10;i=i+2)
printf(“%d”,digit);
}

The output is :

1 3 5 7 9

الفشل الحقيقى هو ان تكف عن المحاولة

9


## Slide 10


The for Repetition

Write a program to compute the sum of the  numbers from 1 to 5?

void main()
{
int x,sum=0;  for(x=1;x<5;x++)
sum + = x;  printf(“Sum=%d”,sum);
}

الفشل الحقيقى هو ان تكف عن المحاولة

10


## Slide 11


The for Repetition

Write a program to compute the factorial of  a number	that received	from the user?
void main()
{	int no,i,fact =1;
printf("Enter a number:");  scanf("%d",&no);
for (i =1; i<= no; i++)  fact *=i;
printf("Factorial of	%d=%d",no,fact);
}

الفشل الحقيقى هو ان تكف عن المحاولة

11


## Slide 12


Example

main()
{
int x;  for(x=1;x<=100;x++)
if(x%2==0)
printf(“%d”,x);
}

This program will test numbers between 1 and 100,all  the even numbers will be printed and the odd ones will  just ignored

الفشل الحقيقى هو ان تكف عن المحاولة

12


## Slide 13


Notes and Observations about the for structure:
Initialization and increment
Can be comma-separated lists
Example:
for(i = 0,j = 0;j + i <= 10;j++,i++)  printf( "%d\n", j + i );
Arithmetic expressions
Initialization, loop-condition, and increment can  contain arithmetic expressions

The for Structure

الفشل الحقيقى هو ان تكف عن المحاولة

13


## Slide 14


for ( j = x;j <= 4 * x * y;j += y / x )
is equivalent to
for ( j = 2; j <= 80; j += 5 )
"Increment" may be negative (decrement)
If the loop condition is initially false
The body of the for structure is not  performed
Control proceeds with the next statement

after the for structure

The for Structure

main()
{int x;
for(x=10;x>0;x--)
printf(“Hello”);


## Slide 15


for Repetition Statement

All three expressions in a for header are optional.

Omitting the loop Condition creates an infinite loop.

Omitting the initialization expression can be done if the control variable is initialized before the loop.

Omitting  the increment expression can be done if the application calculates the increment with statements in the loop’s body or if no increment is needed.

15


## Slide 16


for Repetition Statement

Common Programming Error

Placing a semicolon immediately to the right of the right parenthesis of a for header makes that for’s body an empty statement. This is normally a logic error.

for(int number = 2; number <= 20;number += 2 );
 // empty statement

Using commas instead of the two required semicolons in a for header is a syntax error.


## Slide 17


Common Programming Error

Using an incorrect relational operator or an incorrect final value of a loop counter in the loop-continuation condition of a repetition statement often causes an off-by-one error.

for Repetition Statement

الفشل الحقيقى هو ان تكف عن المحاولة

17

(e.g., using i <= 1 instead of i >= 1 in a loop counting down to 1) is a logic error.


## Slide 18


for Repetition Statement

If the initialization expression declares the control variable, the control variable will not exist outside the for statement.
This restriction is known as the variable’s scope.

Common Programming Error When a for statement’s control variable is declared in the initialization section of the for’s header, using the control variableafter the for’s body is a compilation error.


## Slide 19


for Repetition Statement

Error-Prevention Tip

Although the value of the control variable can be changed in the body of a for loop, avoid doing so, because this practice can lead to subtle errors.

Infinite loops occur when the loop-continuation condition never becomes false. Ensure that the control variable is incremented (or decremented) during each iteration of the loop. In a sentinel-controlled loop, ensure that the sentinel value is eventually input.


## Slide 20


The for Statement

While loops are executed as follows:

الفشل الحقيقى هو ان تكف عن المحاولة

20

2.condition is evaluated. Usually a relational expression.

3.If condition is false (i.e. 0), loop is exited (go to step 6)

4. If condition is true (i.e. nonzero), execute statement

5. Go to step 1

6. Next statement

1.initial is evaluated. Usually an assignment statement.


## Slide 21


#include <stdio.h>
int main () {
   int count,x,y;
   int ctd;

   /* 1. simple counted for loop */
   for (count =1; count <=20; count++)
       printf ("%d\n", count);
	
   /* 2. for loop counting backwards */
   for (count = 100; count >0; count--) {
      x*=count;
      printf("count=%d x=%d\n", count,x);
   }

   /* 3. for loop counting by 5's */
   for (count=0; count<1000; count += 5) 
	    y=y+count;

/* 4. initialization outside of loop */
   count = 1;
   for ( ; count < 1000; count++)
      printf("%d ", count);
   
   /* 5. very little need be in the for */
   count=1; ctd=1;
   for ( ; ctd; ) {
       printf("%d ", count);
       count++; ctd=count<1000;
   } 

   /* 6. compound statements for initialization and increment */
   for (x=0, y=100; x<y; x++, y--) {
      printf("%d %d\n", x,y);
   }
   return 0;
}

الفشل الحقيقى هو ان تكف عن المحاولة

21

for Example


## Slide 22


Essentials of conditional

Controlled	Repetition
Number of repetitions known or	not known  (controlled with condition)
Programmer specifies an action to be repeated  while some condition remains true
The general form is
while(boolean expression)  statement;

Statement will continue to execute as long as the  logical expression is true.

الفشل الحقيقى هو ان تكف عن المحاولة

22


## Slide 23


The while Statement

While loops are executed as follows:

الفشل الحقيقى هو ان تكف عن المحاولة

23

1.condition is evaluated. Usually a relational expression.

2.If condition is false (i.e. 0), loop is exited (go to step 5)

3. If condition is true (i.e. nonzero), execute statement

4. Go to step 1

5. Next statement


## Slide 24


Repetition(Loop) Structure

Loop entry => flow of control reaches first statement inside loop
Iteration => each pass thru the loop
Loop test => condition tested before each iteration
Loop exit => when termination condition occurs

Group of instructions computer executes repeatedly while some condition remains true

الفشل الحقيقى هو ان تكف عن المحاولة

24


## Slide 25


Execution Diagram

START

Initialize

test

body of loop

increment

STOP

false

true

الفشل الحقيقى هو ان تكف عن المحاولة

25


## Slide 26


The while Repetition

Structure

Example:
int product = 2;

product <= 1000

product = 2 * product

true

false

while ( product <= 1000 )  product = 2 * product;
Example:
while( count<=n)
{	printf(“a=	“);
scanf(“%d”,&a);  sum=sum+a;

count++; }

الفشل الحقيقى هو ان تكف عن المحاولة

26


## Slide 27


Examples

#include<stdio.h>
main() /* display the integers 0 through 9 */
{

int digit =0;

// initialization

)/*repetition condition*/

while (digit <= 9)
{
printf(“%d”,digit);

// increment

++digit;
}

}
The output is :

0 1 2 3 4 5 6 7 8 9

الفشل الحقيقى هو ان تكف عن المحاولة

27


## Slide 28


1.	Initialize  Variables

2.		Execute  Loop

3.		Output  results

1	/* Fig. 3.6: fig03_06.c
2	Class average program with

/* initialization phase */  total = 0;
counter = 1;

/* processing phase */  while ( counter <= 10 ) {
printf( "Enter grade: " );  scanf( "%d", &grade );  total = total + grade;  counter = counter + 1;
}

/* termination phase */
average = total / 10;
printf( "Class average is %d\n", average );

counter-controlled repetition */
#include <stdio.h>  5
6	int main()
7	{
8	int counter, grade, total, average;  9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26

return 0;

/* indicate program ended successfully */

الفشل الحقيقى هو ان تكف عن المحاولة

28


## Slide 29


Program  Output

Enter grade: 98
Enter grade: 76
Enter grade: 71
Enter grade: 87
Enter grade: 83
Enter grade: 90
Enter grade: 57
Enter grade: 79
Enter grade: 82
Enter grade: 94
Class average is 81

الفشل الحقيقى هو ان تكف عن المحاولة

29


## Slide 30


The while Statement

Note:

الفشل الحقيقى هو ان تكف عن المحاولة

30

for (exp1; exp2; exp3) 
stmt;

exp1;
	  while(exp2) { 
stmt;
 exp3;  }

is equivalent to


## Slide 31


The do/while Repetition

Structure
The do/while repetition structure
Similar to the while structure
Condition for repetition tested after the  body of the loop is performed
All actions are performed at least once
Format:
do {  statement;
} while ( condition );

الفشل الحقيقى هو ان تكف عن المحاولة

31


## Slide 32


Execution Diagram with example

void main()
{ int i;  i =0;
do
{
printf(“hello \n”);  i++;
}
while(i<2)	;
}

increment

START

Initialize

body of loop

test
false
STOP

true

الفشل الحقيقى هو ان تكف عن المحاولة

32


## Slide 33


1. Initialize  variable

2. Loop

3. Print

1	/* Fig. 4.9: fig04_09.c

2

Using the do/while repetition structure */

3	#include <stdio.h>

4

5	int main()

6	{

7

int counter = 1;

8

9

do {

10

11

printf( "%d	", counter );

} while ( ++counter <= 10 );

12

13

return 0;

14 }

1	2	3	4	5	6	7	8	9	10

الفشل الحقيقى هو ان تكف عن المحاولة

33


## Slide 34


while and do-while

while  loop
void main( )
{		int digit =10;  while (digit <= 9)
{
printf(“%d”,digit);
++digit;
}
}

do - while loop
void main( )
{int digit =10;  do
{
printf(“%d”,digit);
++digit;
}while (digit <= 9);

}

الفشل الحقيقى هو ان تكف عن المحاولة

34