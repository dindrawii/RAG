# Lecture No(1)



## Slide 1


Introduction to Computers
and

C	Programming Language


## Slide 2


2

An      Introduction  to         Programming  Language

2Hours

Agenda
Overview of computer  system and programming
History of C language
Component of a C program  Phases of C Programs  Header files &

Library functions

PAL
Purpose


## Slide 3


	Device capable of performing computations and  making logical decisions


What is a Computer?

3

رب اشرح لي صدري

Computers process data under the control of sets  of instructions called computer programs



## Slide 4


	Writing a set of instruction(program) to tell the  computer how to do a task.

4

رب اشرح لي صدري

	Instructions are written in a specific  programming language.

	Programming language is like human  language has many families with different  purposes.

Meaning Of Programming


## Slide 5


5

Some of Programming Languages Overview

رب اشرح لي صدري


## Slide 6


	Used on the first digital computers in 1940.

	Each instruction has a binary number  assigned to it.

	Use switches for 0 and 1.

	Hard and tedious.

6

رب اشرح لي صدري

Machine Language


## Slide 7


	Short words for binary instructions.

	Program is words and data.

	Simpler .

7

رب اشرح لي صدري

Assembler


## Slide 8


	High level language 1954.

	Familiar English words such as.
For,while,do,procedure,function.

	Scientific and general purpose programming

8

رب اشرح لي صدري

Fortran


## Slide 9


	Based on Algol 1970.

	Made structured programming popular.

9

رب اشرح لي صدري

Pascal


## Slide 10


	For writing operating systems and  programming utilities.
Unix.

10

رب  اشرح لي صدري

C


## Slide 11


	Object oriented 1980.

	Used today for applications and system  programming.

11

رب اشرح لي صدري

C++


## Slide 12


	Object-oriented language.

	Developed by sun Microsystems in 1990.

	Combine best ideas of Pascal, C and others.

12

رب  اشرح لي صدري

Java


## Slide 13


Evolved from BCPL (1967) and B (1970)  which were both type less.

13

رب  اشرح لي صدري

Developed by DENNIS RITCHIE in 1972 .

The development language of UNIX operating system.

History of C


## Slide 14


A strongly typed language.

14

رب اشرح لي صدري

	Hardware independent (portable)

Provides for dynamic memory allocation through the use of pointers.

History of C


## Slide 15


	Programming language our tools to execute the  work .

15

رب اشرح لي صدري

Low Level Language

-Communication tool	that the processor can  understand

High Level Language

-Communication tool	between the human	and  the   PC in such orders the human can understand

So we need an intermediary program that take a program written with high level language and translate it to machine language

Programming Language


## Slide 16


16

رب اشرح لي صدري

Compiler & Interpreter

	To convert code (source code) to binary code (object code / machine code) we use either compiler or interpreter

	Compiler

Scan and execute the program in one go.

	Interpreter

Scan and execute the program one line at a time


## Slide 17


17

رب اشرح لي صدري

Compiler

	Role of a Compiler

It reads the source code and provides an executable code.
Translates programs written in a high-level language to a language that the CPU can understand. 
The process is relatively complicated and takes time for analysis.
The executable code will be in machine-specific binary code. 
Total run time is more and occupies a large part of the memory.


## Slide 18


18

رب اشرح لي صدري

Compiler & Interpreter

	Role of an Interpreter

It converts program statements, line by line, into machine code.
Allows modification of the program while executing. 
Relatively lesser time is consumed for analysis as it runs line by line. 
Execution of the program is relatively slow as analysis takes place every time the program is run.


## Slide 19


19

رب اشرح لي صدري

Compiler & Interpreter


## Slide 20


Interpreter Vs Compiler


## Slide 21


Edit
Compile
Link
Load

5.	Execute

Loader puts program  in memory.

CPU takes each  instruction and executes it,  possibly storing new data  values as the program  executes.

the editor and stored  on disk.
Compiler creates  object code and stores  it on disk.

Linker links the object  code with the libraries

Loader

Primary Memory

Compiler

Editor

Linker

Primary Memory

.
.

.
.

.

.
.
.

Disk

Disk

Disk

CPU

Disk

Basics of a Typical C Program  Development Environment

Phases of C Programs:
Program is created in

21


## Slide 22


22

رب  اشرح لي صدري

C programs are created using a text editor. This is 
called  the source program.

	Converted to machine statements which are
	executed by computers.

	Compiler convert the statements in the source
	code to either an intermediate format (called an
	object file), or an executable format which can be
	run on the computer.

	
           There are a number of free compilers     available     on the Internet.

Information about Programming in C


## Slide 23


| File Extension | Type of File |
| --- | --- |
| .c | C Source file, created using  a text editor, contains  source program statements |
| .obj | Object file, intermediate file  generated by the compiler |
| .exe | Executable program  generated at the end of the  compiler and linking stages,  which can be run on the computer |

Information about Programming in C