# Online for 2.4: programming languages and language translators

*Chapter 2 · section 2.4. The book explains machine, assembly and high-level languages, and the assembler, compiler and interpreter. This page links the step-by-step compiler and interpreter, how Python runs a file, the linker and loader, libraries and the robot challenge, and shows the language staircase in colour.*

| Online page | What you will find |
|---|---|
| [Compiler vs interpreter, step by step](see-it-compiler-interpreter.md) | A compiler and an interpreter working through the same program, step by step |
| [How Python really runs](beyond-how-python-runs.md) | How Python itself runs a file: bytecode, then the virtual machine |
| [From source code to a running program](sometimes-asked-source-to-running-program.md) | How a compiled program is joined to ready-made code before it runs: the linker and the loader |
| [Software libraries](sometimes-asked-software-libraries.md) | What a software library is |
| [The robot that knows six commands](challenge-robot-six-commands.md) | Give orders to a robot that knows only six commands |

## The language staircase

![The language staircase: machine, assembly and high-level language; the assembler, the interpreter and the compiler](../../assets/images/ch02/c02-col-m4-language-staircase.png){ width="1000" }

*Figure 2.2 of the book in colour.* **Remember it: three steps from the CPU up to you.** On the lowest step, beside the CPU, **machine** language, the 0s and 1s the CPU runs. One step up, **assembly** language: one code word for each machine instruction. On the top step, **high-level** language: `total = a + b`. The ladder is the **assembler** (one for one). From the top there are two ways down: the **interpreter** takes the tiny steps, one statement at a time; the **compiler** takes the slide, the whole program at once.

**Compiler vs interpreter:** **C**ompiler = **C**omplete first (the whole program, all the errors, one object-code file); **I**nterpreter = **I**nstantly, one statement at a time (it stops at the first error, and no file is made).
