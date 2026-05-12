# LectureNo(6)



## Slide 1


Conditional Structure 
(Decision)

Lecture No(6)


## Slide 2


PAL


## Slide 3


Control Structures

Computing problems
Solved by executing a series of actions in a specific order

Statements can beexecuted in sequence
One right after the other
No deviation from thespecified sequence

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

3


## Slide 4


Control Structures

The power of the program comes from
 the ability to take decision 
obey different sections of code according to different conditions  
Allow different sets of instructions to be executed depending on the outcome of a logical test.

Obey particular sections of code repeatedly

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

4


## Slide 5


The if Selection Structures

If (condition expression)
True(non-zero), the statement is executed and program goes on to next statement
If false, the statement is ignored and the program goes onto the next statement
If gives you the choice 
 of executing statement 
or skipping it.

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

5


## Slide 6


Selection  if (...)

Exampleif (x < 5 )  
       printf("low value“);

ركائز النجاح هى:الإراده، الصبر، والعمل

true

false

ماألذ النجاح بعد المشقة

6

The Syntaxif ((condition(s))
{
   block of one or more statement;
 }


## Slide 7


Example( 1 )

ركائز النجاح هى:الإراده، الصبر، والعمل

ماألذ النجاح بعد المشقة

7

void main()
{int number;
printf ("Type in your number: ");
scanf ("%d", &number);
if ( number < 0 )
	number = -number;
printf ("The absolute value is %d\n", number);
return 0;
}

Program to calculate the absolute value of an integer


## Slide 8


Example(2)

main()
{	  int a;  
      printf(“Enter a number :”);
      scanf(“%d”,&a); 
      if(a % 2 == 1)
    printf(“The value of a is odd.”);

}

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

8


## Slide 9


Selection  if ( ) … else

Also possible to make two way selection
If the expression is true, statement1 isexecuted
Otherwise statement2is executed

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

9


## Slide 10


Selection  if ( ) … else

Syntaxif (condition)      statement1;else  statement2;
Exampleif (x < 5)       	
	   printf("low x");   else  
    	   printf(" high x" );

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

true

false

print “low x”

10


## Slide 11


Example(3)

main()
{	int a;  
    scanf(“%d”,&a); 
    if	(a % 2 == 1)
 printf(“The value of a is odd.”);
 else
	 printf ("The number is even.\n");

}

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

11


## Slide 12


if…else Selection Statement

ركائز النجاح هى:الإراده، الصبر، والعمل

ماألذ النجاح بعد المشقة

12

Good Programming Practice

Indent both body statements of an if…else statement.

If there are several levels of indentation, each level should be

indented the same addi­tional amount of space.


## Slide 13


Example(4):

{     int  a,b,c;
        printf(“Enter three numbers”);
     scan(“%d %d %d “,&a,&b,&c); 
     if ((a>=b) && (a>=c))
            printf(“The largest number  is: %d ”, a);
       if ((b>=a)&& (b>=c))
 	    printf(“The largest number  is: %d ”, b);
       if ((c>=a)&& (c>=b))
            printf(“The largest number  is: %d ”, c);

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

13


## Slide 14


Testing for ranges

ركائز النجاح هى:الإراده، الصبر، والعمل

ماألذ النجاح بعد المشقة

14

if (x >= 5) && (x <= 10)  
	printf(“in range");

if (5 <= x <= 10)  
         printf(“in range");

?


## Slide 15


Testing for ranges

ركائز النجاح هى:الإراده، الصبر، والعمل

ماألذ النجاح بعد المشقة

15

if (x >= 5) && (x <= 10)  
	printf(“in range");

if (5 <= x <= 10)  
         printf(“in range");

YES

NO !


## Slide 16


Other operations on characters

char ch='d';
ch=ch+1;

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

16

c will be the next letter ‘e’

char ch='d';
ch=ch+'A'-'a';

c will be  the corresponding uppercase letter ‘D’

This works for character codes such as ASCII, in which the codes for consecutive letters are consecutive numbers.

A more portable way: <ctype.h> : toupper(c), tolower(c)


## Slide 17


Testing for character ranges

char ch;
scanf(“%c”,&ch);
if (ch >= 'a' )&&(ch <= 'z') 
		printf("lowercase char\n"); 
if (ch >= ‘A‘)&&(ch <= ‘Z') 
		printf(“uppercase char\n"); 
if (ch >= ‘0‘) &&(ch <= ‘9') 
		printf(“digit char\n");

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

17


## Slide 18


Compound Statements

Consider the need for 
multiple statements to 
be controlled by the if
This is calleda compoundstatement
Group thestatements incurly brackets

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

Statement1;
Statement2;
Statement3;

18


## Slide 19


Compound Statements

Exampleif (x < 5)   {       x = x + 10;       printf(“%d”,x);   }

Note the use of indenting and white space in the source code for readability.

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

19


## Slide 20


Compound Statements

Example:	
 if ( grade >= 60 )     	           	printf(“Passed.”);
else
 { printf("Failed.“);
 printf (“You must take this course again." );
}

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

Without the braces, the statement
printf( "You must take this course again.\n" ); would be executed automatically

20


## Slide 21


Compound Statements

Each of the terms if and else can be compound

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

if (height < 1.4)
{
  price=30;
  type="child";
}
else
{
  price=50;
  type="adult";
}

21


## Slide 22


ConfusingEquality&Assignment

Does not ordinarily cause syntax errors.
Any expression that produces a value can be used in control structures. 
Nonzero values are true, zero values are false. 

if (payCode == 4 )
     printf("You get a bonus! “);
 if (payCode = 4 )
     printf(" You get get a bonus!“) ;

ماألذ النجاح بعد المشقة

ركائز النجاح هى:الإراده، الصبر، والعمل

22