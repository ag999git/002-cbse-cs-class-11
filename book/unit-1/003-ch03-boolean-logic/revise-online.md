# Revise online: flashcards, glossary, the whole map, cover and recall

*Chapter 3 · Revise. Use these the day before a test, and again a week later.*

| Online page | What you will find |
|---|---|
| [Flashcards](flashcards.md) | Every term of the chapter on a card: say the meaning aloud, then turn it over |
| [Glossary](glossary.md) | Every term of the chapter, in alphabetical order, with its section |
| [The whole map](revise-chapter-map.md) | The whole chapter map, section by section, with the key fact of every concept |
| [Exam Bytes of Chapter 3](revise-exam-bytes.md) | The 17 exam tips printed in the chapter, in one place |
| [Questions](questions/index.md) | About 290 questions with answers, by type |

## Cover and recall: the one-page revision card

Cover the right-hand column, say the answer aloud, then uncover it.

| Ask yourself | Answer |
|---|---|
| How many rows for n inputs? | 2ⁿ (2, 4, 8, 16 for 1 to 4 inputs) |
| AND gives 1 when … | every input is 1 |
| OR gives 0 when … | every input is 0 |
| NAND gives 0 when … | every input is 1 (AND turned round) |
| NOR gives 1 when … | every input is 0 (OR turned round) |
| XOR gives 1 when … | the inputs differ (an odd number of 1s) |
| XNOR gives 1 when … | the inputs are the same (an even number of 1s) |
| The universal gates | NAND and NOR |
| The order of working | Brackets, NOT, AND, OR (B-N-A-O) |
| De Morgan, first law | (A + B)' = A'·B' |
| De Morgan, second law | (A·B)' = A' + B' |
| Complement law | A + A' = 1, A·A' = 0 |
| Absorption | A + A·B = A, A·(A + B) = A |
| Dual | swap + and ·, and 0 and 1 |
| Tautology, fallacy | 1 in every row; 0 in every row |

## Traps: true or false?

The statements examiners use to catch you. Decide, then open the answer.

**1.** A NAND gate gives 0 only when all inputs are 1

??? success "The answer (try first)"

    **True.** It is AND turned round.

**2.** A NOR gate gives 1 when any input is 1

??? success "The answer (try first)"

    **False.** NOR gives 1 only when all inputs are 0.

**3.** A + A' = 0

??? success "The answer (try first)"

    **False.** A + A' = 1 (complement law); A·A' = 0.

**4.** (A')' = A

??? success "The answer (try first)"

    **True.** Involution: the opposite of the opposite is the original.

**5.** A + B·C = (A + B)·(A + C)

??? success "The answer (try first)"

    **True.** Distributive law, second form.

**6.** XOR is a universal gate

??? success "The answer (try first)"

    **False.** Only NAND and NOR are universal.

**7.** A 3-input XOR gives 0 for 1, 1, 1

??? success "The answer (try first)"

    **False.** Three 1s is an odd number, so XOR gives 1.

**8.** (A + B)' = A' + B'

??? success "The answer (try first)"

    **False.** The sign must change too: (A + B)' = A'·B'.

**9.** 1 + 1 = 1 in Boolean algebra

??? success "The answer (try first)"

    **True.** + is OR: one 1 is enough.

**10.** A truth table with 3 inputs has 6 rows

??? success "The answer (try first)"

    **False.** Rows double with each input: 2³ = 8.
