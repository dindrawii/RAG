# Measuerement Lecture Notes(All Lectures) from Lect1 to Lect9



## Page 1


1
Measurements and Instrumentation
جامعـة السـودان
للعلـوم والتكنولـوجيا
كلية الهندسة
مدرسة الهندسة اإللكترونية
www.sustech.edu
SUDAN UNIVERSITY
OF SCIENCE & TECHNOLOGY
COLLEGE OF  ENGINEERING
SCHOOL OF ELECTRONICS
ENGINEERING
Course Lecturer : Khalifa Eltayeb
Collected and prepared by Dr.Sami Hasan salih
Dec. 2013


## Page 2


2
Measurements and Instrumentation
Course Name: Measurements and Instrumentation
Course Objective: To introduce the theory and applications of measurement and instrumentation
systems. Study the characteristics of different instrumentation systems. To design signal conditioning
circuits corresponding to the measurement purposes.
Course contents and weekly coverage:
Weeks
Topics
Part-1; Basic Concepts
1.
Prologue; Terms and Definitions, Error, IS
2.
The Basic Device (d'Arsonval): Scales
3.
Multi-Range Ammeter (Ayrton Shunt)
4.
Voltammeter
5.
Ohmmeter
Test No. One
Part-2; Classic Measurements
6.
Measurement Bridges
7.
AC Circuits Measurements
8.
Analysis of AC Bridges
Test No. Two
Part 3; Digital Measurements Devices
9.
ADC and DAC : Basic Concepts
Test No. Three
Marks Distribution:
Class Work: 25
Lab: 25
Final Exam: 50
Instructor: Sami H. O. Salih
sami.salih@sustech.edu
Office hours:   Saturday 12:00 PM – 2:00PM
Thursday   2:00 PM – 4:00PM
References:
 S Tumanski, Principles Of Electrical Measurement, Taylor & Francis, 2006
 Electrical technology text Book, B.L. Theraja.
 Lab Sheet.


## Page 3


3
Measurements and Instrumentation
Definitions
The Oxford Dictionary explains the term measure as “ascertain the size, amount or
degree of (something) by using an instrument or device marked in standard units or by
comparing it with an object of known size” (from the Latin mensurare – to measure).
The International Bureau of Weights and Measures (BIPM) define the term
measurements as   "The science of measurement, embracing both experimental and
theoretical determinations at any level of uncertainty in any field of science and
technology."
The International ISO Vocabulary proposes following definitions: Measurement is a
process of experimentally obtaining information about the magnitude of a quantity.
Measurement implies a measurement procedure based on a theoretical model. In practice
measurement presupposes a calibrated measuring system, possibly subsequently verified.
The measurement can change the phenomenon, body or substance under study such that
the quantity that is actually measured differs from the value intended to be measured and
called the measurand.
Other terms are in use, for example “scientific instrumentation” (or just instrumentation)
and “metrology”. The scientific instrumentation is often used as a synonym of
measurements, and the metrology is assumed as a science about measurements. Thus, the
measurements will be treated narrower, as a technique or engineering of measurements.
Measurement Terminologies
1) Meter; it’s the tool that can make the measure in one way for specific type (ohm,
watt, etc) to get the quantity in defined unit.
2) Measuring Process; group of steps lead to get the wanted quantity.
3) Measure domain; the domain that the Meter Pointer can move among, it’s
proportional to measurement accuracy.
4) Accuracy; The degree of closeness of measurements of a quantity to that
quantity's actual (true) value so it’s required reference value.
5) Precision; also called reproducibility or repeatability, is the degree to which
repeated measurements under unchanged conditions show the same results
Lecture One
1.1 Prologue
Part-1: Basic Concepts


## Page 4


4
Measurements and Instrumentation
Figure 1. Accuracy vs.  precision
6) Sensitivity; the ability of the meter to sense small amounts of the quantity.
7) Response; Speed of transition from the status of the initial measurement to the
desired one.
Classification of electrical measurements according to the accuracy
A.  Laboratory Meters; usually less in accuracy (less cost), most of them are
educational and tolerate errors.
B. Basic Meters; used on control and coordinate center, beside its use on
adjustment of the national electrical network parameters.
C. Calibration meters; most accurate (most expensive) and used to calibrate other
meters during manufacturing.
Measurement Errors
A perfect measurement process is impracticable, because of the various errors sources;
A.
Human Errors; refer to the bad result observation, bad calibration or
mathematical errors. For the observation it’s depend on the eye angle at the
time of capture the pointer reading. This can be avoided by using a mirror
behind the pointer and take the value when the pointer matches its image in
the mirror.


## Page 5


5
Measurements and Instrumentation
B.
Systematic errors; occur regularly when capturing any reading, can be divided
into two types;
1. Measurement tools errors; defects in the meter mainly because of aging of
mechanical components, or bad calibrator, and can avoided by:
i.
Select of appropriate device,
ii.
Calibrate the device, and
iii.
Apply a correction factor after determined the error.
2. Environment errors; because of the surrounding factors such as temperature,
humidity, pressure, gravity, and electromagnetic fields.
C.
Random Errors; irregular and for undefined reasons.  Although it can be
corrected be take the statistically most likely value;
𝑥= 𝑥̅ ± ∆𝑥
(1.1)
Proportional Error
𝜀=
∆𝑥
𝑥
(1.2)
Percentage Proportional Error
𝜀% =
∆𝑥
𝑥 × 100
(1.3)
Uncertainty
When rewrite the equation (1.1) in the form of
𝑥̅ −∆𝑥 ≤ 𝑥 ≤ 𝑥̅ + ∆𝑥
(1.4)
Which can be read as follows: the result of measurement 𝒙 is determined with the
dispersion ±∆𝒙 around the true value 𝒙̅ (bearing in mind that ±∆𝒙 is an absolute error
of measurement).
According to the concept presented in the Guide the dependence (1.4) should be
substituted by the dependence
𝑃𝑟( 𝑋0 −𝑢≤ 𝑥 ≤ 𝑋0 + 𝑢 ) = 1 + 𝛼
(1.5)
Which should be interpreted as follows: the result of measurement 𝒙 is determined
with the uncertainty ±𝒖 around the estimated value 𝑿𝟎 with the level of confidence (1-
u). Symbol 𝑷𝒓in the equation (1.5) denotes the probability.


## Page 6


6
Measurements and Instrumentation
Figure 2. The dependence between the uncertainty and costs of measurements
Exercise:
The measured impedance of an electronics device experiment gives the following
readings: 98, 102, 91, 107, 115 ohm, find impedance value?
Note:
More Error Calculations will br provided in a separated Lecture
Notes Sheets


## Page 7


7
Measurements and Instrumentation
Reference System
Refer to the globally known systems to define the measurement units, there are four
references systems as follow;
1)
International system of Unit (SI); International.
2)
Primary Standard System; national.
3)
Secondary Standard System; private laboratory.
4)
Working Standard; manufactures.
Electrical Unit
Table 1.
Basic and Derived SI Units


## Page 8


8
Measurements and Instrumentation
Lecture Two
1.2 The Basic Device (d’Arsonval)
Part-1: Basic Concepts
The Permanent Magnet moving coil (PMMC) Analog meters indicate the quantity to be
measured by a pointer and scale that is interoperated by the user.
D’Arsonval the basic device
This type of meter movement is a current measuring device which is used in the
ammeter, voltmeter, and ohmmeter. Basically, both the ammeter and the voltmeter are
current measuring instruments, the principal difference being the method in which they
are connected in a circuit. While an ohmmeter is also basically a current measuring
instrument, it differs from the ammeter and voltmeter in that it provides its own source
of power and contains other auxiliary circuits.
Figure 3. Moving Coil (d’Arsonval)
Theory behind the functioning of d’Arsonval
A permanent-magnet moving-coil movement is based upon a fixed permanent magnet
and a coil of wire which is able to move. When the switch is closed, causing current
through the coil, the coil will have a magnetic field which will react to the magnetic field
of the permanent magnet. The bottom portion of the coil will be the north pole of this
electromagnet. Since opposite poles attract, the coil will move to the position shown in
figure 4(A).


## Page 9


9
Measurements and Instrumentation
The coil of wire is wound on an aluminum frame, or bobbin, and the bobbin is supported
by jeweled bearings which allow it to move freely. This is shown in figure 4(B). To use
this permanent-magnet moving-coil device as a meter, two problems must be solved.
First, a way must be found to return the coil to its original position when there is no
current through the coil. Second, a method is needed to indicate the amount of coil
movement. The first problem is solved by the use of hairsprings attached to each end of
the coil as shown in figure 4(B). These hairsprings can also be used to make the
electrical connections to the coil.
With the use of hairsprings, the coil will return to its initial position when there is no
current. The springs will also tend to resist the movement of the coil when there is
current through the coil. When the attraction between the magnetic fields (from the
permanent magnet and the coil) is exactly equal to the force of the hairsprings, the coil
will stop moving toward the magnet.
As the current through the coil increases, the magnetic field generated around the coil is
increased. The stronger the magnetic field around the coil, the farther the coil will
move. This is a good basis for a meter. But, how will you know how far the coil moves? If
a pointer is attached to the coil and extended out to a scale, the pointer will move as
the coil moves, and the scale can be marked to indicate the amount of current through
the coil. This is shown in figure 4(C).
Figure 4. D’Arsonval functionality


## Page 10


10
Measurements and Instrumentation
Two other features are used to increase the accuracy and efficiency of this meter
movement. First, an iron core is placed inside the coil to concentrate the magnetic
fields. Second, curved pole pieces are attached to the magnet to ensure the turning
force on a coil increases steadily as the current increases. These same curved pole
pieces are found in a motor.
Use d’Arsonval in DC circuits
D’Arsonval for DC measurement
The coil in d’Arsonval made off very delicate wires which can only tolerant small current
(<50µA) this mean that the capacity of the basic device it relatively weak. So parallel
resistance (Rsh) is required to retails the current between the coil and the resistant.
Figure 5. Using of the basic d’Arsonval in DC measurements
From Ohm’s Law
Vm = Im . Rm
As Rsh was parallel connected with the coil, so its voltage equal to the coil voltage
Vm = Vsh


## Page 11


11
Measurements and Instrumentation
And as the equivalent current equal the total of all sub-current
I = Im + Ish
For given branch current and voltage, thus branch resistant is:
𝑅𝑠ℎ=
𝑉𝑠ℎ
𝐼𝑠ℎ=
𝐼𝑚 .  𝑅𝑚
𝐼−𝐼𝑚
(2.1)
So the parallel resistant is just a way to maximize the range of   D’Arsonval.
η can be defined as magnification factor and equal to
η = I Im
⁄
(2.1)
So we can rewrite the branch resistant equation as
𝑅𝑠ℎ=
(𝐼𝑚 .𝑅𝑚)
𝐼𝑚
⁄
(𝐼−𝐼𝑚)
𝐼𝑚
⁄
=
𝑅𝑚
(η−1)
(2.1)
Example:
1) Assuming a d’Arsonval measurement device with following specifications. Find the
value of the parallel resistor needed to allow the device read 10mA?
Rm = 100 Ω, Ím = 1mA
Note: other solution can be by using equation (2.1) then using the formula
𝑹𝒔𝒉=
𝑹𝒎
(𝛈−𝟏)
Exercise:
2) A basic d’Arsonval movement with a full-scale deflection of 50 μA and internal
resistance of 500Ω is used as a DC voltmeter. Determine the value of the multiplier
resistance needed to measure a voltage range of 0-10V.


## Page 12


12
Measurements and Instrumentation
Lecture Three
1.3 Multi-Range Ammeter
Part-1: Basic Concepts
The range of the DC ammeter is extended by a number of shunts, selected by a range
switch. The resistors are placed in parallel to give different current ranges. Switch S
(multi position switch) protects the meter movement from being damage during range
changing.
Individual Shunts
Figure 6. Individual Shunts
𝐑𝐬𝐡=
𝐈𝐦∗ 𝐑𝐦
𝐈− 𝐈𝐦
(3.1)
When the switch is not perfect and be in-between two positions, all the input current
will pass through the ammeter, which can damage its resistance and sensitivity
Ayrton Shunt
Also known as the universal shunt; because it’s used on multi-range ammeter. It’s
eliminating the possibility of the meter movements being in the circuit without any
shunt resistance. It may be used with a wide range of meter movements.
Group of Rsh are used and the range can be selected throw changing the switch
situation (Rang Selector Switch) that defined the value of the applied resistor.


## Page 13


13
Measurements and Instrumentation
Figure 7. Ayrton Shunt
The figure above show Ayrton Shunt with three resistors (can be more or less), for
the range calculation we analyze case by case.
Close Sw-1
𝑅𝑠ℎ= 𝑅𝑎+ 𝑅𝑏+ 𝑅𝑐=    𝑅𝑚𝑛−1
⁄
𝑛= 𝐼1 𝐼𝑚
⁄
Close Sw-2
𝑅𝑠ℎ= 𝑅𝑏+ 𝑅𝑐= 𝑅𝑚2 𝑛−1
⁄
𝑅𝑚2 = 𝑅𝑚+ 𝑅𝑎
𝑉𝑏𝑐= 𝑉𝑎𝑚
(𝑅𝑏+ 𝑅𝑐)(𝐼2 −𝐼𝑚) = 𝐼𝑚 (𝑅𝑎+ 𝑅𝑚)
𝐼2 (𝑅𝑏+ 𝑅𝑐) = 𝐼𝑚 (𝑅𝑎+ 𝑅𝑏+ 𝑅𝑐+ 𝑅𝑚) = 𝐼𝑚 (𝑅𝑠ℎ+ 𝑅𝑚)
𝑅𝑏+ 𝑅𝑐= 𝐼𝑚𝐼2
⁄
(𝑅𝑠ℎ+ 𝑅𝑚)


## Page 14


14
Measurements and Instrumentation
Close Sw-3
𝑹𝒄 ( 𝑰𝟑−𝑰𝒎) = 𝑰𝒎 (𝑹𝒂+ 𝑹𝒃+ 𝑹𝒎)
𝑰𝟑 . 𝑹𝒄= 𝑰𝒎 ( 𝑹𝒂+ 𝑹𝒃+ 𝑹𝒄+ 𝑹𝒎) =  𝑰𝒎 (𝑹𝒔𝒉+ 𝑹𝒎)
𝑹𝒄= 𝑰𝒎𝑰𝟑
⁄
(𝑹𝒔𝒉+ 𝑹𝒎)
The main disadvantage of the Universal shunt concerns the shunt resistors.  What
happens if R1, R2 or R3 changes value or fails?  The overall accuracy of this type of
arrangement is entirely dependent on all of the shunt resistors.
Example:
For the Ayrton Circuit above, find Unknown resistance?
Then calculate Rb + Rc as sollows ;


## Page 15


15
Measurements and Instrumentation
Thus :
Then :
And finally Rb could be calculated :
Loading Effects in D’Arsonval for DC Current meter
Figure 8. Loading Effect in D’Arsonval for DC Current
Applying Ohm’s law
𝐼𝑚=  𝐸(𝑅1 + 𝑅2)
⁄
For Idle case (Rm= Zero)


## Page 16


16
Measurements and Instrumentation
𝐼𝑒= 𝐸𝑅1
⁄
=    10𝑣1𝑘Ω
⁄
=   10𝑚𝐴
For non-Idle (Let Rm = 2kΩ)
𝐼𝑚= 𝐸(𝑅1 + 𝑅𝑚)
⁄
=    10𝑣3𝑘Ω
⁄
=   3.33 𝑚𝐴
It’s obvious in this case the loading effect reduce the value by 67%


## Page 17


17
Measurements and Instrumentation
Lecture Four
1.4 Multi-Range Voltammeter
Part-1: Basic Concepts
D’Arsonval in voltage measures
As we see before the basic device just senses the current, so any other quantities must
converted to its equivalent value in current. In voltmeters, a well known resistance is
applied then the current flow must be propositional to the voltage deference. The
device should be recalibrated with the new scale and the readings can be taken directly.
For the small voltage (10mV) the internal resistance (Rm) may be adequate. However,
when higher voltages applied, an external series resistance should use (Rs) to work as
voltage divider.
Figure 9. Voltage Measurement
𝑰𝒎= 𝑽(𝑹𝒎+ 𝑹𝒔)
⁄
𝑹𝒔= (𝑽𝑰𝒎
⁄
) − 𝑹𝒎
Device Sensitivity (S) can be defined as:
𝑺= 𝟏𝑰𝑭𝒔
⁄
IFS : maximum current or maximum Deviation


## Page 18


18
Measurements and Instrumentation
𝑆=
1
𝐴𝑚𝑝𝑒𝑟𝑒  =
1
𝑉𝑜𝑙𝑡𝑂ℎ𝑚𝑠
⁄
=  𝑂ℎ𝑚𝑉𝑜𝑙𝑡
⁄
=   Ω𝑉
⁄
Then Impedance (Rs) calculates as:
𝑹𝒔 =   𝑺. 𝑽 −  𝑹𝒎
Exercise:
Calculate the needed impedance Rs to facilitate d’Arsonval with Rm=1kΩ  to measure DC
voltage less than 150v if the maximum deviation current is 200µA?
Multi-Range Voltammeter
A series of connected or disconnected resistance can be used to expand the device
range as follow:
Figure 10. Multi-Range Voltammeter
Find unknown resistance (Rs1, Rs2, and Rs3)


## Page 19


19
Measurements and Instrumentation
Solution
Firstly ,calculate the sensitivity (S),where :
𝑺= 𝟏𝑰𝑭𝒔
⁄
= 1/50x10-6  = 20kΩ/v
𝑅𝑠1 =  𝑆. 𝑉1 −𝑅𝑚  = 20kΩ/v  X 3v - 1kΩ = 59 kΩ
𝑅𝑠2 =  𝑆. 𝑉2 −𝑅𝑚  = 20kΩ/v  X 10v - 1kΩ = 199 kΩ
𝑅𝑠3 =  𝑆. 𝑉3 −𝑅𝑚  = 20kΩ/v  X 30v - 1kΩ = 5999 kΩ
Exercise:
Find unknown resistance (Ra, Rb, and Rc)?
Solution
Firstly ,calculate the sensitivity (S),where :
𝑺= 𝟏𝑰𝑭𝒔
⁄
= 1/50x10-6  = 20kΩ/v
To calculate Ra consider the first range V1 = 30 v,thus :
𝑅𝑎=  𝑆. 𝑉1 −𝑅𝑚  = 20kΩ/v  X 3v - 1kΩ = 59 kΩ
𝑅𝑎+ 𝑅𝑏=  𝑆. 𝑉2 −𝑅𝑚  = 20kΩ/v  X 10v - 1kΩ = 199 kΩ
Thus :  𝑅𝑏=  199 kΩ - Ra = 199 kΩ - 59 kΩ= 140𝐤Ω


## Page 20


20
Measurements and Instrumentation
𝑅𝑎+ 𝑅𝑏+ 𝑅𝑐=  𝑆. 𝑉3 −𝑅𝑚  = 20kΩ/v  X 30v - 1kΩ = 599 kΩ
𝑅𝑐= 599 −(𝑅𝑎+ 𝑅𝑏 )  = 599 kΩ - 199 kΩ = 400 kΩ
Loading Effects in D’Arsonval for DC Voltage meter
The resistance of the voltage meter must be very high (theoretically ∞) in compare with
the load to be measured to avoid current flow in the device except the value needed to
affect the pointer.
Exercise:
Find the error in measurement if the internal resistance of the voltammeter is 10kΩ?


## Page 21


21
Measurements and Instrumentation


## Page 22


22
Measurements and Instrumentation
Lecture Five
1.5 Ohmmeter
Part-1: Basic Concepts
Impedance measuring using an ammeter and voltmeter
Figure 11. Ohmmeter by using Ammeter and Voltammeter
Using the configuration as shown, and by applying Ohms Law,
𝑅𝑥 = 𝑉𝐼
⁄
Figure 11 setup is not accurate because of using two meters which gives two
accumulative error sources. Also in figure 11(a) setup, the internal parallel impedance of
the voltammeter (Rv) must be very high (theoretically ∞) but in real world it have a
finite value that affect the total value of the impedance measured, thus the current will
not be accurate.
This error in current can be avoided by inverse the layout as in the next figure 11(b).
Here also the voltage is not accurate because of the effect of the internal series
impedance of the ammeter (Ra) and it’s not Zero as it should be theoretically.
Which of the above setup is better?
The relative error equation is:
𝑑𝑅
𝑅 =
𝑑𝑉
𝑉 +
𝑑𝐼
𝐼…………………………………… (4.1)


## Page 23


23
Measurements and Instrumentation
1st Method:
Error in voltammeter reading = Zero
𝑑𝑉
𝑉 = 𝑍𝑒𝑟𝑜
𝑑𝐼 =
𝑉
𝑅𝑣
𝑑𝑅
𝑅 =
𝑉
𝑅𝑣𝐼
⁄   = 𝑉𝑅𝑣
⁄
…………………………………… (4.2)
2nd Method:
Error in Ammeter reading = Zero
𝑑𝐼
𝐼 = 𝑍𝑒𝑟𝑜 dv  = I  .RI
𝑑𝑅
𝑅 =
𝐼  .  𝑅𝑖
𝑉
=  𝑅𝑖𝑅
⁄
…………………………………… (4.3)
By using Graphs:
Figure 12. Optimal resistance measurement setup
1) At point “ a ” no deferent        𝑎 =  √𝑅𝑣 .  𝑅𝑖
2) At  “ R > a ” second method better.
3) At  “ R < a ” First method better.


## Page 24


24
Measurements and Instrumentation
D’Arsonval as Ohmmeter
The basic device used with a battery and a known impedance to form an Ohmmeter,
what is called parallel Ohmmeter.
Figure 13. Parallel Ohmmeter
The circuit closed by connecting the unknown impedance (RX) between x and y, So.
𝐼=
𝐸
𝑅𝑧+𝑅𝑚+𝑅𝑥
…………………………………… (4.3)
When (Rx = ∞)
Iopen = Zero
When (Rx= zero) :
Ishort  =
𝐸
𝑅𝑥+𝑅𝑚  = IFS
maximum deviation current
At (Rx = Rz+Rm) :
I =
𝐸
2(𝑅𝑧+𝑅𝑚 )  =
1
2  IFS
At (Rx = 2 ( Rz + Rm ) ) : I =
𝐸
3(𝑅𝑧+𝑅𝑚 )  =
1
3  IFS
At (Rx = 3 ( Rz + Rm ) ) : I =
𝐸
4(𝑅𝑧+𝑅𝑚 )  =
1
4  IFS


## Page 25


25
Measurements and Instrumentation
Thus the pointer deviation proportional with the current flow that proportional with the
impedance, then the device must recalibrated to give the value of the unknown
impedance directly. Obviously that the new scale is reversed (from ∞ to zero) and it’s
nonlinear.
Exercise:
Find Rx if the pointer is in the middle of the scale?


## Page 26


26
Measurements and Instrumentation
Lecture Six
2.1 Measurement Bridges
Part-2: Classic Measurements
Measurement Bridges
Measurement Bridges regard as the most accurate measurement technologies. Its
depend on comparing the measurement unknown electric and electronics element with
a group of known elements in the bridge circuit. So it's not affected by the accuracy of a
single meter however a statistically error reduction is performed.
Direct Current Bridges
i.
Wheatstone Bridge
Wheatstone Bridge consists of two parallel branches, each of them contains two series
impedances, feeding from a DC source (E) which causes the current flow. A voltage
meter connected between the parallel branches to adjust the bridge balance.
To determine it’s value, the unknown resistance connected to one of the bridge arms
(R4). Then, by adjusting the value of other arm(s) until reaching the equilibrium. That’s
mean there is no voltage difference between Galvanometer ends and no current flow
between point A and B.


## Page 27


27
Measurements and Instrumentation
Equilibrium condition of Wheatstone Bridge
The voltage between A and B equal to zero, so the voltage difference in R1 and R2 is
equal;
I1 . R1.  =  I2 . R2
……………………………………….. (1)
Likewise
I3 . R3.  =  I4 . R4
……………………………………….. (2)
Since the Galvanometer current equal to zero, So
I1   =  I3
and
I2 =  I4          …………………….. (3)
By dividing (1) ÷ (2)
I1 .  R1
I3 .  R3  =  I2 .  R2
I4 .  R4
R1
R3  =  R2
R4
So, the Equilibrium condition of Wheatstone Bridge
R1 . R4.  =  R2 . R3
Example:
Find Rx suppose that the bridge is balanced?


## Page 28


28
Measurements and Instrumentation
ii.
Kelvin Bridge
Its modifies version of the Wheatstone bridge for the purpose of decreasing the effects
of connecting resistance between the device ends, that lead to errors in measurements
especially in small values. Here they use additional equilibrium arms (Ra, Rb) and RLC
regard as connecting resistance between the device ends.
Using Kelvin Bridge it’s possible to measure impedances in the range between 1MΩ - 1
Ω with fine accuracy.
Equilibristic of Kelvin Bridge
It’s easy to prove that:
𝑅1
𝑅2  =  𝑅2
𝑅4  =   𝑅𝑎
𝑅𝑏
When solve to find R4
𝑅𝑥= 𝑅4 =  𝑅2 . 𝑅3
𝑅1
=  𝑅2 . 𝑅𝑏
𝑅𝑎
Example:
Find Rx for Kelvin Bridge if the ratio between Ra, Rb equal 1000 and R1= 5KΩ = 0.5R2.


## Page 29


29
Measurements and Instrumentation
Lecture Seven
2.2 Using D’Arsonval in AC Circuits
Part-2: Classic Measurements
The dynamic motion  the basic measurement device is affected by the direction of the
current flow in its coil. So when the device is used to measure alternating currents the
pointer will expose to torque due to positive half-wave, and expose to reverse torque
due to the negative half-wave, then the net force equal to zero (average value of the
sine wave). So the alternating current must be rectified before applying it to the
D’Arsonval.
Alternating Signal Coefficients
Average value (av)
It’s the average of the instantaneous values for one cycle, equal to the summation of
infinite value and takes the average as;
Ya.v.   =
1
𝑇  ∫  𝑦(𝑡)  . 𝑑𝑡
𝑇
0
Effective Value (r.m.s, root mean square)
The value of the alternating wave that give the exact effects on an impedance as
applying direct wave;
Yr.m.s   =   [
1
𝑇   ∫𝑦2
𝑇
0
(𝑡) . 𝑑𝑡]
1 2
⁄
Form Factor (F.F.)
It’s the ratio of the Effective Value to the Average value, and depend only on the
wave form;
F.F.  =
𝑟.𝑚.𝑠.
𝑎.𝑣.


## Page 30


30
Measurements and Instrumentation
Example:
Fine the coefficient of the illustrated sinusoidal signal?
Wave Rectification
A rectifier is an electrical device that converts alternating current (AC) to direct current
(DC), a process known as rectification.
Half-wave Rectifier
Instantaneous deviation momentum varies from zero to the maximum value for time
period equivalent to the half-wave, so the deviation momentum for the full-wave equal
to its average value, and the device recalibrate to read the effective value as follows;
𝐸𝑎𝑣 =   𝐸𝑚𝑎𝑥
𝜋
=   0.318  𝐸𝑚𝑎𝑥
𝐸𝑟. 𝑚. 𝑠=  𝐸𝑚𝑎𝑥
√2
≫  𝐸𝑚𝑎𝑥= 1.414 𝐸𝑟. 𝑚. 𝑠
𝐸𝑟. 𝑚. 𝑠 = 2.22 𝐸𝑎𝑣


## Page 31


31
Measurements and Instrumentation
Where 2.22 represent Figure Factor for the half-wave rectifier.
The series resistance can be measured as;
𝑅𝑡= 𝑅𝑠+ 𝑅𝑚 =
𝐸𝑑.𝑐
𝐼𝑑.𝑐 =
0.45 𝐸𝑒.𝑚.𝑠
𝐼𝑑.𝑐
=
𝐸𝑎.𝑣
𝐼𝑑.𝑐
𝑅𝑠=  0.45 𝐸𝑟. 𝑚. 𝑠
𝐼𝑑. 𝑐
−𝑅𝑚
Thus, comparing with the sensitivity equation;
Rs = S.V – Rm
It’s obvious that the sensitivity relation between AC and DC devices are related by the
equation;
Sa.c  =  0.45 Sd.c
We can observe that the main drawbacks on the half-wave rectifier, its low sensitivity
for alternating currents.
Example:
Find the series resistance for D’ Arsonval modified to measure alternating voltages using
half-wave rectifier for the scale of 10 Vr.m.s ?


## Page 32


32
Measurements and Instrumentation
Full-wave Rectifier
This case the device exposed to deviation equally momentum on each half-wave
(positive or negative), while the device measure the average value;
𝐸𝑎. 𝑣= 2
𝜋  𝐸𝑚𝑎𝑥
𝐸𝑚𝑎𝑥 = 1.414  𝐸𝑟. 𝑚. 𝑠
𝐸 𝑟. 𝑚. 𝑠= 1.11 𝐸𝑎. 𝑣
Where 1.11 represent Figure Factor for the full-wave rectifier.
And because the scale modified by multiplying the figure factor for the sinusoidal wave,
it will not be appropriate for other wave forms (Squire, sawtooth, … etc.)
Example:
For the above full-wave rectifier modified D’ Arsonval, find Rs?


## Page 33


33
Measurements and Instrumentation
Lecture Eight
2.3 Analysis of AC Bridges
Part-2: Classic Measurements
Alternating Current Bridges
It used to measure capacitance, Inductors, or the impedance from different
components.
All of the alternating bridges depend on Wheatstone bridge, where the four resistances
arms replace with four impedances, the DC source with AC one, and the Galvanometer
with AC detector.
Mathematical analysis must take as complex or victor analysis.


## Page 34


34
Measurements and Instrumentation
Equilibrium of Wheatstone Bridge for AC
On the equilibrium, no current will flow between b and c. hence from the voltage
equality between a-b and a-c then
I1 . Z1 = I2 . Z2
Likewise
I3 . Z3 = I4 . Z4
So,    Z1 . Z4 = Z2 . Z3
Rewrite the equation in Complex format
(Z1 <θ1) (Z4 <θ4)  = (Z2 <θ2) ( Z3 < θ3)
From the complex representation theory;
Amplitude equilibrium condition:  Z1 . Z4 = Z2 . Z3
Angle equilibrium condition:
< 𝜃1+ < 𝜃4 = < 𝜃2+ < 𝜃3


## Page 35


35
Measurements and Instrumentation
Example:
Find Zx if the value of the other impedance in Wheatstone Bridge are;
𝑍1 = 300Ω< 30°
𝑍2 = 150Ω< 0°
𝑍3 = 250Ω< −40°
Example:
If the Wheatstone Bridge is equilibrium, find Zx?


## Page 36


36
Measurements and Instrumentation
iii.
Maxwell Bridge
It’s used to find the unknown capacitance.
Example:
If a Maxell bridge component has the following values;
R1=470kΩ, R2=5.1KΩ, R3=100kΩ, C1=0.01µF, find the equilibrium RL arm?


## Page 37


37
Measurements and Instrumentation
iv.
Schering Bridge
Find R1, C1 ?


## Page 38


38
Measurements and Instrumentation
Lecture Nine
3.1  ADC and DAC
Part-3: Digital Measurements Devices
Data Handling Systems
Data interact with the physical world is typically “Analog" or continuously varying
quantities. In order to use the power of digital electronics, one must convert from
analog to digital form on the experimental measurement end and convert from digital
to analog form on the control or output end of a laboratory system.
Data Collection and Control


## Page 39


39
Measurements and Instrumentation
Digital-to-Analog Conversion
When data is in binary form, the 0's and 1's may be of several forms such as the TTL
form where the logic zero may be a value up to 0.8 volts and the 1 may be a voltage
from 2 to 5 volts.
The data can be converted to clean digital form using gates which are designed to be on
or off depending on the value of the incoming signal. Data in clean binary digital form
can be converted to an analog form by using a summing amplifier. For example, a simple
4-bit D/A converter can be made with a four-input summing amplifier. Two Basic
Approaches are used; Weighted Summing Amplifier and R-2R Network Approach.
i. Weighted Sum DAC
One way to achieve D/A conversion is to use a summing amplifier.
This approach is not satisfactory for a large number of bits because it requires too much
precision in the summing resistors. This problem is overcome in the R-2R network DAC.











R
B
R
B
R
B
R
B
V
I
REF
8
4
2
0
1
2
3












8
4
2
0
1
2
3
B
B
B
B
V
R
I
V
REF
f
OUT
Resolution
Value
Digital
2
1







REF
i
n
i
REF
OUT
V
B
V
V


## Page 40


40
Measurements and Instrumentation
ii. R-2R Ladder DAC
The summing amplifier with the R-2R ladder of resistances shown produces the output
where the D's take the value 0 or 1. The digital inputs could be TTL voltages which close
the switches on a logical 1 and leave it grounded for a logical 0. This is illustrated for 4
bits, but can be extended to any number with just the resistance values R and 2R.
Analog to Digital Conversion [ADC]
The basic principle of operation is to use the comparator principle to determine
whether or not to turn on a particular bit of the binary number output. It is typical for an
ADC to use a digital-to-analog converter (DAC) to determine one of the inputs to the
comparator. We will discus tow basic types; Flash ADC and Successive Approximation.
i.
Flash ADC
Also called the parallel A/D converter, this circuit is the simplest to understand. It is
formed of a series of comparators, each one comparing the input signal to a unique




1
2
i
n
i
REF
OUT
B
V
V



i
n
i
REF
B
R
V
I
2
3


## Page 41


41
Measurements and Instrumentation
reference voltage. The comparator outputs connect to the inputs of a priority encoder
circuit, which then produces a binary output. The following illustration shows a 3-bit
flash ADC circuit:
Vref is a stable reference voltage provided by a precision voltage regulator as part of the
converter circuit, not shown in the schematic. As the analog input voltage exceeds the
reference voltage at each comparator, the comparator outputs will sequentially saturate to
a high state. The priority encoder generates a binary number based on the highest-order
active input, ignoring all other active inputs.
Not only is the flash converter the simplest in terms of operational theory, but it is the
most efficient of the ADC technologies in terms of speed, being limited only in
comparator and gate propagation delays. Unfortunately, it is the most component-
intensive for any given number of output bits. This three-bit flash ADC requires eight
comparators. A four-bit version would require 16 comparators. With each additional
output bit, the number of required comparators doubles. Considering that eight bits is
generally considered the minimum necessary for any practical ADC (256 comparators
needed!), the flash methodology quickly shows its weakness.
An additional advantage of the flash converter, often overlooked, is the ability for it to produce a
non-linear output. With equal-value resistors in the reference voltage divider network, each
successive binary count represents the same amount of analog signal increase, providing a
proportional response. For special applications, however, the resistor values in the divider
network may be made non-equal. This gives the ADC a custom, nonlinear response to the analog
input signal. No other ADC design is able to grant this signal-conditioning behavior with just a
few component value changes.


## Page 42


42
Measurements and Instrumentation
ii. Successive Approximation ADC
The successive approximation ADC is much faster than the digital ramp ADC because it
uses digital logic to converge on the value closest to the input voltage. A comparator and
a DAC are used in the process.
One method of addressing the digital ramp ADC's shortcomings is the so-called
successive-approximation ADC. The only change in this design is a very special counter
circuit known as a successive-approximation register. Instead of counting up in binary
sequence, this register counts by trying all values of bits starting with the most-significant
bit and finishing at the least-significant bit.Throughout the count process, the register
monitors the comparator's output to see if the binary count is less than or greater than the
analog signal input, adjusting the bit values accordingly. The way the register counts is
identical to the "trial-and-fit" method of decimal-to-binary conversion, whereby different
values of bits are tried from MSB to LSB to get a binary number that equals the original
decimal number.


## Page 43


43
Measurements and Instrumentation
The advantage to this counting strategy is much faster results: the DAC output converges
on the analog signal input in much larger steps than with the 0-to-full count sequence of a
regular counter.
It should be noted that the SAR is generally capable of outputting the binary number in
serial (one bit at a time) format, thus eliminating the need for a shift register. Plotted over
time, the operation of a successive-approximation ADC looks like this: