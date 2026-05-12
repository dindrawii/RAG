# 01-Digital Concepts_pdf slides



## Page 1


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Digital
Fundamentals
Ninth Edition
Floyd
© 2008 Pearson Education
Chapter 1


## Page 2


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Digital Concepts
Lesson 1:


## Page 3


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Outline
•
1-1 Analog vs. Digital Quantities
•
1-2 Analog and Digital Systems
•
1-3 Binary Digits and Logic Levels
•
1-4 Digital Waveforms
•
1-5 Periodic Pulse Waveforms
•
1-6 Pulse Definitions
•
1-7 Non Ideal (Actual) Pulse Characteristics
•
1-8 Timing Diagrams
•
1-9 Serial and Parallel Data
•
1-10 Basic Logic Functions
•
1-11 Basic System Functions
•
1-12 Integrated Circuits
•
1-13 Programmable Logic


## Page 4


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Most natural quantities that we see are analog and vary
continuously. Analog systems can generally handle higher
power than digital systems. SummarySummary
Summary
Digital systems can process, store, and transmit data more
efficiently but can only assign discrete values to each point.
Analog vs. Digital Quantities
1
100
A .M.
95
90
85
80
75
2
3
4
5
6
7
8
9 10 11 12 1
2
3
4
5
6
7
8
9 10 11 12
P.M.
Temperature
(°F)
70
Time of day


## Page 5


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Many systems use a mix of analog and digital electronics to
take advantage of each technology. A typical CD player
accepts digital data from the CD drive and converts it to an
analog signal for amplification.
Analog and Digital Systems
Digital data
CD drive
10110011101
Analog
reproduction
of music audio
signal
Speaker
Sound
waves
Digital-to-analog
converter
Linear amplifier


## Page 6


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Digital electronics uses circuits that have two states, which
are represented by two different voltage levels called HIGH
and LOW.  The voltages represent numbers in the binary
system.
Binary Digits and Logic Levels
In binary, a single number is
called a bit (for binary digit). A
bit can have the value of either
a 0 or a 1, depending on if the
voltage is HIGH or LOW.
HIGH
LOW
VH(max)
VH(min)
VL(max)
VL(min)
Invalid


## Page 7


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Digital waveforms change between the LOW and HIGH
levels. A positive going pulse is one that goes from a
normally LOW logic level to a HIGH level and then back
again. Digital waveforms are made up of a series of pulses.
Digital Waveforms
Falling or
leading edge
(b) Negative–going pulse
HIGH
Rising or
trailing edge
LOW
(a) Positive–going pulse
HIGH
Rising or
leading edge
Falling or
trailing edge
LOW
t0
t1
t0
t1


## Page 8


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Periodic pulse waveforms are composed of pulses that repeats
in a fixed interval called the period. The frequency is the rate
it repeats and is measured in hertz.
Periodic Pulse Waveforms
T
f
1

f
T
1

The clock is a basic timing signal that is an example of a
periodic wave.
What is the period of a repetitive wave if f = 3.2 GHz?



GHz
2.3
1
1
f
T
313 psExampleSolution


## Page 9


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
In addition to frequency and period, repetitive pulse waveforms
are described by the amplitude (A), pulse width (tW) and duty
cycle. Duty cycle is the ratio of tW to T.
Volts
Time
Amplitude (A)
Pulse
width
(tW)
Period, T
Pulse Definitions


## Page 10


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Actual pulses are not ideal but are described by the rise time,
fall time, amplitude, and other characteristics.
Non Ideal (Actual) Pulse Characteristics
90%
50%
10%
Base line
Pulse width
Rise time
Fall time
Amplitude
tW
tr
tf
Undershoot
Ringing
Overshoot
Ringing
Droop


## Page 11


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
A timing diagram is used to show the relationship between
two or more digital waveforms,
Timing Diagrams
Clock
A
B
C
A diagram like this can be observed
directly on a logic analyzer.


## Page 12


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Data can be transmitted by either serial transfer or parallel
transfer.
Serial and Parallel Data
Computer
Modem
1
0
1
1
0
0
1
0
t0
t1
t2
t3
t4
t5
t6
t7
Computer
Printer
0
t0
t1
1
0
0
1
1
0
1


## Page 13


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Basic Logic Functions
True only if all input conditions
are true.
True only if one or more input
conditions are true.
Indicates the opposite condition.


## Page 14


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Basic System Functions
And, or, and not elements can be combined to form
various logic functions. A few examples are:
The comparison function
Basic arithmetic functions
Adder
Two
binary
numbers
Carry out
A
B
Cout
Cin
Carry in
Sum
Σ
Two
binary
numbers
Outputs
A
B
A < B
A = B
A > B
Comparator


## Page 15


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
The encoding function
The decoding function
Decoder
Binary input
7-segment display
Encoder
9
8
9
4
5
6
1
2
3
0
.
+/–
7
Calculator keypad
8
7
6
5
4
3
2
1
0
HIGH
Binary code
for 9 used for
storage and/or
computation
Basic System Functions


## Page 16


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
The data selection function
Multiplexer
A
Switching
sequence
control input
B
C
∆t2
∆t3
∆t1
∆t2
∆t3
∆t1
Demultiplexer
D
E
F
Data from
A to D
Data from
B to E
Data from
C to F
Data from
A to D
∆t1
∆t2
∆t3
∆t1
Switching
sequence
control input
Basic System Functions


## Page 17


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
The counting function
…and other functions such as code conversion
and storage.
Input pulses
1
Counter
Parallel
output lines
Binary
code
for 1
Binary
code
for 2
Binary
code
for 3
Binary
code
for 4
Binary
code
for 5
Sequence of binary codes that represent
the number of input pulses counted.
2
3
4
5
Basic System Functions


## Page 18


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
One type of storage function is the shift register,
that moves and stores data each time it is clocked.
0
0
0
0
0101
Initially, the register contains only invalid
data or all zeros as shown here.
1
0
0
0
010
First bit (1) is shifted serially into the
register.
0
1
0
0
01
Second bit (0) is shifted serially into
register and first bit is shifted right.
1
0
1
0
0
Third bit (1) is shifted into register and
the first and second bits are shifted right.
0
1
0
1
Fourth bit (0) is shifted into register and
the first, second, and third bits are shifted
right. The register now stores all four bits
and is full.
Serial bits
on input line
Basic System Functions


## Page 19


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Integrated Circuits
Plastic
case
Pins
Chip
Cutaway view of DIP (Dual-In-line Pins) chip:
The TTL series, available as DIPs are popular
for laboratory experiments with logic.


## Page 20


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
An example of laboratory prototyping is shown. The circuit
is wired using DIP chips and tested.
In this case, testing can
be done by a computer
connected to the system.
DIP chips
Integrated Circuits


## Page 21


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
DIP chips and surface mount chips
Pin 1
Dual in-line package           Small outline IC (SOIC)
Integrated Circuits


## Page 22


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Other surface mount packages:
SOIC                     PLCC                    LCCC
End view
End view
End view
Integrated Circuits


## Page 23


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Test and Measurement Instruments
HORIZONTAL
VERTICAL
TRIGGER
5 s
5 ns
POSITION
CH 1
CH 2
EXT  TRIG
AC-DC-GND
5 V
2 mV
VOLTS/DIV
COUPLING
CH 1    CH 2    BOTH
POSITION
AC-DC-GND
5 V
2 mV
VOLTS/DIV
COUPLING
SEC/DIV
POSITION
SLOPE
Ð
+
LEVEL
SOURCE
CH 1
CH 2
EXT
LINE
TRIG COUP
DC
AC
DISPLAY
INTENSITY
PROBE COMP
5 V
The front panel controls for a general-purpose oscilloscope
can be divided into four major groups.


## Page 24


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Test and Measurement Instruments
Ch 1
External
trigger
Conversion/storage
(Digital scopes only)
Signal coupling
AC
DC
GND
Amp
Ch 2
Conversion/storage
(Digital scopes only)
AC
DC
GND
Amp
Volts/Div
Vertical
position
AC
DC
Ext
Trigger
source
External trigger
coupling
Ch 1
Ch 2
Line
Trigger
circuits
Trigger
level and
slope
Time base
Sec/Div
Horizontal
position
Control and process
(Digital scopes only)
Intensity
AC
DC to all sections
Power supply
Vertical section
Display section
Horizontal
section
Trigger section
Digital
only
Analog
only
For measuring digital
signals, use DC coupling
Normally, trigger on the slower of two
waveforms when comparing signals.


## Page 25


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Test and Measurement Instruments
The logic analyzer can display multiple channels of digital
information or show data in tabular form.


## Page 26


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSummarySummary
Summary
Test and Measurement Instruments
V
1 s
1 s
40 mA
10 A
COM
Range
Autorange
Touch/Hold
Fused
OFF
V
V
Hz
mV
A
0.01 V
The DMM can make three basic
electrical measurements.
Voltage
Resistance
Current
In digital work, DMMs are useful for checking power
supply voltages, verifying resistors, testing continuity,
and occasionally making other measurements.


## Page 27


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Programmable Logic
Programmable logic devices (PLDs) are an alternative to
fixed function devices. The logic can be programmed for a
specific purpose.  In general, they cost less and use less
board space that fixed function devices.
Fixed OR
array and
output logic
Programmable
AND array
A PAL device is a form of PLD that uses a
combination of a programmable AND array and a
fixed OR array:


## Page 28


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSelected Key TermsSelected K
Selected Key Terms
Analog
Digital
Binary
Bit
Pulse
Being continuous or having continuous values.
Related to digits or discrete quantities; having a set
of discrete values.
Having two values or states; describes a number
system that has a base of two and utilizes 1 and 0
as its digits.
A binary digit, which can be a 1 or a 0.
A sudden change from one level to another,
followed after a time, called the pulse width, by a
sudden change back to the original level.


## Page 29


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSelected Key TermsSelected K
Selected Key Terms
Clock
Gate
NOT
AND
OR
A basic timing signal in a digital system; a periodic
waveform used to synchronize actions.
A logic circuit that performs a basic logic
operations such as AND or OR.
A basic logic function that performs inversion.
A basic logic operation in which a true (HIGH)
output occurs only when all input conditions are
true (HIGH).
A basic logic operation in which a true (HIGH)
output occurs when when one or more of the input
conditions are true (HIGH).


## Page 30


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th edSelected Key TermsSelected K
Selected Key Terms
Fixed-function
logic
Programmable
logic
A category of digital integrated circuits having
functions that cannot be altered.
A category of digital integrated circuits capable of
being programmed to perform specified functions.


## Page 31


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
1.  Compared to analog systems, digital systems
a. are less prone to noise
b. can represent an infinite number of values
c. can handle much higher power
d. all of the aboveQuiz


## Page 32


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
2.  The number of values that can be assigned to a bit are
a. one
b. two
c. three
d. tenQuiz


## Page 33


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
3.  The time measurement between the 50% point on the
leading edge of a pulse to the 50% point on the trailing edge
of the pulse is called the
a. rise time
b. fall time
c. period
d. pulse width
© 2008 Pearson EducationQ


## Page 34


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
4.  The time measurement between the 90% point on the
trailing edge of a pulse to the 10% point on the trailing edge of
the pulse is called the
a. rise time
b. fall time
c. period
d. pulse width
© 2008 Pearson EducationQ


## Page 35


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
5.  The reciprocal of the frequency of a clock signal is the
a. rise time
b. fall time
c. period
d. pulse width
© 2008 Pearson EducationQ


## Page 36


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
6.  If the period of a clock signal is 500 ps, the frequency is
a. 20 MHz
b. 200 MHz
c. 2 GHz
d. 20 GHz
© 2008 Pearson EducationQ


## Page 37


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
7.  AND, OR, and NOT gates can be used to form
a. storage devices
b. comparators
c. data selectors
d. all of the above
© 2008 Pearson EducationQ


## Page 38


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
8.  A shift register is an example of a
a. storage device
b. comparator
c. data selector
d. counter
© 2008 Pearson EducationQ


## Page 39


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
9.  A device that is used to switch one of several input lines to
a single output line is called a
a. comparator
b. decoder
c. counter
d. multiplexer
© 2008 Pearson EducationQ


## Page 40


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
10.  For most digital work, an oscilloscope should be coupled
to the signal using
a. ac coupling
b. dc coupling
c. GND coupling
d. none of the above
© 2008 Pearson EducationQ


## Page 41


© 2009 Pearson Education, Upper Saddle River, NJ 07458. All Rights Reserved
Floyd, Digital Fundamentals, 10th ed
Answers:
1.  a
2.  b
3.  d
4.  b
5.  c
6.  c
7.  d
8.  a
9.  d
10. bQuiz