# Online for 5.9: decomposition

*Chapter 5 · section 5.9. The book explains decomposition, the structure diagram, the food-delivery app and the railway reservation system, and computational thinking. This page links more systems decomposed, each with its structure diagram, and holds, beyond the syllabus, stepwise refinement and top-down and bottom-up design.*

| Online page | What you will find |
|---|---|
| [More systems, decomposed](explained-more-decompositions.md) | *Explained:* a school management system, a hospital system, a school cricket tournament and a UPI payment, each decomposed with its structure diagram |
| [More systems, decomposed](explained-more-decompositions.md#5-stepwise-refinement-the-report-card-from-one-line-to-boxes) | *Beyond the syllabus:* stepwise refinement of the report card, from one line to boxes |

**When to scan:** before a long question that asks you to decompose a system you have not seen. Start from what the user does, make one part for each job, and join the parts at the end.

## Stepwise refinement, top-down and bottom-up (beyond the syllabus)

*Beyond the syllabus.* Decomposition breaks a **problem** into parts. **Stepwise refinement** breaks an **algorithm** into smaller steps: a big step is written in one line, then each line is broken into smaller steps, again and again, until every step is simple enough to code. The report card of worked example W6, refined:

| Level | The algorithm |
|---|---|
| Level 1 | Work out the result of a student |
| Level 2 | Input the five marks → find the lowest mark → decide pass or fail → if pass, find the grade → print the result |
| Level 3 | "Decide pass or fail" becomes: is the lowest mark 33 or more? Yes: pass; No: fail. "Find the grade" becomes: work out the average; is it 90 or more? A; else is it 75 or more? B … |

*Reading the table:* each level says the same as the one above it, in smaller steps; level 3 is close to the flowchart of W6.

Working from the whole down to the small steps is **top-down design**. Building a program up from small parts that are already made and tested (a part that finds the lowest mark, a part that finds the grade) is **bottom-up design**. Real programs use both.

## The picture of section 5.9 in full colour

![The parcel changes hands at the gate: many parts of the app worked together](../../assets/images/ch05/colour-delivery.jpg){ width="560" }

*The parcel changes hands at the gate: many parts of the app worked together.*

**In one line:** **decomposition** breaks a big problem into parts that can be solved one at a time and joined; a **structure diagram** shows the parts as a tree.
