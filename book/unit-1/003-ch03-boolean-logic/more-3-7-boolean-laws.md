# Online for 3.7: the other Boolean laws

*Chapter 3 · section 3.7. The book gives the Boolean laws with what their names mean, proves the distributive and De Morgan's laws algebraically, and simplifies expressions. This page gives the postulates, two more laws (redundant literal and consensus), every law proved with its truth table and many algebraically, a "name the law" drill with forty expressions, and twenty expressions to simplify with every step and its law.*

| Online page | What you will find |
|---|---|
| [Duality, tautology and fallacy](sometimes-asked-duality-tautology.md) | Duals, tautologies and fallacies, with practice |
| [From a truth table back to an expression: SOP, POS and K-maps](beyond-sop-pos-kmap.md) | Beyond the syllabus: how engineers simplify with Karnaugh maps |
| [The truth-table maker](see-it-truth-table-maker.md) | Check any law yourself: type each side and compare the columns |

## Where the laws come from: the postulates

Four **postulates**, rules accepted without proof, from which every law is proved:

1. A Boolean variable is either 0 or 1: if A ≠ 0 then A = 1, and if A ≠ 1 then A = 0.
2. OR: 0 + 0 = 0; 0 + 1 = 1; 1 + 0 = 1; 1 + 1 = 1.
3. AND: 0·0 = 0; 0·1 = 0; 1·0 = 0; 1·1 = 1.
4. NOT: 0' = 1; 1' = 0.

## Two more laws

These two are not in the printed table. They are rarely asked, but they shorten many expressions.

| Law | OR form | AND form | Why it works |
|---|:-:|:-:|---|
| **Redundant literal** | A + A'·B = A + B | A·(A' + B) = A·B | If A is 1, the OR is 1 anyway; if A is 0, A' is 1, so A'·B is just B: the A' is not needed |
| **Consensus** | A·B + A'·C + B·C = A·B + A'·C | (A + B)·(A' + C)·(B + C) = (A + B)·(A' + C) | When B·C is 1, either A is 1 (then A·B is 1) or A is 0 (then A'·C is 1): B·C adds nothing new |

## Every law proved with its truth table

Each row of a table tries one combination; the two sides of a law give the same column in every row.

### Identity

**A + 0 = A**

| A | A + 0 | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |

**A·1 = A**

| A | A·1 | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |

### Null

**A + 1 = 1**

| A | A + 1 | 1 |
|:-:|:-:|:-:|
| 0 | 1 | 1 |
| 1 | 1 | 1 |

**A·0 = 0**

| A | A·0 | 0 |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |

### Idempotent

**A + A = A**

| A | A + A | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |

**A·A = A**

| A | A·A | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |

**Algebraically:** A + A<br>= (A + A)·1 *(identity)*<br>= (A + A)·(A + A') *(complement)*<br>= A + A·A' *(distributive, second form)*<br>= A + 0 *(complement)*<br>= A *(identity)*

### Complement

**A + A' = 1**

| A | A + A' | 1 |
|:-:|:-:|:-:|
| 0 | 1 | 1 |
| 1 | 1 | 1 |

**A·A' = 0**

| A | A·A' | 0 |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |

### Involution

**(A')' = A**

| A | (A')' | A |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 1 | 1 | 1 |

### Commutative

**A + B = B + A**

| A | B | A + B | B + A |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

**A·B = B·A**

| A | B | A·B | B·A |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

### Associative

**A + (B + C) = (A + B) + C**

| A | B | C | A + (B + C) | (A + B) + C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

**A·(B·C) = (A·B)·C**

| A | B | C | A·(B·C) | (A·B)·C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 |

### Distributive

**A·(B + C) = A·B + A·C**

| A | B | C | A·(B + C) | A·B + A·C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

**A + B·C = (A + B)·(A + C)**

| A | B | C | A + B·C | (A + B)·(A + C) |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

### Absorption

**A + A·B = A**

| A | B | A + A·B | A |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

**A·(A + B) = A**

| A | B | A·(A + B) | A |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

**Algebraically:** A + A·B<br>= A·1 + A·B *(identity)*<br>= A·(1 + B) *(distributive)*<br>= A·1 *(null)*<br>= A *(identity)*

**Algebraically:** A·(A + B)<br>= A·A + A·B *(distributive)*<br>= A + A·B *(idempotent)*<br>= A *(absorption, first form)*

### De Morgan

**(A + B)' = A'·B'**

| A | B | (A + B)' | A'·B' |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 |

**(A·B)' = A' + B'**

| A | B | (A·B)' | A' + B' |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

### Redundant literal

**A + A'·B = A + B**

| A | B | A + A'·B | A + B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

**A·(A' + B) = A·B**

| A | B | A·(A' + B) | A·B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

**Algebraically:** A + A'·B<br>= (A + A')·(A + B) *(distributive, second form)*<br>= 1·(A + B) *(complement)*<br>= A + B *(identity)*

**Algebraically:** A·(A' + B)<br>= A·A' + A·B *(distributive)*<br>= 0 + A·B *(complement)*<br>= A·B *(identity)*

### Consensus

**A·B + A'·C + B·C = A·B + A'·C**

| A | B | C | A·B + A'·C + B·C | A·B + A'·C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

**(A + B)·(A' + C)·(B + C) = (A + B)·(A' + C)**

| A | B | C | (A + B)·(A' + C)·(B + C) | (A + B)·(A' + C) |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 |

**Algebraically:** A·B + A'·C + B·C<br>= A·B + A'·C + B·C·(A + A') *(complement, identity)*<br>= A·B + A'·C + A·B·C + A'·B·C *(distributive)*<br>= A·B·(1 + C) + A'·C·(1 + B) *(distributive)*<br>= A·B + A'·C *(null, identity)*

## Name the law: forty expressions

Each line is true for every row. Name the law it shows (the letters may stand for whole expressions).

**1.** P + 0 = P

??? success "The answer (try first)"

    The **identity** law (OR form).

**2.** Q·1 = Q

??? success "The answer (try first)"

    The **identity** law (AND form).

**3.** (A + B)·1 = A + B

??? success "The answer (try first)"

    The **identity** law (AND form, with X = A + B).

**4.** X + 1 = 1

??? success "The answer (try first)"

    The **null** law (OR form).

**5.** C·D·0 = 0

??? success "The answer (try first)"

    The **null** law (AND form).

**6.** 1 + A·B = 1

??? success "The answer (try first)"

    The **null** law (OR form, with the 1 written first).

**7.** B + B = B

??? success "The answer (try first)"

    The **idempotent** law (OR form).

**8.** C·C = C

??? success "The answer (try first)"

    The **idempotent** law (AND form).

**9.** (P + Q)·(P + Q) = P + Q

??? success "The answer (try first)"

    The **idempotent** law (AND form, with X = P + Q).

**10.** X + X' = 1

??? success "The answer (try first)"

    The **complement** law (OR form).

**11.** Y·Y' = 0

??? success "The answer (try first)"

    The **complement** law (AND form).

**12.** A·B + (A·B)' = 1

??? success "The answer (try first)"

    The **complement** law (OR form, with X = A·B).

**13.** (A + B)·(A + B)' = 0

??? success "The answer (try first)"

    The **complement** law (AND form, with X = A + B).

**14.** (C')' = C

??? success "The answer (try first)"

    The **involution** law.

**15.** ((A + B)')' = A + B

??? success "The answer (try first)"

    The **involution** law (with X = A + B).

**16.** P + Q = Q + P

??? success "The answer (try first)"

    The **commutative** law (OR form).

**17.** A·B = B·A

??? success "The answer (try first)"

    The **commutative** law (AND form).

**18.** C·D + E = E + C·D

??? success "The answer (try first)"

    The **commutative** law (OR form).

**19.** A + (B + C) = (A + B) + C

??? success "The answer (try first)"

    The **associative** law (OR form).

**20.** P·(Q·R) = (P·Q)·R

??? success "The answer (try first)"

    The **associative** law (AND form).

**21.** X + (Y·Z + W) = (X + Y·Z) + W

??? success "The answer (try first)"

    The **associative** law (OR form).

**22.** A·(B + C) = A·B + A·C

??? success "The answer (try first)"

    The **distributive** law (first form).

**23.** P + Q·R = (P + Q)·(P + R)

??? success "The answer (try first)"

    The **distributive** law (second form).

**24.** X·(Y + Z') = X·Y + X·Z'

??? success "The answer (try first)"

    The **distributive** law (first form).

**25.** (A + B)·(A + C) = A + B·C

??? success "The answer (try first)"

    The **distributive** law (second form, read from right to left).

**26.** P·Q + P·R = P·(Q + R)

??? success "The answer (try first)"

    The **distributive** law (first form, read from right to left: taking P out).

**27.** B·(C + D) = B·C + B·D

??? success "The answer (try first)"

    The **distributive** law (first form).

**28.** A + A·B = A

??? success "The answer (try first)"

    The **absorption** law (OR form).

**29.** X·(X + Y) = X

??? success "The answer (try first)"

    The **absorption** law (AND form).

**30.** P + P·Q·R = P

??? success "The answer (try first)"

    The **absorption** law (OR form, with Y = Q·R).

**31.** C·D + C·D·E = C·D

??? success "The answer (try first)"

    The **absorption** law (OR form, with X = C·D).

**32.** (A·B)' = A' + B'

??? success "The answer (try first)"

    The **De Morgan** law (second law).

**33.** (X + Y)' = X'·Y'

??? success "The answer (try first)"

    The **De Morgan** law (first law).

**34.** (P·Q·R)' = P' + Q' + R'

??? success "The answer (try first)"

    The **De Morgan** law (second law, three letters).

**35.** (A + B + C)' = A'·B'·C'

??? success "The answer (try first)"

    The **De Morgan** law (first law, three letters).

**36.** (P + Q)' = P'·Q'

??? success "The answer (try first)"

    The **De Morgan** law (first law).

**37.** A + A'·B = A + B

??? success "The answer (try first)"

    The **redundant literal** law (OR form).

**38.** X·(X' + Y) = X·Y

??? success "The answer (try first)"

    The **redundant literal** law (AND form).

**39.** P·Q + P'·R + Q·R = P·Q + P'·R

??? success "The answer (try first)"

    The **consensus** law (OR form).

**40.** (A + B) + 0 = A + B

??? success "The answer (try first)"

    The **identity** law (OR form, with X = A + B).

## Twenty expressions to simplify

Simplify each, naming the law at every step. Then check your answer with a truth table (or the truth-table maker).

**1.** P·Q + P·Q'

??? success "The answer (try first)"

    P·Q + P·Q'<br>= P·(Q + Q') *(distributive)*<br>= P·1 *(complement)*<br>= P *(identity)*

**2.** (A + B)·(A + B')

??? success "The answer (try first)"

    (A + B)·(A + B')<br>= A + B·B' *(distributive, second form)*<br>= A + 0 *(complement)*<br>= A *(identity)*

**3.** A·(A' + B)

??? success "The answer (try first)"

    A·(A' + B)<br>= A·A' + A·B *(distributive)*<br>= 0 + A·B *(complement)*<br>= A·B *(identity)*

**4.** A + A'·B

??? success "The answer (try first)"

    A + A'·B<br>= (A + A')·(A + B) *(distributive, second form)*<br>= 1·(A + B) *(complement)*<br>= A + B *(identity)*

**5.** A·B + A·B·C

??? success "The answer (try first)"

    A·B + A·B·C<br>= A·B·(1 + C) *(distributive)*<br>= A·B·1 *(null)*<br>= A·B *(identity)*

**6.** (A + B)' + B

??? success "The answer (try first)"

    (A + B)' + B<br>= A'·B' + B *(De Morgan)*<br>= (A' + B)·(B' + B) *(distributive, second form)*<br>= (A' + B)·1 *(complement)*<br>= A' + B *(identity)*

**7.** (A·B)'·A

??? success "The answer (try first)"

    (A·B)'·A<br>= (A' + B')·A *(De Morgan)*<br>= A'·A + B'·A *(distributive)*<br>= 0 + A·B' *(complement, commutative)*<br>= A·B' *(identity)*

**8.** A·B + A'·C + B·C

??? success "The answer (try first)"

    A·B + A'·C + B·C<br>= A·B + A'·C + B·C·(A + A') *(complement, identity)*<br>= A·B + A'·C + A·B·C + A'·B·C *(distributive)*<br>= A·B·(1 + C) + A'·C·(1 + B) *(distributive)*<br>= A·B + A'·C *(null, identity)*

**9.** X·(X + Y) + Y·(Y + Z)

??? success "The answer (try first)"

    X·(X + Y) + Y·(Y + Z)<br>= X + Y·(Y + Z) *(absorption)*<br>= X + Y *(absorption)*

**10.** (A + A')·(B + C)

??? success "The answer (try first)"

    (A + A')·(B + C)<br>= 1·(B + C) *(complement)*<br>= B + C *(identity)*

**11.** A·B·C + A·B'·C

??? success "The answer (try first)"

    A·B·C + A·B'·C<br>= A·C·(B + B') *(distributive)*<br>= A·C·1 *(complement)*<br>= A·C *(identity)*

**12.** (A' + B')'

??? success "The answer (try first)"

    (A' + B')'<br>= (A')'·(B')' *(De Morgan)*<br>= A·B *(involution)*

**13.** ((A + B)'·C')'

??? success "The answer (try first)"

    ((A + B)'·C')'<br>= ((A + B)')' + (C')' *(De Morgan)*<br>= A + B + C *(involution)*

**14.** A'·B' + A'·B + A·B

??? success "The answer (try first)"

    A'·B' + A'·B + A·B<br>= A'·(B' + B) + A·B *(distributive)*<br>= A'·1 + A·B *(complement)*<br>= A' + A·B *(identity)*<br>= (A' + A)·(A' + B) *(distributive, second form)*<br>= 1·(A' + B) *(complement)*<br>= A' + B *(identity)*

**15.** A·(A + B)·(A + B + C)

??? success "The answer (try first)"

    A·(A + B)·(A + B + C)<br>= A·(A + B + C) *(absorption)*<br>= A *(absorption)*

**16.** (A + 1)·(B + 0) + C·C'

??? success "The answer (try first)"

    (A + 1)·(B + 0) + C·C'<br>= 1·B + 0 *(null, identity, complement)*<br>= B *(identity)*

**17.** A·B' + A'·B'

??? success "The answer (try first)"

    A·B' + A'·B'<br>= (A + A')·B' *(distributive)*<br>= 1·B' *(complement)*<br>= B' *(identity)*

**18.** (A + B)·(A' + B)

??? success "The answer (try first)"

    (A + B)·(A' + B)<br>= B + A·A' *(commutative, distributive (second form))*<br>= B + 0 *(complement)*<br>= B *(identity)*

**19.** A·B + (A·B)'

??? success "The answer (try first)"

    A·B + (A·B)'<br>= 1 *(complement: X + X' = 1 with X = A·B; a tautology)*

**20.** (A' + B)' + (A + B')'

??? success "The answer (try first)"

    (A' + B)' + (A + B')'<br>= (A')'·B' + A'·(B')' *(De Morgan)*<br>= A·B' + A'·B *(involution)*<br>= A ⊕ B *(this is XOR: 1 when A and B differ)*

**In one line:** a **Boolean law** is true for **every** combination of inputs; prove one with a truth table (every row) or algebraically (laws already known, one step at a time, each named).
