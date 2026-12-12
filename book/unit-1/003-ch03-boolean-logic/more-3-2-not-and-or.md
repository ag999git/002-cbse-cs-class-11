# Online for 3.2: the basic gates: NOT, AND, OR

*Chapter 3 · section 3.2. The book explains the NOT, AND and OR gates: symbol, rule, expression and truth table, each with a real-life example. This page links the gate player, shows the three gates with more inputs and as Venn diagrams, links De Morgan's laws as Venn diagrams, and shows the book's three pictures in full colour.*

| Online page | What you will find |
|---|---|
| [The gate player](see-it-gate-player.md) | Press the inputs of a NOT, an AND or an OR gate (and the other gates) and watch the output and the row of the truth table light up |
| [De Morgan's laws in Venn diagrams](see-it-de-morgan-venn.md) | De Morgan's laws of section 3.6 in Venn diagrams, step by step; shade any expression yourself |

## The gates with more inputs

NOT always has **one** input. AND and OR can have three, four or more, and the rule stays the same: **AND** gives 1 only when **every** input is 1, **OR** gives 0 only when **every** input is 0.

| A | B | C | AND: A·B·C | OR: A + B + C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

With four inputs there are 2⁴ = 16 rows: AND gives 1 in only one of them (1111), OR gives 0 in only one (0000).

![AND and OR with four inputs](../../assets/images/ch03/c03-gates-4in.png){ width="420" }

*Reading the figure:* the symbols are the same as for two inputs, with more input lines. NAND, XOR and XNOR with four inputs are on the page [Gates with four inputs](beyond-four-input-gates.md).

## The three gates as Venn diagrams

You have met Venn diagrams in Mathematics. Let circle A be "everything where A is 1". Then each gate is a shaded region:

![NOT, AND and OR as Venn diagrams](../../assets/images/ch03/c03-fig-venn.png)

*Reading the figure:* **A'** is everything **outside** the circle; **A · B** is only the overlap (both); **A + B** is everything inside either circle (at least one). The Venn diagram and the truth table say the same thing: the overlap is the last row of the AND table, and the whole shaded area is every row of the OR table that gives 1.

## The book's pictures in full colour

![The emergency light: a NOT gate](../../assets/images/ch03/colour-an-not.jpg)

*The emergency light:* it comes on when the mains power is **off**, and goes off when the power is on: NOT.

![The bank locker with two keys: an AND gate](../../assets/images/ch03/colour-an-and.jpg)

*The bank locker:* it opens only when **both** keys turn: AND.

![The doorbell with two buttons: an OR gate](../../assets/images/ch03/colour-an-or.jpg)

*The doorbell with two buttons:* **either** button rings it: OR.

**In one line:** **NOT** gives the opposite of its one input; **AND** gives 1 only when **all** inputs are 1; **OR** gives 1 when **at least one** input is 1.
