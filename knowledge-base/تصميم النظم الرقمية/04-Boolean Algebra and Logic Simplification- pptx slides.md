# 04-Boolean Algebra and Logic Simplification- pptx slides



## Slide 1


1

Boolean Algebra and Logic Simplificationالجبر البولياني والتبسيط المنطقي

Lesson 4:


## Slide 2


Summary

Boolean Algebra الجبر البولياني

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 3


Summary

Boolean Addition and Multiplication الجمع والضرب البولياني

Addition is equivalent to the OR operation. The sum term is 1 if one or more if the literals are 1. The sum term is zero only if each literal is 0.
في الجبر البولي، الجمع يكافيء عملية OR. نتيجة جمع الحدود تكون «1» اذا كان أي حد فيها يساوي «1». نتيجة الجمع تكون «0» اذا كانت كل الحدود تساوي «0».

In Boolean algebra, multiplication is equivalent to the AND operation. The product of literals forms a product term. The product term will be 1 only if all of the literals are 1.
في الجبر البولي، الضرب يكافيء عملية AND. نتيجة ضرب الحدود تكون «0» اذا كان أي حد فيها يساوي «0». نتيجة الضرب تكون «1» اذا كانت كل الحدود تساوي «1».

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 4


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

A = 1, B = 0 and C = 1

A = 1, B = 0 and C = 0.


## Slide 5


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Commutative Laws قانون التبديل

The commutative laws are applied to addition and multiplication. For addition, the commutative law states
In terms of the result, the order in which variables are ORed makes no difference.

A + B = B + A

For multiplication, the commutative law states
In terms of the result, the order in which variables are ANDed makes no difference.

AB = BA


## Slide 6


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Associative Laws قانون الترابط

The associative laws are also applied to addition and multiplication. For addition, the associative law states
When ORing more than two variables, the result is the same regardless of the grouping of the variables.

A + (B +C) = (A + B) + C

For multiplication, the associative law states
When ANDing more than two variables, the result is the same regardless of the grouping of the variables.

A(BC) = (AB)C


## Slide 7


Summary

Distributive Lawقانون التوزيع

The distributive law is the factoring law. A common variable can be factored from an expression just as in ordinary algebra. That is

A(B+ C) = AB + AC

The distributive law can be illustrated with equivalent
circuits:

B + C

X

B C
A

AB

X

A B

A C

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

AC

AB + AC

A(B+ C)


## Slide 8


Summary

Distributive Law  2

The distributive law2

A + B.C = (A+B( . (A+C)

The distributive law2 can be illustrated with equivalent
circuits:

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

)A+B( . (A+C)

A + (B.C)


## Slide 9


Summary

Rules of Boolean Algebra قوانين الجبر البولياني

1.	A + 0 = A

7.	A . A = A

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 10


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Proving Rules of Boolean Algebra using Truth Table

All rules of Boolean Algebra can be proven using truth table techniques. 
كل قوانين الجبر البولي يمكن اثباتها بجداول الحقيقة.

باستخدام جداول الحقيقة اثبت ان: A + AB = A
		Using a truth table prove Rule 10, which states 		that A  + AB = A


## Slide 11


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Rules of Boolean Algebra

Rule 10, which states that A  + AB = A, can be proven by applying earlier rules as follows:
A + AB 	        
		        = A (1 + B)
= A (1) 
= A


## Slide 12


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Rules of Boolean Algebra


## Slide 13


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Rules of Boolean Algebra

Rule 12, which states that (A + B)(A + C) = A + BC, can be proven by applying earlier rules as follows:
(A + B)(A + C) 
			= AA + AC + AB + BC
	= A + AC + AB + BC
	= A(1 + C + B) + BC
	= A . 1 + BC
	= A + BC


## Slide 14


Summary

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

Exercise


## Slide 15


Summary

DeMorgan’s Theoremنظرية دي مورقان

DeMorgan’s 1st Theorem
The complement of a product of variables is equal to the sum of the complemented variables.
AB = A + B
Applying DeMorgan’s first theorem to gates:

Output

Inputs

| A | B | AB |  | A + B |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 |  | 1 |
| 0 | 1 | 1 |  | 1 |
| 1 | 0 | 1 |  | 1 |
| 1 | 1 | 0 |  | 0 |

A + B

A
B

AB

A
B

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

NAND

Negative-OR


## Slide 16


Summary

DeMorgan’s Theorem

DeMorgan’s 2nd	Theorem
The complement of a sum of variables is equal to the product of the complemented variables.
A + B = A . B
Applying DeMorgan’s second theorem to gates:

Inputs	Output

AB

A B

A + B

A B

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

NOR

| A	B	A + B	AB |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Negative-AND |  | 0 | 0 | 1 |  | 1 |
|  |  | 0 | 1 | 0 |  | 0 |
|  |  | 1 | 0 | 0 |  | 0 |
|  |  | 1 | 1 | 0 |  | 0 |


## Slide 17


Apply DeMorgan’s theorem to remove the
overbar covering both terms from the expression 
                   X = C + D.
طبق نظرية دي مورقان للتخلص من البار اعلى حدي التعبير اعلاه

To apply DeMorgan’s theorem to the expression, you can break the overbar covering both terms and change the sign between the terms. This results in:
 X = C=. D. 
Deleting the double bar gives 
X = C . D.

Summary

DeMorgan’s Theorem

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 18


C

D

Summary

Boolean Analysis of Logic Circuits التحليل البولياني للدوائر المنطقية

جد قيمة X ثم طبق قواعد الجبر البولي لتبسيط قيمة X

C (A + B )

X = C (A	B) + D = A B C + D

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved

X

بتطبيق قانون دي مورقان وقانون التوزيع:


## Slide 19


Summary

SOP and POS forms

Boolean expressions can be written in the sum-of-products form (SOP) or in the product-of-sums form (POS). 

These forms can simplify the implementation of combinational logic. In both forms, an overbar cannot extend over more than one variable.

An expression is in SOP form when two or more product terms are summed as in the following examples:
A B C + A B	A B C + C D	C D + E
An expression is in POS form when two or more sum terms are
multiplied as in the following examples:
)A + B)(A + C)	(A + B + C)(B + D)	(A + B)C

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 20


Summary

صيغة SOP و صيغة POS

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 21


Implementing a SOP expression is done by first forming the AND terms; then the terms are ORed together.

تنفيذ دوائر SOP التتابعية يتم بتشكيل بوابات AND بعدد المضروبات، ثم بوابة OR واحدة لتجميع المضاريب.

Summary

Implementing SOPCombinational Logic
تنفيذ دوائرٍSOP التوافقية


## Slide 22


Summary

Implementing SOP Combinational Logic
تنفيذ دوائر SOP المنطقية

Example

Solution


## Slide 23


Show the circuit that will implement the Boolean expression:

(Assume that the variables and their complements are available.)
ارسم الدائرة التي تنفذ التعبير البولياني:  
افترض أن المتغيرات ومتمماتها  متوفّرة.

Implementation of SOP
تنفيذ دوائر SOP المنطقية

SOP

Example

Solution


## Slide 24


When the output of a SOP form is inverted, the circuit is called an AND-OR-Invert circuit. The AOI configuration lends itself to product-of-sums (POS) implementation.

Summary

An example of an AOI implementation is shown. The output  expression can be changed to a POS expression by applying DeMorgan’s theorem twice.

AND-OR-Invert AOI Circuits

POS

AOI

DeMorgan


## Slide 25


عندما يتم نفي خرج صيغة SOP، فإن الدائرة الناتجة تسمى AOI AND-OR-Invert circuit
AOI تكافيء دائرة POS

Summary

المثال أدناه يوضح تنفيذ AOI. بتطبيق نظرية دي مورقان يصبح الناتج في صيغة POS

دوائر AOI

POS

AOI

DeMorgan


## Slide 26


Summary

SOP Standard form

In SOP standard form, every variable in the domain must appear in each term. This form is useful for constructing truth tables or for implementing logic in PLDs.
You can expand a nonstandard term to standard form by multiplying the term by a term consisting of the sum of the missing variable and its complement.

Convert X = A B + A B C to standard form.
The first term does not include the variable C. Therefore, multiply it by the (C + C), which = 1:
X = A B (C + C) + A B C
= A B C + A B C + A B C

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 27


Summary

SOP Standard form 
صيغة SOP المعيارية

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 28


Summary

POS Standard form

In POS standard form, every variable in the domain must appear in each sum term of the expression.
You can expand a nonstandard POS expression to standard form by adding the product of the missing variable and its complement and applying rule 12, which states that (A + B)(A + C) = A + BC.

Convert X = (A + B)(A + B + C) to standard form.

The first sum term does not include the variable C. Therefore, add C C and expand the result by rule 12.
X = (A + B + C C)(A + B + C)
= (A +B + C )(A + B + C)(A + B + C)

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 29


Summary

POS Standard form 
صيغة POS المعيارية

Floyd, Digital Fundamentals, 10th ed

© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved


## Slide 30


Summary

NAND gates are sometimes called universal gates because  they can be used to produce the other basic Boolean functions.  
بوبات NAND تسمى شاملة لانه يمكن استخدامها لتكوين كل الدوال البوليانية الاساسية الاخرى

بوابة NAND الشاملة

Inverter

A

AND gate

A

B

AB

A

B

A + B

OR gate

A

B

NOR gate

NAND Universal Gate


## Slide 31


Summary

Implement                      using only NAND gates

NAND Logic


## Slide 32


Summary

NOR gates are also universal gates and can form all of the basic gates.

Inverter

A

OR gate

A

B

A +  B

A

B

AB

AND gate

A

B

AB

NAND gate

بوابة NOR الشاملة

NOR Universal Gate


## Slide 33


Summary

NOR Logic


## Slide 34


_No readable text found on this slide._


## Slide 35


The associative law for addition is normally written as
A + B = B + A
(A + B) + C = A + (B + C)
AB = BA
A + AB = A

© 2008 Pearson Education


## Slide 36


The Boolean equation AB + AC = A(B+ C) illustrates
the distribution law
the commutative law
the associative law
DeMorgan’s theorem

© 2008 Pearson Education


## Slide 37


3. The Boolean expression A . 1 is equal to
a.	A
b.	B
c.	0
d.	1

© 2008 Pearson Education


## Slide 38


4. The Boolean expression A + 1 is equal to
a.	A
b.	B
c.	0
d.	1

© 2008 Pearson Education


## Slide 39


The Boolean equation AB + AC = A(B+ C) illustrates
the distribution law
the commutative law
the associative law
DeMorgan’s theorem

© 2008 Pearson Education


## Slide 40


6. A Boolean expression that is in standard SOP form is
the minimum logic expression
contains only one product term
has every variable in the domain in every term
none of the above

© 2008 Pearson Education


## Slide 41


© 2008 Pearson Education

Quiz


## Slide 42


2. The truth table shown is for 
	a. a NAND gate
	b. a NOR gate
	c. an exclusive-OR gate
	d. an exclusive-NOR gate

© 2008 Pearson Education

Quiz


## Slide 43


3. An LED that should be ON is
	a. LED-1
	b. LED-2
	c. neither
	d. both

© 2008 Pearson Education

Quiz


## Slide 44


© 2008 Pearson Education

Quiz


## Slide 45


6. The circuit shown will have identical logic out if all gates are changed to 
	a. AND gates
	b. OR gates
	c. NAND gates
	d. NOR gates

© 2008 Pearson Education

Quiz

A

B

C

D


## Slide 46


7. The two types of gates which are called universal gates are
	a. AND/OR
	b. NAND/NOR
	c. AND/NAND
	d. OR/NOR

© 2008 Pearson Education

Quiz


## Slide 47


8. The circuit shown is equivalent to an
	a. AND gate
	b. XOR gate
	c. OR gate
	d. none of the above

© 2008 Pearson Education

Quiz

A

B


## Slide 48


9. The circuit shown is equivalent to
	a. an AND gate
	b. an XOR gate
	c. an OR gate
	d. none of the above

© 2008 Pearson Education

Quiz

A

B


## Slide 49


10. During the first three intervals for the pulsed circuit shown, the output of 
	a. G1 is LOW and G2 is LOW
	b. G1 is LOW and G2 is HIGH
	c. G1 is HIGH and G2 is LOW 	
	d. G1 is HIGH and G2 is HIGH

© 2008 Pearson Education

Quiz

A

B

C

D

A

B

C

D

G1

G2

G3