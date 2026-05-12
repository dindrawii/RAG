# LectureNo(7)



## Slide 1


Nested If

Lecture No(7)


## Slide 2


PAL


## Slide 3


int num1, num2;
printf("Enter two integers , \n and I will tell you the relationships they satisfy:“);
//read two integers	
scanf(“%d ”,&num1);
scanf(“%d ”,&num2);
if(num1== num2) 
    printf(“%d is equal to %d “, num1,num2);
   if ( num1 != num2 ) 
    printf(“   %d is not equal to %d “,num1,num2);

3

Multiple if Example

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 4


if ( num1 < num2 ) 
    printf(“%d is less than %d “, num1,num2);
if ( num1 > num2 ) 
  printf(“%d is greater than %d “, num1,num2);
if ( num1 <= num2 ) 
    printf(“%d is less than or equal %d “, num1,num2);
if ( num1 >= num2 ) 
  printf(“%d is greater than or equal %d “, num1,num2);

4

Multiple if Example

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 5


Multiple if  flow

Conditional Statement 2

if

if

Conditional Statement 3

Conditional Statement 1

if

true

true

true

false

false

false

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

5


## Slide 6


if…else Double-Selection Statement( Netsed if)

An application can test multiple cases with nested if…else statements.
placing if/else selection structures inside if/else selection structures
Once condition met, other statements skipped
Used when you have different cases 
depends on different conditions

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

6


## Slide 7


if (condition(s)
	    statement(s);
  else if (condition(s)
	    statement(s); 
  else if (condition(s)
      statement(s);
    else
         statement(s);

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

7

Nested if-else Structure


## Slide 8


Nested if-else  flow

Conditional Statement 2

else if

else if

Conditional Statement 3

Else Statement

Conditional Statement 1

if

true

true

true

false

false

false

8


## Slide 9


Example(1)

// Program to implement the sign function
{  int number, sign;
printf ("Please type in a number: ");
scanf ("%d", &number);
if ( number < 0 )
	sign = -1;
else if ( number == 0 )
	sign = 0;
else // Must be positive
	sign = 1;
printf ("Sign = %i\n", sign);
}

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

9


## Slide 10


Multiple choices – else-if

if

else

if

else

int number;

negative

zero

positive

if ( expression 1)
    program statement 1
else if ( expression 2)
    program statement 2
else
    program statement 3

Program style: this unindented formatting improves the readability of the statement and makes it
clearer that a three-way decision is being made.

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

10


## Slide 11


Example(2)

// Program to categorize a single character 
// that is entered at the terminal
char c;
printf ("Enter a single character:\n");
scanf ("%c", &c);
if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z'))  
	printf ("It's an alphabetic character.\n");
else if ( c >= '0' && c <= '9' )
	printf ("It's a digit.\n");
else
	printf ("It's a special character.\n");

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

11


## Slide 12


Example(3)

if ( grade >= 90 )printf("A" );
else    if ( grade >= 80 )      printf("B" );   else       if ( grade >= 70 )           printf( "C" );
else          if ( grade >= 60 )            printf( "D" );         else            printf( "F" );

12

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 13


Write a program has the ability to calculate  the area of the circle if the integer number pressed from the keyboard from 5 to 10 ,if  the number is more than 10 let it calculate  the area of triangle, otherwise let the  program calculate the area of rectangular.

Example(4)

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

13

{
   int x,y,w;  
 float area,pi;          pi=3.14;
   printf(“Please enter integer number\n”);
   scanf(“%d”,&x);


## Slide 14


بدل أن تسب الظلام .. حاول إصلاح المصباح ..

14

if((x>=5)&&(x<=10))
{     printf(“This program will calculate the area   of the circle \n”);  
       printf(“Enter the radius:”);
       scanf(“%d”,&y);
       area=pi*y*y;
}

else

if(x>10)
    {
          printf(“This program will calculate the      area triangle \n”); 
          printf(“Enter the height and base :”);


## Slide 15


بدل أن تسب الظلام .. حاول إصلاح المصباح ..

15

scanf(“%d %d”,&y,&w);  area=0.5*y*w;
}

else

{
       printf(“This program will calculate the area   of the  rectangular \n”);
       printf(“Enter the height and the width:”);  
       scanf(“%d%d”,&y,&w);
       area=y*w;
}

printf(“The area = %f “, area);
  }


## Slide 16


The Dangling else

How to determine which if the else goes with

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

if (abs (x - 7))  if (x < 7) 
       Console.WriteLine(“x approaches 7 from left”);  else       Console.WriteLine(“x approaches 7from the right”);   else       Console.WriteLine( “x not close to 7”);

Rule :

An else goes with the closest unmatched if

?

?

16

Example:


## Slide 17


The Dangling else

Rule : an else goes with the closest unmatched if

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

17

if (x < y)
  if (y > 3)
      printf(“message about y > 3”);     else 
         printf(“message about x and y”);

Consider … how do you force an else to
 go with a previous if?


## Slide 18


Nested if statements

if (number > 5) 
	if (number < 10) 
		printf(“1111\n"); 
	else printf(“2222\n");

if (number > 5) {
	if (number < 10) 
		printf(“1111\n");
	} 
else printf(“2222\n");

Rule: an else goes with the most recent if,  unless braces indicate otherwise

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

18


## Slide 19


Nested if…else

Common Programming Practice

Always using braces in an if…else
(or other) statement helps prevent their accidental omission.

19

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

Some programmers type the beginning and  ending braces of blocks before typing the individual statements within them.


## Slide 20


A logic error has its effect at execution time.

20

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

Errors

A fatal logic error causes an application to fail and terminate prematurely.

A nonfatal logic error allows an application to continue executing.

Common Programming Error

Placing a semicolon after the condition in an
 if or if…else statement leads to a logic error

Forgetting braces that delimit a block can lead to syntax errors or logic errors in an application.


## Slide 21


Home work

Write a program that simulate a calculator:

Receive two numbers from user

Receive an  operand (character represent a mathematics sign)

do the operation determined by operand

Example (5)

21

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 22


int n1,n2;   
  char op;
  printf(“Enter a number ,operator ,number:”);     scanf(“%d %c %d”,&n1,&op,&n2); 
  if(op==‘+’)
printf(“%d + %d=%d”,n1,n2,n1+n2);
  else  if(op==‘-’)
           printf(“%d - %d=%d”,n1,n2,n1-n2);  
       else if(op==‘*’)
                   printf(“%d * %d=%d”,n1,n2,n1*n2);
                   else             			   if(op==‘/’)
                         printf(“%d / %d=%d”,n1,n2,n1/n2);

22

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 23


switch statement

5/29/2017

هيلع رصت نأ بيعلا امنإ ئطخت نأ بيعلا سيل

switch	statement is used for multi way decisions
It is ofen(but not always) an alternative to using  nested if statement
Considers cases for value of variable
In each case the value of item(i )must be a  constant, variables are not allowed.
Integer (or character) variable as input

The default case is optional and catches any other  cases.

23

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 24


5/29/2017

هيلع رصت نأ بيعلا امنإ ئطخت نأ بيعلا سيل

Syntax of switch	statement

24

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

switch (expression)
{
case item1: statement1(s);
break;
case item2: statement2(s);
break;
case itemn: statementn(s);
break;  default: statement(s);
break; 
}

switch statement


## Slide 25


Execution Diagram

case 1

case2

stop

statement2

statement1

no

no

yes

yes

start

25

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 26


Example Using switch(1)

#include<stdio.h>  main()
{	int i=1;
switch(i)
{
case 1:	printf(“Iam in case 1\n”);  break;
case 2:	printf(“\n Iam in case 2 \n”);  break;
default :	printf(“\n Iam in default\n”);
}	}

Output : Iam in case 1

26

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 27


int n1,n2;  
char op;
printf(“Enter a number ,operator ,number:”);  scanf(“%d %c %d”,&n1,&op,&n2); 
 switch(op)
{  case ‘+’:printf(“%d + %d=%d”,n1,n2,n1+n2);           break;
 case ‘-’: printf(“%d - %d=%d”,n1,n2,n1n2); 
                  break;
   case ‘*’: printf(“%d * %d=%d”,n1,n2,n1*n2);               break;
case ‘/’:printf(“%d / %d=%d”,n1,n2,n1/n2);  break;
default:
printf(“Idon’t know the operator %c”,op);}

Example Using switch(2)

27

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 28


5/29/2017

هيلع رصت نأ بيعلا امنإ ئطخت نأ بيعلا سيل

The break is needed if you want to terminate 
 the switch after execution of one choice. 
	Otherwise the  next case would get evaluated.

switch (ch) {
case ’Y’ : printf(“Hello”);
case ’y’ : printf(“Elex”);  break ;
}

switch (ch) {  case ’y’ :
case ’Y’ :  printf(“Elex”);  break ;
}

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

28

switch statement

Execution “falls through” if break; not included


## Slide 29


Example Using switch(3)

{	   int i=1;         switch(i)
{	case 1 :		  printf(“Iam in case 1\n”); 
      case 2	:		 printf(“\n Iam in case 2 \n”);
default :	printf(“\n Iam in default\n”);
}

29

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

Output : Iam in case 1
                  Iam in case 2
                  Iam in default


## Slide 30


Example Using switch(4)

switch (letter) { case ‘A’:  case ‘E‘ :
case ‘I‘ :case ‘O':
 case ‘U': numberofvowels++; break;  
case ‘ ‘ : numberofspaces++;break;  
   default: numberofconstants++;    break; }

30

بدل أن تسب الظلام .. حاول إصلاح المصباح ..

if the value of letter is ‘A’, ‘E’, ‘I’, ‘O’ or ‘U’  then numberofvowels is incremented.

If the value of letter is ‘ ' then numberofspaces  is incremented.

If none of these is true then the default  condition is executed, that is

numberofconstants is in1c3 remented.


## Slide 31


Example Using switch(5)

{     int count;
       printf(“Enter a number	between 1 & 10”);     scanf(“%d”,&count);
        switch(count)
{
   case7:printf("Seven");                        case 8:printf("Eight");
      case 9:printf("Big Number");break;
      case 2:
       case 4:
      case 6:{ printf(“Small”); printf(“even”);  printf(“number”);}break;

31

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 32


case 3: printf(“Good”);break;  case 1:{printf(“True is true”);
printf(“and this is OK”);}  break;
default:
printf(“This number is not in the allowable list”);

32

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 33


Types	of	documentation

Internal documentation (comments in your  code)

External programmer documentation (for  other programmers who would work with  your code)

33

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 34


Comment

Comment lines are not executable statement  and therefore any thing between /* and */ or  after // is ignored by the compiler

They used to enhance its readability and  understanding

well-chosen comments can make a program  much easier to read (for its author, as well  as for others).

34

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 35


How to write good Comment

Does your comment help your reader  understand the code?

Are you writing a comment just because you  know that "comments are good"?

Is the comment something that the reader  could easily work out for themselves?

35

بدل أن تسب الظلام .. حاول إصلاح المصباح ..


## Slide 36


How  much to Comment

Just because comments are good doesn't  mean that you should comment every line.

Too many comments make your code hard to  read.

Too few comments make your code hard to  understand.
Comment only where you couldn't trivially  understand what was going on by looking at  the code for a minute or so.

36

بدل أن تسب الظلام .. حاول إصلاح المصباح ..