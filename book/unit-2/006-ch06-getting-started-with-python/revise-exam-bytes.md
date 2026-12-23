# Revise: Exam Bytes of Chapter 6

*Chapter 6 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 11 of them, with their sections.*

## Section 6.1: Speed: Python's one weak point

Python is slower than C and C++, because it translates each statement while the program runs. For school programs the difference is too small to notice; for very heavy work, Python programs call ready-made modules written in C.

## Section 6.1: Your Python may say it a little differently

Every output in this book was made with Python 3.12. A later Python may word an error message slightly differently; the name of the error, such as `SyntaxError`, stays the same.

## Section 6.3: Save, then run

A script runs from its saved file. Press F5 on a new or changed file and IDLE first asks you to save it; the shell runs only what is saved, so save every change before you run again.

## Section 6.3: Never type `>>>` yourself

In the shell, `>>>` is Python's prompt: type only what comes after it. Copied into a script, `>>> print(1)` stops with `SyntaxError`.

## Section 6.3: An unexpected indent stops everything

`IndentationError` is a kind of `SyntaxError`: Python finds it while it reads the file, before it runs a single line, so not even line 1 prints.

## Section 6.4: Count quotes and brackets right

A string in quotes is **one** token, quotes included: `"Pass"` is one literal, not three. Each bracket, `(` and `)`, is a token of its own.

## Section 6.5: Identifiers: where the marks are

In "identify the valid identifiers", write the reason beside every invalid name ("begins with a digit", "a keyword"): the reason earns the mark, not the list. Two names that surprise: `_` alone is a valid name, and so is `NONE`, because only `None` is a keyword.

## Section 6.7: `type()` asks the object, not the name

After `x = 5`, `type(x)` gives `<class 'int'>`; after `x = "5"`, the same call gives `<class 'str'>`. The name has no type of its own: it tells you the type of the object it is tied to now.

## Section 6.7: Which error comes first

A `SyntaxError` means Python cannot read a line, so it stops **before running anything**: not even line 1 prints. A `NameError` or `TypeError` comes only when the faulty line runs, so every line before it has already printed. In a "find the errors" question, name the syntax errors first.

## Section 6.8: Put `#` before a line to switch it off

`# print(total)` is skipped, so the program runs as if the line were not there. Programmers do this to test a program without one line, and to find which line causes an error; delete the `#` to switch the line back on.

## Section 6.8: A `#` inside quotes is not a comment

`print("#5")  # 5` prints `#5`. The first `#` is inside a string, so it is text; only the second `#`, outside the quotes, starts a comment.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
