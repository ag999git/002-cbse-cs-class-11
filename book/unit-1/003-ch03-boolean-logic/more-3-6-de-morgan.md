# Online for 3.6: De Morgan's laws

*Chapter 3 · section 3.6. The book states De Morgan's two laws, proves them with truth tables, and finds the complement of an expression. This page proves the laws for three letters with eight-row tables, gives ten more complements to try, checks the laws algebraically, links the laws in Venn diagrams, and shows "bubble pushing".*

| Online page | What you will find |
|---|---|
| [De Morgan's laws in Venn diagrams](see-it-de-morgan-venn.md) | De Morgan's laws in Venn diagrams, step by step: A and A', B and B', then both sides of each law shaded on the same picture; shade any expression yourself |
| [Finding the complement (40 questions)](questions/08-complements.md) | Forty complements, every step shown |

## The laws for three letters

De Morgan's laws hold for any number of letters: open the bracket, **change the sign**, and **prime every letter**.

**(A + B + C)' = A'·B'·C'**

| A | B | C | A + B + C | (A + B + C)' | A'·B'·C' |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 |

**(A·B·C)' = A' + B' + C'**

| A | B | C | A·B·C | (A·B·C)' | A' + B' + C' |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |

In each table the last two columns are the same in all eight rows: the law is proved.

## Ten more complements

Find the complement F' of each. Open every prime over a bracket, one level at a time, then check one row.

**1.** F = P·Q + R

??? success "The answer (try first)"

    F' = (P·Q + R)'<br>= (P·Q)'·R'<br>= (P' + Q')·R'.

**2.** F = (X + Y')·Z

??? success "The answer (try first)"

    F' = ((X + Y')·Z)'<br>= (X + Y')' + Z'<br>= X'·Y + Z'.

**3.** F = A'·(B + C')

??? success "The answer (try first)"

    F' = (A'·(B + C'))'<br>= A + (B + C')'<br>= A + B'·C.

**4.** F = A·B' + C·D

??? success "The answer (try first)"

    F' = (A·B' + C·D)'<br>= (A·B')'·(C·D)'<br>= (A' + B)·(C' + D').

**5.** F = (P + Q)·(R + S')

??? success "The answer (try first)"

    F' = ((P + Q)·(R + S'))'<br>= (P + Q)' + (R + S')'<br>= P'·Q' + R'·S.

**6.** F = X'·Y'·Z

??? success "The answer (try first)"

    F' = (X'·Y'·Z)'<br>= X + Y + Z'.

**7.** F = (A + B·C)'

??? success "The answer (try first)"

    F' = (A + B·C)''<br>= A + B·C.

**8.** F = P' + Q·R'

??? success "The answer (try first)"

    F' = (P' + Q·R')'<br>= P·(Q·R')'<br>= P·(Q' + R).

**9.** F = A·(B + C)·D'

??? success "The answer (try first)"

    F' = (A·(B + C)·D')'<br>= A' + (B + C)' + D<br>= A' + B'·C' + D.

**10.** F = (X·Y)' + Z'

??? success "The answer (try first)"

    F' = ((X·Y)' + Z')'<br>= X·Y·Z.

## The laws checked algebraically

The printed book (section 3.7) proves the two laws for two letters with the complement law: an expression and its complement must give **X + X' = 1** and **X·X' = 0**, and only the complement does both. The same check works for three letters.

**First law:** X = A + B + C and the claimed complement A'·B'·C'.

- OR them: (A + B + C) + A'·B'·C' = (A + B + C + A')·(A + B + C + B')·(A + B + C + C') *(distributive, second form)* = 1·1·1 = **1** *(complement, null)*.
- AND them: (A + B + C)·A'·B'·C' = A·A'·B'·C' + B·A'·B'·C' + C·A'·B'·C' *(distributive)* = 0 + 0 + 0 = **0** *(complement, null)*.

Both hold, so A'·B'·C' is the complement of A + B + C.

## De Morgan's laws with gate symbols: "bubble pushing"

![NAND = OR with NOT on its inputs; NOR = AND with NOT on its inputs](../../assets/images/ch03/c03-fig-bubble.png)

*Reading the figure:* push the bubble from the output to the inputs and the shape changes: AND becomes OR, OR becomes AND. This is De Morgan's laws drawn as gates: (A·B)' = A' + B' and (A + B)' = A'·B'. Engineers use it to redraw circuits with fewer gates.

**In one line:** **(A + B)' = A'·B'** and **(A·B)' = A' + B'**: open the bracket, change the sign, prime each letter.
