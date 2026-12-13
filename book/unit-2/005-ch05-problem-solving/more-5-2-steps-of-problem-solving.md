# Online for 5.2: the steps of problem solving

*Chapter 5 · section 5.2. The book explains the steps analyse, algorithm, code, test and debug, the four kinds of testing, and testing against debugging with the report-card program. This page links the report-card program tested and debugged step by step, and holds, beyond the syllabus, Pólya's four steps, the moth of 1947 and, from the NCERT textbook, choosing a programming language.*

| Online page | What you will find |
|---|---|
| [Testing and debugging the report-card program](explained-testing-and-debugging.md) | *Explained:* the report-card program tested with marks whose answers are known (0, 33, 100, 67 …), three bugs found by testing and removed by debugging, and the four kinds of testing (unit, integration, system, acceptance) in the same program |

**Testing or debugging?** Testing **shows** that something is wrong: the program gives a wrong answer for a chosen input. Debugging **finds the cause and removes it**. A program is tested again after every correction, so the two take turns until every test passes.

## Pólya's four steps (beyond the syllabus)

*Beyond the syllabus.* In 1945 the mathematician George Pólya wrote *How to Solve It* with four steps for solving any problem, long before computers were common. The steps of problem solving in the book are the same four, made for computers:

| Pólya (1945) | The steps of problem solving |
|---|---|
| Understand the problem | Analyse: what is given, what is asked |
| Make a plan | Develop an algorithm |
| Carry out the plan | Code |
| Look back: check the answer | Test and debug |

*Reading the table:* "look back" is Pólya's name for checking the answer, which a programmer does by testing, and by debugging when a test fails.

## Why a fault is called a bug (beyond the syllabus)

*Beyond the syllabus.* In 1947 the team of the Harvard Mark II computer found a **moth** stuck in one of its switches. They taped it into their logbook with the note "first actual case of bug being found". Engineers already called faults "bugs"; the moth made the word famous, and removing faults became **debugging**. The logbook page is in the Smithsonian museum in the USA.

## Choosing a programming language (in the NCERT textbook)

*Beyond the syllabus (in NCERT).* No recent paper has asked it. The algorithm is written once; the language is chosen for where the program will run.

| Where the program runs | Example | What it means for the language |
|---|---|---|
| A desktop application | A program installed on a computer, such as a word processor | Written for one operating system (and its hardware); it must be changed to run on another |
| A mobile application | An app installed on a phone | Written for the phone's operating system; an app for one kind of phone is rebuilt for another |
| A web application | Opened in a browser, such as online shopping or a school's result site | Runs on any device that has a browser; it may use computers and storage on the cloud |
| An embedded system | The program inside a digital watch, a music player, a traffic signal, a car, medical equipment or a washing machine | Needs special programming tools; sometimes it is written in assembly language, so that it fits a small chip and runs fast |

*Reading the table:* desktop and mobile programs are built for one operating system and its hardware; a web program reaches every device through a browser; an embedded program lives on one small chip.

**Why not write everything in machine language?** Machine language (only 0s and 1s) is understood directly by the hardware but is very hard for people to read and change, and it runs on only one kind of computer. High-level languages such as Python, C, C++ and Java are close to English, easier to read, write and maintain, and **portable**: the same program runs on different computers with little or no change. Their **source code** is translated by a compiler or an interpreter (Chapter 2).

## The picture of section 5.2 in full colour

![The class teacher checks the report-card program against a printed report card](../../assets/images/ch05/colour-reportcard.jpg){ width="560" }

*The class teacher checks the report-card program against a printed report card.*

**In one line:** analyse → algorithm → code → **test** (shows a fault) → **debug** (removes it) → test again; then the program is maintained.
