# Lecture No(5)



## Slide 1


Program Execution

Lecture No(5)


## Slide 2


How to Write a Program

Variables Declaration
Input
Operation 
Print Output


## Slide 3


Open the compiler program (online,offline)

How to run a program

مهما كان مراً، سيمر

Write the program

Compile the program Alt+F9

No errors

Run the program  Ctrl+F9


## Slide 4


_No readable text found on this slide._


## Slide 5


Write a program that print the following statement:

Example No(1)

مهما كان مراً، سيمر

Welcome to C

In this program there are no variables ,no inputs ,no operations


## Slide 6


مهما كان مراً، سيمر

#include<stdio.h>
void main()
{ 
    printf(“Welcome to C“);
 }

Example No(1)

Output


## Slide 7


Example No(2)

مهما كان مراً، سيمر

#include<stdio.h>
void main()
{   int  n=256 ;
     float  x=129.549 ;
            char  ch = ' R' ;
printf(" The value of n is %d ",n);
printf("\n The value of x is  %f ", x);
printf("\n The value of ch  is %c", ch);
}


## Slide 8


Output

| The value of n is 256 The value of x is 129.549 The value of ch is R |
| --- |


## Slide 9


Output?

| print the value of x with %d? |
| --- |

| print the value of ch with %d? |
| --- |


## Slide 10


Example No(3)

مهما كان مراً، سيمر

What is the output of the following :

#include<stdio.h>
void main()
{  int  x ;
    float  a  ;                              
    char  grade  ;
     x = 30 + 29  ;
     a = x / 2.0  ;
    grade  = ' A ' ;


## Slide 11


Example No(3)

مهما كان مراً، سيمر

What is the output of the following :

printf(" X=%d ",x);
printf(" A= %f ",a) ;
printf(" Grade is %c ",grade) ;
}

| X = 59       A = 29.5         Grade is A |
| --- |


## Slide 12


Example No(4)

مهما كان مراً، سيمر

int num1 , num2 ;
 printf("Enter tow int number: \n ");
 scanf(“%d %d”,&num1,&num2);
 printf("sum = %d \n ",num1 + num2);
 printf("sub = %d \n ",num1 - num2);
printf("mult = %d \n ",num1 * num2);
printf("div = %d \n ",num1 / num2);
printf("mod = %d \n ",num1 % num2);

Enter two numbers and then calculate the summation ,subtraction,multiplication,division  of them


## Slide 13


Output?


## Slide 14


Example No(5)

مهما كان مراً، سيمر

Write program convert a number entered from the user to dollar ا

#include<stdio.h>
void main()
{       float R,D ;
         printf( "Enter the amount \n");
         scanf(“%f ”,&R);
         D=R/3.75 ;
         printf( "Dollar = %f ",D);
 }


## Slide 15


Output


## Slide 16


Example No(6)

مهما كان مراً، سيمر

float t , w , vol ;
  const float high=2.0 ;
  printf("Enter t , w \n");
  scanf(“%f %f”,&t,&w) ;
  vol = t*w*high ;
  printf("Valume = %f  \n",vol);


## Slide 17


Output


## Slide 18


Example No(7)

مهما كان مراً، سيمر

int r ;
const float PI = 3.14 ;
float circumference ;
printf(“Enter Two Numbers\n”);
scanf(“%d”,&r);
circumference = 2*PI*r ;
printf(“Circumference of circle = %f",circumference);


## Slide 19


Example No(7)

مهما كان مراً، سيمر


## Slide 20


Mathematics Functions

مهما كان مراً، سيمر

Some mathematics functions

sqrt  ( n )

fabs  ( n )

sin  ( n )

cos  ( n )

pow  ( x,y )

log  ( n )


## Slide 21


Mathematics Functions

مهما كان مراً، سيمر

1- sqrt ( 9 )  =  3   
2- pow ( 3,2 )  =  9   
3- sqrt ( pow ( fabs ( -4 ) , 3 )) = 
 sqrt ( pow ( 4.0 , 3 ) ) = sqrt ( 64.0 ) =  8.0


## Slide 22


Example No(8)

مهما كان مراً، سيمر

What is the output of the following :

int th ; 
float a,b;
print("Enter the 0: \n");
scanf(“%d “,&th);
a=sin(th) ;
b=cos(th) ;
print("sin = %f \n cos = %f \n ",a ,b);


## Slide 23


Output

مهما كان مراً، سيمر


## Slide 24


Output

مهما كان مراً، سيمر


## Slide 25


Mathematics Precedence

مهما كان مراً، سيمر

Brackets()

Multiplication ,Division, Modular(from right)

Addition ,Subtraction(from right)


## Slide 26


Mathematics Precedence

مهما كان مراً، سيمر

8 + ( 3*4 ) = 20    
10 / 2 * 3 = 15     
10 % 3 – 4 / 2 = 1 – 2 = - 1