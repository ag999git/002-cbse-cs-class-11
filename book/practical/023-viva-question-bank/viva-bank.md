# The full viva bank

*Chapter 23 · 194 viva questions, by chapter, each with its model answer: the 68 of Chapter 23 (marked *in the book*, with their number there) and 126 more. The same questions are [flashcards](flashcards.md), to test yourself or a friend.*

**How to use it.** Cover the answer, say yours aloud in one or two sentences, then read the model answer. A viva answer is short: answer the question, give an example if it helps, and stop (section 23.5).

## Your practical file and the lab test (Chapter 21)

1. **Explain your program, line by line.** *(in the book: question 1)*  
   Say what each part does, not only what it is: "Line 6 visits the even locations only, because the step of `range()` is 2."
2. **What happens if the user types 0, a negative number, or a word?** *(in the book: question 2)*  
   Run it in your head before the exam. A word in `int(input())` stops the program with a `ValueError`; say so, and say how you would guard against it.
3. **Why did you use `while` here, and not `for`?** *(in the book: question 3)*  
   `for` when the number of iterations is known (a range or a sequence); `while` when the loop runs until a condition changes.
4. **Trace your program for this input.** *(in the book: question 4)*  
   Write a small trace table: one row for each iteration, one column for each name.
5. **What would you change to make it do …?** *(in the book: question 5)*  
   (for example, the smallest instead of the largest). Point to the one line that changes.
6. **What did you find hardest in your project, and how did you test it?** *(in the book: question 6)*  
   Name one real difficulty and the inputs you tried.
7. **Why does each entry of your file show more than one run?** *(in the book: question 7)*  
   One run shows that the program works for one input; a normal, a boundary and an unusual input show that it works for every kind (Chapter 21, section 21.4).
8. **How is the aim of an entry different from its steps?** *(in the book: question 8)*  
   The aim says what the program does; the steps say how, in the order the program does it.
9. **Why did you write comments? Who reads them?** *(in the book: question 9)*  
   The examiner, the teacher and you a month later: they say what each part does, and they are part of the 20% for documentation.
10. **Your output shows this line. Which input gave it?** *(in the book: question 10)*  
   Work back from the program: for the Armstrong entry, `371 is an Armstrong number` came from typing 371.
11. **How are the 30 marks of the practical exam divided?**  
   Lab test 12, report file 7, project 8 and viva 3.
12. **How is the lab-test program marked?**  
   60% for logic, 20% for documentation and 20% for code quality.
13. **How many programs must the report file have?**  
   At least 20, as the syllabus says.
14. **Why test with a boundary input?**  
   Errors often hide at the edges: 0, 1, two equal numbers, the first or the last item.

## Your project (Chapter 22)

1. **What does your project do, in one sentence?** *(in the book: question 11)*  
   For the store's counter of Chapter 22: "It keeps the store's items with their stock, makes a bill with GST, and lists the items that are running low."
2. **Which data type did you use for the main data, and why?** *(in the book: question 12)*  
   For example: a dictionary, because each item is found by its code; its values are lists, because the stock changes.
3. **Which part of the project did you write yourself?** *(in the book: question 13)*  
   Name it, and be ready to explain every line of it; in a group, also say what the others wrote.
4. **What happens in your project if the user types something unexpected?** *(in the book: question 14)*  
   Show the line that handles it, or say honestly that a word typed for a number stops it with a `ValueError`, and how you would guard against it.
5. **What would you add to your project with more time?** *(in the book: question 15)*  
   One real improvement, such as saving the bills, or checking every input.
6. **Did you use code or ideas from a book or a website?** *(in the book: question 16)*  
   Say where, as your report does: giving credit is not a weakness, and presenting it as your own is plagiarism.
7. **What does your project's test table show?**  
   For each test: the input, what was expected, and what the program really gave.
8. **Why plan the project on paper before typing?**  
   The data, the menu and the steps are clear first, so the program has fewer errors and is quicker to write.

## Chapter 1: Computer System Organisation

1. **What is the difference between hardware and software?** *(in the book: question 17)*  
   Hardware is the physical parts of a computer, which you can touch; software is the set of programs that tell the hardware what to do.
2. **Why is cache memory needed?** *(in the book: question 18)*  
   It holds the instructions and data the CPU needs most often, so the CPU waits less for the slower RAM.
3. **How is RAM different from ROM?** *(in the book: question 19)*  
   RAM is volatile (it loses its contents when the power goes) and holds the programs being run; ROM is non-volatile and holds the start-up instructions.
4. **Name the three parts of the CPU.**  
   The arithmetic logic unit (ALU), which calculates and compares; the control unit, which directs every other part; and the registers, the CPU's own small, fastest memory.
5. **How is primary memory different from secondary memory?**  
   Primary memory (RAM and ROM) is used directly by the CPU: fast and small. Secondary memory (a hard disk, an SSD, a pen drive) keeps data permanently: larger and slower.
6. **Name the units of memory from the bit to the petabyte.**  
   Bit, nibble (4 bits), byte (8 bits), then KB, MB, GB, TB and PB, each 1024 times the one before.
7. **Give two input and two output devices.**  
   Input: a keyboard, a mouse, a scanner, a microphone. Output: a monitor, a printer, a speaker.
8. **What is the memory hierarchy?**  
   Registers, cache, primary memory, secondary memory: going down, each level is larger, slower and cheaper for each byte.
9. **Is a touch screen an input or an output device?**  
   Both: it shows the output, and it takes your touch as input.

## Chapter 2: Software and Operating Systems

1. **Name three functions of an operating system.** *(in the book: question 20)*  
   It manages the processor, the memory and the files and devices, and it gives the user an interface.
2. **What is a device driver?** *(in the book: question 21)*  
   A program that lets the operating system work one particular device, such as a printer.
3. **How is a compiler different from an interpreter?** *(in the book: question 22)*  
   A compiler translates the whole program first and lists all its errors; an interpreter translates and runs one statement at a time and stops at the first error. Python uses an interpreter.
4. **What is system software? Name its kinds.**  
   Software that runs the computer itself: the operating system, utility programs and device drivers.
5. **What is application software? Give two examples.**  
   Software for a user's own task, such as a word processor, a spreadsheet, a photo editor or a web browser.
6. **What is a utility program? Give an example.**  
   A program that looks after the computer: an antivirus, a disk clean-up tool, a backup tool or a file compressor.
7. **What does an assembler do?**  
   It translates a program written in assembly language into machine language.
8. **Name two kinds of user interface.**  
   A command-line interface, where commands are typed, and a graphical user interface, with windows, icons and menus; touch and voice interfaces too.
9. **What is machine language?**  
   Instructions in binary that the CPU runs directly; a program in any other language must be translated into it.

## Chapter 3: Boolean Logic and Logic Circuits

1. **Why are NAND and NOR called universal gates?** *(in the book: question 23)*  
   Because any other gate, and so any logic circuit, can be built from NAND gates alone, or from NOR gates alone.
2. **State De Morgan's first law.** *(in the book: question 24)*  
   (A + B)' = A' · B': the complement of an OR is the AND of the complements.
3. **When does an XOR gate give 1?**  
   When its two inputs are different; it gives 0 when they are the same.
4. **How many rows has the truth table of three inputs?**  
   Eight, that is 2³: each input has two values, so every new input doubles the combinations.
5. **State De Morgan's second law.**  
   (A · B)' = A' + B': the complement of an AND is the OR of the complements.
6. **What does a NAND gate do?**  
   It is an AND followed by a NOT: its output is 0 only when all its inputs are 1.
7. **When does a NOR gate give 1?**  
   Only when all its inputs are 0.
8. **What is a logic circuit?**  
   Gates joined so that the output of one is the input of another, to work out a Boolean expression.

## Chapter 4: Number Systems and Encoding Schemes

1. **Why does a computer use binary numbers?** *(in the book: question 25)*  
   Its circuits have two states, on and off, which two digits, 1 and 0, represent reliably.
2. **What is 25 in binary?** *(in the book: question 26)*  
   11001 (16 + 8 + 1).
3. **Why is hexadecimal used?** *(in the book: question 27)*  
   One hex digit stands for exactly four bits, so long binary numbers become short and easy to read.
4. **How is ASCII different from Unicode?** *(in the book: question 28)*  
   ASCII is a 7-bit code for 128 characters, enough for English; Unicode gives a number to every character of every script; UTF-8 stores it in 1 to 4 bytes, UTF-32 always in 4.
5. **Convert binary 1011 to decimal.**  
   11: the place values are 8, 4, 2, 1, so 8 + 0 + 2 + 1 = 11.
6. **What is the base of the octal system, and which digits does it use?**  
   Base 8; the digits 0 to 7.
7. **Convert binary 11010110 to hexadecimal.**  
   D6: group the bits in fours from the right, 1101 is D and 0110 is 6.
8. **How do you convert a decimal number to binary?**  
   Divide it by 2 again and again, note each remainder, and read the remainders from the last one to the first.
9. **What is ISCII?**  
   The Indian Script Code for Information Interchange: an 8-bit code for the characters of Indian scripts.
10. **Why is UTF-8 used so widely?**  
   It stores an ASCII character in one byte and uses more bytes only for other characters, so English text stays small while every script can be stored.

## Chapter 5: Problem Solving

1. **What is an algorithm?**  
   A finite set of clear steps, in order, that solves a problem.
2. **What are the steps of problem solving?**  
   Analyse the problem, develop an algorithm, code it, test it and debug it; after delivery, maintain it.
3. **What is a flowchart? Name two of its symbols.**  
   A picture of an algorithm, with standard boxes joined by arrows: an oval for Start and Stop, a parallelogram for input and output, a rectangle for a process, a diamond for a decision.
4. **What is pseudocode?**  
   The steps of an algorithm written in plain words close to a program, without the exact rules of a programming language.
5. **What is decomposition?**  
   Breaking a large problem into smaller parts that can be solved one at a time.
6. **What is a dry run?**  
   Following an algorithm by hand for one input and writing each value in a trace table, to check it before it is run.

## Chapter 6: Getting Started with Python

1. **What are tokens? Name the five kinds.** *(in the book: question 29)*  
   The smallest units of a program: keywords, identifiers, literals, operators and punctuators.
2. **What are the rules for an identifier?** *(in the book: question 30)*  
   Letters, digits and the underscore only; it may not start with a digit; it may not be a keyword; capitals and small letters are different.
3. **How is interactive mode different from script mode?** *(in the book: question 31)*  
   In interactive mode (the shell) each statement runs as soon as it is typed; in script mode the program is saved in a file and run as a whole.
4. **What does dynamic typing mean?** *(in the book: question 32)*  
   A name has no fixed type: its type is that of the value it is tied to, and it may be tied to a value of another type later.
5. **What is a keyword? Give two examples.**  
   A word with a fixed meaning in Python, which cannot be used as a name: `if`, `while`, `True`.
6. **How do you write a comment in Python?**  
   With `#`: Python ignores everything after it on that line.
7. **What is a literal?**  
   A fixed value written in a program: `25`, `3.14`, `"Hi"`, `True`, `None`.
8. **What are an L-value and an R-value?**  
   In `x = y + 2`, the L-value `x` is the name that receives the value; the R-value `y + 2` is the value worked out on the right.
9. **What does `a, b = b, a` do?**  
   It swaps the values of `a` and `b`: the right side is worked out first, then each value goes to the name in the same place on the left.
10. **Who made Python, and when was it first released?**  
   Guido van Rossum; it was first released in 1991.

## Chapter 7: Data Types, Input and Output

1. **Which types are mutable, and which immutable?** *(in the book: question 33)*  
   Lists and dictionaries are mutable (they can change in place); `int`, `float`, `str` and tuples are immutable.
2. **What is `None`?** *(in the book: question 34)*  
   A special value meaning "no value"; its type is `NoneType`.
3. **What does `input()` return?** *(in the book: question 35)*  
   Always a string, whatever is typed; `int()` or `float()` turns it into a number.
4. **Name Python's number types.**  
   `int`, `float` and `complex`; `bool` is a kind of `int`.
5. **What does `type()` give?**  
   The type of a value: `type(3.0)` gives `<class 'float'>`.
6. **How is explicit conversion different from implicit conversion?**  
   Explicit conversion is written by you, with `int()`, `float()` or `str()`; implicit conversion is done by Python, as when `2 + 3.5` turns the 2 into a `float`.
7. **What does `print()` give back?**  
   `None`: it shows its values on the screen and returns nothing else.
8. **Why does `0.1 + 0.2` not give exactly `0.3`?**  
   A `float` is stored in binary, and 0.1 has no exact binary form, so the sum is `0.30000000000000004`.
9. **How is a list different from a dictionary?**  
   A list holds items in order and finds them by position; a dictionary holds key–value pairs and finds a value by its key.

## Chapter 8: Operators and Expressions

1. **How is `/` different from `//`?** *(in the book: question 36)*  
   `/` always gives a `float`: `7 / 2` is `3.5`. `//` is floor division, which rounds down: `7 // 2` is `3`, and `-7 // 2` is `-4`.
2. **What does `%` give?** *(in the book: question 37)*  
   The remainder of a division: `17 % 5` is `2`.
3. **How is `=` different from `==`?** *(in the book: question 38)*  
   `=` assigns a value to a name; `==` compares two values and gives `True` or `False`.
4. **What is short-circuit evaluation?** *(in the book: question 39)*  
   `and` stops at the first false operand and `or` at the first true one; the rest is not evaluated.
5. **What is the value of this expression: `2 ** 3 ** 2`?** *(in the book: question 40)*  
   512: `**` is evaluated from right to left, so it is `2 ** 9`.
6. **What is an expression?**  
   Values, names and operators that Python works out to a single value, such as `price * 2 + 50`.
7. **What is operator precedence?**  
   The order in which operators are worked out: `**` first, then the signs, then `*`, `/`, `//`, `%`, then `+` and `-`, then comparisons, then `not`, `and`, `or`.
8. **What does `x += 3` mean?**  
   The same as `x = x + 3`; `-=`, `*=`, `/=`, `//=`, `%=` and `**=` work the same way.
9. **How is `is` different from `==`?**  
   `==` asks whether two values are equal; `is` asks whether two names are tied to the very same object.
10. **What is the value of `10 % 3 ** 2`?**  
   1: `**` comes first, so it is `10 % 9`.
11. **What does `not` do?**  
   It turns `True` into `False` and `False` into `True`.

## Chapter 9: Conditional Statements

1. **Why does indentation matter in Python?** *(in the book: question 41)*  
   It marks a block: the statements of one `if`, loop or `else` have the same indentation. Wrong indentation stops the program with an `IndentationError`.
2. **How is `if`–`else` different from `if`–`elif`–`else`?**  
   `if`–`else` chooses one of two ways; `elif` adds more conditions, and only the block of the first true condition runs.
3. **What is a nested `if`?**  
   An `if` inside another `if`: the inner condition is asked only when the outer one is true.
4. **Which values count as false in a condition?**  
   `False`, `0`, `0.0`, the empty string, an empty list, tuple or dictionary, and `None`.
5. **Is `else` needed after every `if`?**  
   No: an `if` alone runs its block when the condition is true and does nothing otherwise.
6. **What is wrong with `if x = 5:`?**  
   `=` assigns a value; a condition needs `==`. Python stops with a `SyntaxError`.
7. **Why does an `if` line end with a colon?**  
   The colon ends the condition and says that an indented block follows.

## Chapter 10: Loops

1. **How is `break` different from `continue`?** *(in the book: question 42)*  
   `break` ends the loop at once; `continue` skips the rest of the current iteration and goes on to the next one.
2. **What numbers does `range(1, 10, 2)` give?** *(in the book: question 43)*  
   1, 3, 5, 7 and 9: the stop value 10 is never included.
3. **What is an infinite loop?** *(in the book: question 44)*  
   A loop whose condition never becomes false, such as `while True:` with no `break`; it runs until the program is stopped.
4. **How is a counting loop different from a conditional loop?**  
   A `for` loop counts over a known sequence or range; a `while` loop repeats as long as a condition is true.
5. **When does the `else` of a loop run?**  
   When the loop ends normally, not when it is ended by `break`.
6. **What is a nested loop?**  
   A loop inside another: the inner loop runs all its iterations for each iteration of the outer loop.
7. **What numbers does `range(5)` give?**  
   0, 1, 2, 3 and 4: it starts at 0 and stops before 5.
8. **What is `pass`?**  
   A statement that does nothing; it holds the place where Python needs a statement.
9. **How many times does `for i in range(2, 12, 3):` run?**  
   Four times, for 2, 5, 8 and 11.

## Chapter 11: Errors and Debugging

1. **Name the three kinds of error, with an example of each.** *(in the book: question 45)*  
   A syntax error breaks Python's rules (a missing colon); a run-time error stops a correct-looking program while it runs (division by zero); a logical error gives a wrong answer with no message (a wrong formula).
2. **What is debugging?**  
   Finding and correcting the errors in a program.
3. **What is an exception?**  
   An error found while the program runs, such as a `ZeroDivisionError`; Python stops and prints its message.
4. **Give an example of a logical error.**  
   Writing `<` where `<=` is needed, so the loop misses its last value: the program runs, but the answer is wrong.
5. **What does a `NameError` mean?**  
   A name was used before it was given a value, or it was misspelt.
6. **What does Python's error message tell you?**  
   The line where the error was found, the kind of error, and a short description.
7. **How does a trace table help in debugging?**  
   It shows the value of each name after each step, so you can see where a value first goes wrong.

## Chapter 12: Strings

1. **What happens when you write `s[0] = "J"` for a string `s`?** *(in the book: question 46)*  
   A `TypeError`: 'str' object does not support item assignment, because a string cannot change.
2. **What does the slice `s[2:5]` give?** *(in the book: question 47)*  
   The characters at positions 2, 3 and 4: the stop position is not included.
3. **How is `find()` different from `index()`?** *(in the book: question 48)*  
   For a substring that is not there, `find()` returns `-1`, while `index()` stops with a `ValueError`.
4. **What is a string?**  
   An ordered, immutable sequence of characters.
5. **What does `len("Class XI")` give?**  
   8: the space is a character too.
6. **How is `upper()` different from `isupper()`?**  
   `upper()` gives a copy of the string in capitals; `isupper()` gives `True` or `False`.
7. **What does `split()` do?**  
   It breaks a string into a list of words, at the spaces, or at the separator you give.
8. **What does `in` do with strings?**  
   It tests whether one string is part of another: `"at" in "Data"` is `True`.
9. **What does `s[::-1]` give?**  
   The string `s` reversed.

## Chapter 13: Lists

1. **How is `append()` different from `extend()`?** *(in the book: question 49)*  
   `append()` adds one item, so `[1].append([2, 3])` gives `[1, [2, 3]]`; `extend()` adds each item, giving `[1, 2, 3]`.
2. **How are `remove()`, `pop()` and `del` different?** *(in the book: question 50)*  
   `remove()` deletes the first item with a given value; `pop()` deletes the item at a position and gives it back; `del` is a statement that deletes an item or a slice.
3. **How is `sort()` different from `sorted()`?** *(in the book: question 54)*  
   `sort()` changes the list itself and returns `None`; `sorted()` returns a new sorted list and works on any sequence.
4. **What is a list?**  
   An ordered, mutable sequence of items, of any types, written in `[ ]`.
5. **What does `insert(i, x)` do?**  
   It puts `x` at position `i`, moving the later items one place along.
6. **How do you make a true copy of a list?**  
   `b = a.copy()` or `b = a[:]`; `b = a` gives only a second name for the same list.
7. **What is a nested list?**  
   A list whose items are lists; `L[i][j]` reaches item `j` of row `i`.
8. **What does `count()` give for a list?**  
   The number of times a value appears in the list.
9. **What does `L * 3` give?**  
   A new list with the items of `L` repeated three times; `L` itself does not change.

## Chapter 14: Tuples

1. **How is a list different from a tuple?** *(in the book: question 51)*  
   A list, in `[ ]`, can change; a tuple, in `( )`, cannot. A tuple of one item needs a comma: `(5,)`; `(5)` is just the number 5.
2. **How do you write an empty tuple, and a tuple of one item?**  
   `()` and `(5,)`.
3. **What is tuple unpacking?**  
   `a, b, c = t` gives each item of `t` to a name, in order; the counts must match.
4. **When would you use a tuple instead of a list?**  
   For data that must not change, such as the days of the week; a tuple can also be a dictionary key.
5. **Can a tuple hold a list?**  
   Yes: the list inside can change, though the tuple itself cannot.
6. **What do `count()` and `index()` of a tuple give?**  
   The number of times a value appears, and the position where it first appears.
7. **Can a tuple be sorted?**  
   Not in place, since it cannot change; `sorted(t)` gives a new sorted list.

## Chapter 15: Dictionaries

1. **What is a dictionary?** *(in the book: question 52)*  
   A collection of key–value pairs; the keys are unique and immutable, and a value is found by its key, not by a position.
2. **How is `d.get(k)` different from `d[k]`?** *(in the book: question 53)*  
   For a missing key, `get()` returns `None` (or the default you give), while `d[k]` stops with a `KeyError`.
3. **Can a dictionary have two equal keys?**  
   No: if a key is repeated, only its last value is kept.
4. **Which types can be dictionary keys?**  
   Immutable ones: numbers, strings, and tuples of immutable items; not lists or dictionaries.
5. **What do `keys()`, `values()` and `items()` give?**  
   The keys, the values, and the key–value pairs of the dictionary.
6. **How do you add a new pair to a dictionary?**  
   `d[key] = value`: if the key is already there, its value is replaced.
7. **What does `update()` do?**  
   It adds the pairs of another dictionary, replacing the values of keys already there.
8. **How does a `for` loop go through a dictionary?**  
   `for k in d:` visits each key; `d[k]` gives its value.

## Chapter 16: Python Modules

1. **What are the ways to import a module?** *(in the book: question 55)*  
   `import math` (then `math.sqrt()`), `import math as m` (an alias), `from math import sqrt` (the name alone), and `from math import *` (every name, best avoided).
2. **What can `random.randint(1, 6)` give?** *(in the book: question 56)*  
   A whole number from 1 to 6, both included; `random.randrange(1, 6)` never gives 6, and `random.random()` gives a `float` from 0 up to, but not including, 1.
3. **Which functions of the `statistics` module does the syllabus name?** *(in the book: question 57)*  
   `mean()`, `median()` and `mode()`.
4. **What is a module?**  
   A file of Python code, with functions and names, that a program can import and use.
5. **What does `math.ceil(4.2)` give?**  
   5: the smallest whole number not less than 4.2.
6. **How is `math.pow(2, 3)` different from `2 ** 3`?**  
   `math.pow()` always gives a `float`, 8.0; `2 ** 3` gives the `int` 8.
7. **What does `math.fabs(-4)` give?**  
   4.0: the absolute value, as a `float`.
8. **What does `random.seed()` do?**  
   It fixes the number the random formula starts from, so the same seed gives the same numbers every time.
9. **What does `statistics.mode([2, 2, 3, 3])` give?**  
   2: when two values are equally common, it gives the one met first.

## Chapter 17: Digital Footprints and Netiquette

1. **What is a digital footprint? Name its two kinds.** *(in the book: question 58)*  
   The trail of data a person leaves online. An active footprint is what you share on purpose (a post, a review); a passive one is collected without your action (your location, the sites you visit).
2. **What is netiquette? Give two rules.** *(in the book: question 59)*  
   The rules of good behaviour online: respect others' privacy, and do not post or forward anything you would not say face to face.
3. **What are cookies?**  
   Small pieces of data a website stores in your browser, to remember you and what you did on the site.
4. **What is cyberbullying?**  
   Harassing, threatening or shaming someone online.
5. **How can you keep your digital footprint small?**  
   Share less, check the privacy settings, delete accounts you no longer use, and refuse cookies you do not need.
6. **What is an IP address?**  
   A number that identifies a device on a network or on the internet.
7. **What is an internet troll?**  
   Someone who posts provoking or offensive messages on purpose, to upset others.
8. **Give two rules of good communication online.**  
   Be polite and brief, and do not send spam or write in capitals, which reads as shouting.

## Chapter 18: Intellectual Property and Open Source

1. **How do copyright, a patent and a trademark differ?** *(in the book: question 60)*  
   Copyright protects a creative work (a book, a song, a program); a patent protects an invention; a trademark protects a brand's name or logo.
2. **What is plagiarism, and how do you avoid it?** *(in the book: question 61)*  
   Presenting someone else's work as your own; avoid it by giving credit to the source.
3. **How is open-source software different from freeware?** *(in the book: question 62)*  
   Open source gives the source code, which anyone may study, change and share; freeware is free of cost, but its source code is closed.
4. **What is intellectual property?**  
   A creation of the mind, such as a work, an invention, a design or a brand name, which belongs to its creator.
5. **What is a software licence?**  
   The owner's permission, which says how the software may be used, copied or shared.
6. **What is a Creative Commons licence?**  
   A licence with which a creator lets others share a work on conditions, such as giving credit.
7. **What is the GPL?**  
   A free-software licence: anyone may use, change and share the software, but a changed version must be shared under the same licence.
8. **What is software piracy?**  
   Copying, using or selling software without its licence.
9. **What is copyright infringement?**  
   Using a protected work, such as copying or sharing it, without the owner's permission.

## Chapter 19: Cyber Crime, Cyber Safety, Malware and the IT Act

1. **What is phishing?** *(in the book: question 63)*  
   A fake message or website that pretends to be a trusted one in order to steal a password, an OTP or bank details.
2. **How do a virus, a worm and a trojan differ?** *(in the book: question 64)*  
   A virus attaches itself to a file and spreads when the file is opened; a worm spreads by itself over a network; a trojan looks like a useful program and hides a harmful one.
3. **Where do you report a cyber crime in India?** *(in the book: question 65)*  
   On the helpline 1930, or at cybercrime.gov.in.
4. **What is the IT Act?** *(in the book: question 66)*  
   The Information Technology Act, 2000: India's law that recognises electronic records and digital signatures and deals with cyber crime.
5. **What is hacking?**  
   Getting into a computer, an account or its data without permission.
6. **What is ransomware?**  
   Malware that locks or encrypts your files and demands money to give them back.
7. **What is a firewall?**  
   A program or a device that checks the traffic of a network and blocks what is not allowed.
8. **What is identity theft?**  
   Using someone's personal details to pretend to be them, often to take money.
9. **How does antivirus software help?**  
   It scans files, finds and removes malware, and blocks known threats.
10. **What is spyware?**  
   Malware that secretly watches what you do and sends it to someone else.

## Chapter 20: E-waste, Technology and Society

1. **What is e-waste, and how should it be disposed of?** *(in the book: question 67)*  
   Electrical and electronic equipment thrown away; give it to a registered recycler, the maker's take-back scheme or the school's collection drive, never to the dustbin or a fire.
2. **What is ergonomics?** *(in the book: question 68)*  
   Designing and arranging a workplace, its furniture and equipment so that it is safe and comfortable for the user.
3. **Why is e-waste harmful?**  
   It holds metals such as lead, mercury and cadmium, which poison the soil and water if it is dumped or burnt.
4. **What are the three Rs of e-waste?**  
   Reduce, reuse and recycle.
5. **What health problems can long use of a computer cause?**  
   Eye strain, neck and back pain, pain in the wrists, and poor sleep.
6. **How should you sit at a computer?**  
   Back straight and supported, feet flat, the screen at eye level about an arm's length away, and the wrists straight.
7. **How can technology help people with disabilities?**  
   Screen readers, text-to-speech, captions, voice input and larger text let more people use computers.
8. **What gender issues arise in computing?**  
   Fewer girls take up computer science, because of stereotypes and less access; schools can encourage equal participation.

