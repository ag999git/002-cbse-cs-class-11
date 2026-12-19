# Revise: Exam Bytes of Chapter 6

*Chapter 6 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*

## Section 6.5: Identifiers: where the marks are

In "identify the valid identifiers", write the reason beside every invalid name ("begins with a digit", "a keyword"): the reason earns the mark, not the list. Two names that surprise: `_` alone is a valid name, and so is `NONE`, because only `None` is a keyword.

## Section 6.7: Which error comes first?

A `SyntaxError` means Python cannot read a line, so it stops **before running anything**: not even line 1 prints. A `NameError` or `TypeError` comes only when the faulty line runs, so every line before it has already printed. In a "find the errors" question, name the syntax errors first.

## Section 6.8: A `#` inside quotes is not a comment

`print("#5")  # 5` prints `#5`. The first `#` is inside a string, so it is text; only the second `#`, outside the quotes, starts a comment.
