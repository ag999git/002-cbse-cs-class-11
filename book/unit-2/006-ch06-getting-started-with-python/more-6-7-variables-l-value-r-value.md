# Online for 6.7: variables, L-value and R-value

*Chapter 6 · section 6.7. The book explains an object, assignment one line at a time, static and dynamic typing, strong typing, L-value and R-value, and multiple assignment. This page links names and objects drawn line by line, 25 tricky assignments, and two comparisons with Java and JavaScript.*

**What the printed code promised, and where it is:**

- *Exam (★★):* names and objects, drawn line by line for ten short programs, with `id()` and `type()` after every line: [Names and objects, step by step](see-it-names-and-objects.md).
- *Exam (★★):* 25 tricky assignments to predict, with several names on the left and `None`: [Tricky assignments and None](practice-tricky-assignments-and-none.md).
- *Beyond the syllabus:* the four lines of this section written in Java, with the compiler's own messages: [Python and Java, step by step](compare-python-and-java.md).
- *Beyond the syllabus:* strong and weak typing in Python and JavaScript, side by side: [Strong and weak typing](compare-strong-and-weak-typing.md).

| Online page | What you will find |
|---|---|
| [Names and objects, step by step](see-it-names-and-objects.md) | *See it · Exam (★★):* choose a program, press Next line, and see every name (tag) and the object it points to |
| [Tricky assignments and `None`](practice-tricky-assignments-and-none.md) | *Practice · Exam (★★):* the one rule (the whole right side first) and 25 assignments to predict, every output made by Python |
| [Python and Java, step by step](compare-python-and-java.md) | *Beyond the syllabus:* the same program in Java: declared types, and the error Java gives where Python moves the tag |
| [Strong and weak typing](compare-strong-and-weak-typing.md) | *Beyond the syllabus:* `"5" + 3` in Python (an error) and in JavaScript (`"53"`) |

!!! tip "Exam Byte: Which error comes first?"

    A `SyntaxError` means Python cannot read a line, so it stops **before running anything**: not even line 1 prints. A `NameError` or `TypeError` comes only when the faulty line runs, so every line before it has already printed. In a "find the errors" question, name the syntax errors first.

    *The same Exam Byte is printed in section 6.7 of the book.*

## The drawings of section 6.7

![The two questions about types: when they are checked (static or dynamic) and whether they are mixed quietly (strong or weak)](../../assets/images/ch06/c06-v2-typing-grid.png){ width="420" }

*The two questions about types: when they are checked (static or dynamic) and whether they are mixed quietly (strong or weak).*

![= in mathematics is a balance; = in Python is an arrow from right to left](../../assets/images/ch06/c06-v6-balance.png){ width="420" }

*= in mathematics is a balance; = in Python is an arrow from right to left.*

![The swap as three glasses: x, y and an empty t; each pour is one line of the program](../../assets/images/ch06/c06-v7-glasses-v2.png){ width="680" }

*The swap as three glasses: x, y and an empty t; each pour is one line of the program.*


## The flowcharts of the programs of section 6.7

Every program printed in section 6.7, drawn as a flowchart whose boxes carry the program's line numbers, with what Python does at each line:

- [Four lines, one at a time](practice-flowcharts-of-the-programs.md#p11)
- [A name with no object](practice-flowcharts-of-the-programs.md#p12)
- [Python refuses to mix a string and a number](practice-flowcharts-of-the-programs.md#p13)
- [A literal cannot be an L-value](practice-flowcharts-of-the-programs.md#p14)
- [Several names in one line](practice-flowcharts-of-the-programs.md#p15)
- [Right side first](practice-flowcharts-of-the-programs.md#p16)
- [Swap with a third variable](practice-flowcharts-of-the-programs.md#p17)
