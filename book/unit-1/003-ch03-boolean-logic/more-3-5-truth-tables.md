# Online for 3.5: truth tables for any expression

*Chapter 3 · section 3.5. The book makes the truth table of an expression column by column, inside out, and shows gates with three inputs. This page links the truth-table maker (it also checks your own tables), gates with four inputs, the 3-input XOR as switches, and how an expression is read straight off a truth table.*

| Online page | What you will find |
|---|---|
| [The truth-table maker](see-it-truth-table-maker.md) | Type any expression and see its truth table built column by column; check a table you made yourself |
| [The staircase switches](see-it-staircase-switches.md) | The 3-input XOR as three switches on one light: press *Add a middle switch* |
| [Gates with four inputs](beyond-four-input-gates.md) | Every gate with four inputs, its 16-row table, and how it is built from 2-input gates |
| [From a truth table back to an expression: SOP, POS and K-maps](beyond-sop-pos-kmap.md) | Beyond the syllabus: from a truth table back to an expression (sum of products, product of sums, Karnaugh maps) |
| [Truth tables of expressions (30 questions)](questions/09-truth-tables.md) | Thirty truth tables to make, each answer computed |
| [Boolean playground (opens in Google Colab)](https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/ch03-boolean-playground.ipynb) | Make truth tables in Python |

## One more, step by step

The truth table of **Y = A·B' + C**: three letters, so 2³ = 8 rows; the columns in the order of B-N-A-O: first B' (NOT), then A·B' (AND), then the whole expression (OR).

| A | B | C | B' | A·B' | A·B' + C |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |

Check it on the truth-table maker: type `A·B' + C` and work out one column at a time.

**In one line:** to make the truth table of an expression, write every row of the inputs in counting order, then one column for each part, **inside out** (brackets, NOT, AND, OR), ending with the output.
