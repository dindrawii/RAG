# LectureNo(3)



## Slide 1


Lecture No(3)

Output &
 Variables


## Slide 2


PAL


## Slide 3


Applications remember numbers and other data in the computer’s memory and access that data through application elements called variables.

ليس العيب ان تخطئ انما العيب ان تصر عليه

Variables

A variables are spaces in the memory to store  information. for use later in an application.

To use variables, you have to declare them

Compilation Errors occurs when 
you try to use a variable that hasn't been declared


## Slide 4


type   name;

ليس العيب ان تخطئ انما العيب ان تصر عليه

Variable Declaration

Declaration
Provides the compiler with a definitive	list   of the variables
informs the compiler how much space must   be reserved for each variable when	the program is run.

A variable declaration specifies the name and type of a variable.


## Slide 5


ليس العيب ان تخطئ انما العيب ان تصر عليه

Variable Declaration

A variable’s name enables the application to access the value of the variable in memory—the name can be any valid identifier.

A variable’s type specifies what kind of information is stored at that location in memory.


## Slide 6


ليس العيب ان تخطئ انما العيب ان تصر عليه

Variables Names

Names may contain letters, digits and underscores

The first character must be a letter or an underscore.
the underscore can be used but watch out!!

Case matters!

C keywords cannot be  used as variable names.

Special characters cannot be  used in a variable name

Spaces cannot be  used in a variable name


## Slide 7


ليس العيب ان تخطئ انما العيب ان تصر عليه

Variables Names

Suggestions regarding variable names

DO: use variable names that are descriptive

AVOID:  variable names starting with an underscore
	often used by the operating system and easy to miss

AVOID:  using uppercase only variable names
	generally these are pre-processor macros (later)


## Slide 8


ليس العيب ان تخطئ انما العيب ان تصر عليه

Variables Names

Suggestions regarding variable names

present, hello, y2x3, r2d3, ...		/* OK */
_1993_tar_return		   /* OK but don’t */
Hello#there				      /* illegal */
double			         /* shouldn’t work */
2fartogo					    /* illegal */


## Slide 9


Data types tell the compiler which type of data is used for processing

ليس العيب ان تخطئ انما العيب ان تصر عليه

Data Types

There is a lot of different possible types in C.  In fact it is possible for us to define our own,  but there is no need to do this right away there  are some basic types which are provided by C  ready for use.

The names of these types are all reserved  words in C


## Slide 10


There are only a few basic data types in C

ليس العيب ان تخطئ انما العيب ان تصر عليه

Basics Types

int : an integer of fixed length, typically reflecting the natural size of integers on the host machine (i.e., 32 or 64 bits)

char : a single byte, capable of holding one character

float : single-precision floating point

double :	double precision floating point


## Slide 11


There are a number of qualifiers which can be applied to the basic types

ليس العيب ان تخطئ انما العيب ان تصر عليه

Basics Types

short int : 
"shorter" int, <= number of bits in an int
can also just write "short"

length of data

long int:		
a "longer int", >= number of bits in an int
	often the same number of bits as an int
	can also just write "long"

long double	
generally extended precision floating point


## Slide 12


There are a number of qualifiers which can be applied to the basic types

ليس العيب ان تخطئ انما العيب ان تصر عليه

Basics Types

signed and unsigned

unsigned int 		
an int type with no sign 
if int has 32-bits, range from 0..232-1
also works with long and short

unsigned char	
a number from 0 to 255

signed char	
a number from –128 to 127 (8-bit signed value)
very similar to byte in Java


## Slide 13


All types have a fixed size associated with them

ليس العيب ان تخطئ انما العيب ان تصر عليه

Basics Types

this size can be determined at compile time

DATA				     Bytes Required
The letter x (char)			           1
The number 100	 (int)			            4
The number 120.145 (double)		  8

Example storage requirements

These numbers are highly variable between C compilers and computer architectures.  
Programs that rely on these figures must be very careful to make their code portable (ie. Try not to avoid relying on the size of the predefined types)


## Slide 14


int sum;

ليس العيب ان تخطئ انما العيب ان تصر عليه

Variable Declaration and Assignment

To assign values to variables using the = assignment operator:

d=3;

sum=a+g;

The variables can also be initialized when declared.

int  sum = 0;
 int   number1 =1,number2 = 2,sum = 0;

Several variables of the same type may be declared in one declaration.

int	 number1, number2, sum ;


## Slide 15


Unformatted Functions

ليس العيب ان تخطئ انما العيب ان تصر عليه

Output Function

putchar(‘A’);

putchar(x);

puts(“Hello”);

puts(a);

Formatted Functions

It gives the user control over how  text
and numerical data are to be laid out  on the screen

printf();


## Slide 16


The printf function is used to output information (both data from variables and text) to standard output.

ليس العيب ان تخطئ انما العيب ان تصر عليه

Formatted Printing

A C library function in the <stdio.h> library.

Takes a format string and parameters for output.

printf(format string, arg1, arg2, …);

The format string contains:

Literal text:        is printed as is without variation

Escaped sequences:  special characters preceded
 by \

e.g. printf("The result is %d and %d\n", a, b);


## Slide 17


ليس العيب ان تخطئ انما العيب ان تصر عليه

Formatted Printing

The format string contains:

Conversion specifiers(Blank fields) : introduced by % character followed by a single character indicates (usually) that a variable is to be printed at this location in the output stream.

The variables to be printed must appear in the parameters to printf following the format string, in the order that they appear in the format string.


## Slide 18


ليس العيب ان تخطئ انما العيب ان تصر عليه

Conversion Specifiers

Specifier		            Meaning
        %c			           Single character
        %d		              Signed decimal integer
        %x                           Hexadecimal number
        %f		      Decimal floating point number
	    %e		      Floating point in “scientific notation”
        %s		      Character string (more on this later)
        %u		      Unsigned decimal integer
        %ld, %lld	       long, and long long

There must be one conversion specifier for each argument being printed out.

Ensure you use the correct specifier for the type of data you are printing.


## Slide 19


ليس العيب ان تخطئ انما العيب ان تصر عليه

Escape Character

Are invisible on the screen.

They have special purposes usually to do with  cursor movement.

They are written into an ordinary string by  typing a backslash character \ followed by some  other character. These characters are listed  below.


## Slide 20


Escape Character

\b	:            backspace BS
\n :            new line
\t :             horizontal tab HT
\v :             vertical tab
\" :             double quote
\' :               single quote character '
\\ :               backslash character \ 
\a	:	          Bell (alert)
\xhh :        ASCII char specified by hex digits hh
\ooo		ASCII char specified by octal digits ooo


## Slide 21


#include <stdio.h>
int main ( )
{
printf ("Hello, World!\n");
     return 0;
}

ليس العيب ان تخطئ انما العيب ان تصر عليه

Printing A line of text

#include <stdio.h>

Preprocessor directive

Tells	computer to	load contents of a certain file

<stdio.h>	allows	standard	input/output operations


## Slide 22


ليس العيب ان تخطئ انما العيب ان تصر عليه

Printing A line of text

int main()

C programs contain one or more functions,  exactly one of which must be main

Parenthesis used to indicate a function

int means that main "returns“ an integer  value

Braces ({ and }) indicate a block

The bodies of	all functions must be   contained in braces


## Slide 23


ليس العيب ان تخطئ انما العيب ان تصر عليه

Printing A line of text

printf( "Welcome to C!\n" );

Instructs computer to perform an action

Specifically, prints the string of  characters within quotes (“ ”)

Entire line called a statement

All statements must end with a semicolon (;)

Escape character (\)

Indicates that printf should do something out of the ordinary

\n is the newline character


## Slide 24


ليس العيب ان تخطئ انما العيب ان تصر عليه

Printing A line of text

return 0;

A way to exit a function

return	0,	in	this	case,	means	that	the  program terminated normally

Right brace }

Indicates end of main has been reached

Linker

When a function is called, linker locates  it in the library

Inserts it into object program

If function name is misspelled, the linker  will produce an error because it will not be  able to find function in the library


## Slide 25


#include <stdio.h>
int main ( )
{
      printf ("Hello, World!\n");
      printf (“\”Engineering \t College \”");
       printf (“C Programming \n First Example");
       printf (“\n\n\a Welcome");
        return 0;
}

ليس العيب ان تخطئ انما العيب ان تصر عليه

Example No(2)


## Slide 26


#include <stdio.h>
void main() {
	int x,y;
   x=7;
   y=x;
	 char ch=‘A', ch2='f';
    float z=2.5;
	  printf("%d  %d \n %c %c \n %f", 
                 x,y,ch,ch2,z);
}

ليس العيب ان تخطئ انما العيب ان تصر عليه

Example No(3)


## Slide 27


#include <stdio.h>
int main() {
	int ten=10,x=42;
	char ch1='o', ch2='f';
	printf("%d%c%c%d is %f\n", 
            ten,ch1,ch2,x, 1.0*x / ten );
	return 0;
}

ليس العيب ان تخطئ انما العيب ان تصر عليه

Example No(4)