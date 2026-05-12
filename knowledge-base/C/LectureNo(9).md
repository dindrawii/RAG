# LectureNo(9)



## Slide 1


Lecture No (9)

Nested  Loops


## Slide 2


Using loop inside  another loop


-Additional features on	loops
-Nested loops
-The break and continue Statements

2 Hours

PAL


## Slide 3


3

Initialization can be performed before loop
Increment can be inside the loop

int m=5;
for(	;m!=100;	)
{
printf(“%d\n”,m);  m=m+5;
}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 4


4

for ( ; ; ){	/* statement block */}
How many	times this loop repeated

If test condition not presented, the for  statement sets up an infinite loop.


Null statement ,do nothing.
for(i=100;i>0;i--);
Not error,but the program will do  nothing (null statement).

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 5


This program takes the characters entered by  the user, and puts them on the screen and keeps

looping until the user enters the character x.  #include <stdio.h>
void main() {int c;
printf("Enter a character:\n,enter x to  exit \n");
for ( c=‘ ’; c != ‘x’;  )
{    c = getchar();
     putchar(c); }
printf("\nOut of the for loop. Bye!\n");

}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟

5


## Slide 6


6

------
------
for(j = 1;j != 5;j++)

{

------
------
}
------

}
------

Inner

loop

Outer  loop

One loop within another loop
allow to repeat the loop itself

for(i = 1;i < 10;i++)
{


## Slide 7


In nested loops the computer run inner loop

first before it resumes the looping for the outer  loop.

#include<stdio.h>  void	main()
{	int i, j;
for (i=1; i<=3; i++) {

/* outer loop */

printf("The start of iteration %d of the outer     loop.\n", i);
for (j=1; j<=4; j++)	/* inner loop */
printf("Iteration %d of the inner loop.\n", j);  printf("The end of iteration %d of the outer

loop.\n", i);}	}

11


## Slide 8


7

/* demostration of nested loops */  main(){

int r,c,sum;
for(r=1;r<=2;r++) /*outer loop */
{	for(c=1;c<=2;c++) /* inner loop */

{ sum =r+c;
printf(“r =%d c= %dsum= %d\n”,  r,c,sum);}
}

}

i

o

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 9


8

#include<stdio.h>  void main()

{	int times,num;
for(times = 1; times <= 3; times++)
{
for(num = 1; num <= 5; num++)  printf( “%d”,num);
printf( “\n”);

}
}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 10


9

#include<stdio.h>  void main()

{	int i,j;
    for(i = 1; i <= 5; i++)
    {
        for(j = 1;j<= i; j++)  
     printf( “%d”,i);
printf( “\n”);

}
}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟

What is the output ?
Output if we print j


## Slide 11


10

#include<stdio.h>  void main()

{	int i,j,k;
    for(i = 1; i <= 5; i++)
    {
        for(j = 4;j>= i; j--) 
                printf( “ ”);
        for(k = 1;k<= i; k++) 
   printf( “%d”,i);
    printf( “\n”);

}}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟

1
    22
  333
4444
55555


## Slide 12


12

%ld”,number,factorial);}

Program calculate and print the factorial  of the	number entered from user.
main()
{int number;
longint factorial=1;
printf( “\nEnter your number”);  scanf(“%d”,&number);  while(number>1)
factorial = factorial * number--;  printf( “The factorial of	%d is =


## Slide 13


13

printf("\nEnter your number");  scanf("%d",&number);  while(number>=0)

{

factorial=1; while(number>1)
factorial = factorial * number--;
printf( "The factorial of %d is =
                     %ld",number,factorial);
       printf("\nEnter your number");            scanf("%d",&number);

}

Program calculate and print factorials of  numbers entered from user,stop when enter  negative number


## Slide 14


14

int count1,count2,count3;  count1 = count2 =	0;  do
{	while(count2 < 5)

{	for(count3 = 0;count3 < 10;count3++)
      {   printf( “%d”,count3);
       }
       printf( “	”);
       count2++;
}
printf( “\n”);  count1++;

count2 = 0;
}while(count1 < 25);}


## Slide 15


15

Causes immediate exit from a while, for,  do/while or switch structure
Program execution continues with the  first statement after the structure
Common uses of the break statement
Escape early from a loop
Skip the remainder of a switch structure

break

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 16


نم رثكأ كءاط

16

do
{

------
------
if(condition)
break;

------
------
} while();
-------

while( )

{
------
------
if(condition)

break;

------
------

}

-------

Exit  from  loop

for()
{

------
------
if(condition)

break;
------
------
}
------

for()
{
------
for()
{
------
if(condition)
break;

------

}
------

}
------

Exit  from  loop

Exit  from  loop

Exit  from  loop


## Slide 17


17

int count;

for(count=1;count<11;count++)
{
printf( “Count is now:%d\n”,count);  if(count == 5)
{
printf( “Condition true ,existing loop.\n”);  break;
printf( “This will not print.”);
}
}
printf( “Counting to five was enough

anyway!”);


## Slide 18


18

Output

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 19


19

The following program show	using of break  statement in an infinite while loop.

void main(){	int c;
printf("Enter a character:\n(enter x to  exit)\n");
while (1) {
c = getchar();  if (c == ‘x’)  break;	}
printf("Break the infinite while loop. Bye!\n");

}

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 20


20

continue
Skips the remaining statements in the body of a  

while, for or do/while structure
Proceeds with the next iteration of the loop
while and do/while
Loop-continuation test is evaluated  immediately after the continue statement is  executed
for
Increment expression is executed, then the  loop-continuation test is evaluated

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 21


نم رثكأ كءاط

21

do
{

------
------
if(condition)
continue;

------
------
} while(test-condition);
-------

while(test-condition)
{
------
------
if(condition)

continue;

------
------

}

-------

for()
{

------
------
if(condition)

continue;
------
------
}
------

for()
{
------
for()
{
------
if(condition)
continue;
------
}
------
}
------


## Slide 22


22

1	/* Fig. 4.12: fig04_12.c
Using the continue statement in a for structure */
#include <stdio.h>
4
5	int main()  6	{
7	int x;  8

9

for ( x = 1; x <= 10; x++ ) {

if ( x == 5 )  continue;

/* skip remaining code in loop only  if x == 5 */

printf( "%d ", x );

}

);

printf( "\nUsed continue to skip printing the value 5\n"  return 0;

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
20 }

1.Initialize variable

2. Loop

3. Print

Program Output

1 2 3 4 6 7 8 9 10
Used continue to skip printing the value 5

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 23


23

#include <stdio.h>  void main()	{

int i, sum;  sum = 0;
for (i=1; i<8; i++){
if ((i==3) || (i==5))  continue;
sum = sum+i;	}
printf("The sum of 1, 2, 4, 6, and 7 is:

%d\n", sum); }


## Slide 24


#include<stdio.h>  void main()

{		int i,j;  for(i=1;i<=2;i++)
{
for(j=1;j<=2;j++)
{
if(i==j)	continue;  printf(“\n %d %d\n”,I,j);

} } }

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟

24


## Slide 25


25

#include <stdio.h>  #include <math.h>  main()

{int count,negative;  double number,sqroot;
printf( “Enter 8888 to stop”);  count=0;
negative=0;  while(count <=100)

{

printf( “Enter a number:”);  scanf( “%lf”,&number);

if(number == 8888)

break;//Exit from theloop


## Slide 26


26

if(number < 0)
{printf( “Number is negative”);  negative++;

continue;/*skip rest of the loop*/
}

sqroot =sqrt(number);
printf( “Number =%lf \nSquare root=%lf \n\n”,  number,sqroot);
count++;
}//end of while
printf( “Number	of items done = %d \n”,count);  printf( “\n\n Negative items	=%d\n”,negative);  printf( “END OF DATA\n”);
}//end of main


## Slide 27


نم رثكأ  كءاطع لعجاف .. ءاطعو ذخأ ةايحلا
كذخأ ..

27

Output


## Slide 28


28

goto allows you to jump unconditionally  to arbitrary part of your code (within the  same function).

the location is identified using a label.

a label is a named location in the code. It  has the same form as a variable followed  by a ’:’

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟


## Slide 29


29

The syntax of goto
start :

{

if ( cond )
goto outside ;
/ ∗some code ∗ /  goto start ;
}
outside :
/ ∗ outside block ∗ /


## Slide 30


30

You have to place labelname in two  places:
at the place where the goto statement 
is  going to jump (note that a colon must

follow the label name),
and the other is the place following the  goto keyword.
You have to follow the same rules to  make a label name as you name a variable  or function.
Also, the place for the goto statement to  jump to can appear either before or after  the statement.


## Slide 31


31

while ( x <= 10) {        … … …             if (x<0)  goto chkErr;        … … …        scanf(“%f”, &x); }chkErr: {             printf(“found a negative value!\n”);         … … …  }


## Slide 32


32

{int i=0;  printf(“Begin!\n”);  begin:

printf(“%d , “,i);

i++;
           if(i==10)
goto fin;    else
                 goto begin;
 fin:
          printf(“\n End! \n”);}


## Slide 33


33

not recommend to use the goto statement  unless it's absolutely necessary.

The main reason that the goto statement  is discouraged is because its usage may  make the C program unreliable and hard  to debug.

مع كل حق مسؤولية..فلماذا لا يذكر الناس إلا حقوقهم .؟؟