# Online for 6.8: comments

*Chapter 6 · section 6.8. The book explains single-line and inline comments, notes over several lines, and the comments that help. This page links notes for people on real programs.*

**What the printed code promised, and where it is:**

- *Good practice:* notes for people: comments that help and comments that do not, on real programs, and how a note at the top tells a user what the program does: [Notes for people](good-practice-notes-for-people.md).

| Online page | What you will find |
|---|---|
| [Notes for people](good-practice-notes-for-people.md) | *Good practice:* comments that help, comments that only repeat the code, the note at the top of a program (its docstring), and triple quotes kept as a string |

*Why it matters:* in the lab test, documentation earns 20% of the marks of the program. Write the note at the top of every program of your practical file.

!!! tip "Exam Byte: A # inside quotes is not a comment"

    `print("#5")  # 5` prints `#5`. The first `#` is inside a string, so it is text; only the second `#`, outside the quotes, starts a comment.

    *The same Exam Byte is printed in section 6.8 of the book.*

## The drawing of section 6.8

![Three kinds of comment on one program](../../assets/images/ch06/c06-v8-comments.png){ width="680" }

*Three kinds of comment on one program.*


## The flowcharts of the programs of section 6.8

Every program printed in section 6.8, drawn as a flowchart whose boxes carry the program's line numbers, with what Python does at each line:

- [circle.py](practice-flowcharts-of-the-programs.md#p18)
- [Way 1: # on every line](practice-flowcharts-of-the-programs.md#p19)
- [Way 2: triple quotes](practice-flowcharts-of-the-programs.md#p20)
