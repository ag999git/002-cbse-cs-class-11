# Online for 3.4: XOR, XNOR and all the gates together

*Chapter 3 · section 3.4. The book explains XOR and XNOR, puts all the gates on one page, shows them as switch circuits, and shows how to tell a gate from its output column. This page links the staircase switches, XOR and XNOR with four inputs, and all sixteen gates of two inputs; gives twenty output columns to name; and tells where the name "switching algebra" comes from.*

| Online page | What you will find |
|---|---|
| [The staircase switches](see-it-staircase-switches.md) | Flip the two staircase switches and watch the light; add a middle switch for a 3-input XOR |
| [XNOR, the "same answer" detector](beyond-xnor.md) | XNOR in depth: the "same answer" detector, and where it is used |
| [Gates with four inputs](beyond-four-input-gates.md) | XOR and XNOR (and the other gates) with four inputs |
| [All 16 gates of two inputs](challenge-16-functions.md) | All sixteen ways a gate with two inputs could behave |
| [The gate player](see-it-gate-player.md) | Press the inputs of every gate |

## Name the gate: twenty output columns

Each column is the output of one gate, read **top to bottom** in counting order (00, 01, 10, 11 for two inputs; 000 … 111 for three). Name the gate. The quick test: count the 1s and see **where** they are.

**1.** 2 inputs: output column **0 0 0 1**

??? success "The answer (try first)"

    **AND**, Y = A·B: only one 1, in the last row (every input 1).

**2.** 2 inputs: output column **0 1 1 0**

??? success "The answer (try first)"

    **XOR**, Y = A ⊕ B: 1 where an odd number of inputs are 1.

**3.** 2 inputs: output column **1 0 0 0**

??? success "The answer (try first)"

    **NOR**, Y = (A + B)': only one 1, in the first row: OR turned round.

**4.** 2 inputs: output column **0 1 1 1**

??? success "The answer (try first)"

    **OR**, Y = A + B: only one 0, in the first row (every input 0).

**5.** 2 inputs: output column **1 1 1 0**

??? success "The answer (try first)"

    **NAND**, Y = (A·B)': only one 0, in the last row: AND turned round.

**6.** 2 inputs: output column **1 0 0 1**

??? success "The answer (try first)"

    **XNOR**, Y = (A ⊕ B)': 1 where an even number of inputs are 1.

**7.** 1 input: output column **1 0**

??? success "The answer (try first)"

    **NOT**, Y = A': one input, and the output is its opposite.

**8.** 3 inputs: output column **0 0 0 0 0 0 0 1**

??? success "The answer (try first)"

    **AND**, Y = A·B·C: only one 1, in the last row (every input 1).

**9.** 3 inputs: output column **0 1 1 1 1 1 1 1**

??? success "The answer (try first)"

    **OR**, Y = A + B + C: only one 0, in the first row (every input 0).

**10.** 3 inputs: output column **0 1 1 0 1 0 0 1**

??? success "The answer (try first)"

    **XOR**, Y = A ⊕ B ⊕ C: 1 where an odd number of inputs are 1.

**11.** 3 inputs: output column **1 1 1 1 1 1 1 0**

??? success "The answer (try first)"

    **NAND**, Y = (A·B·C)': only one 0, in the last row: AND turned round.

**12.** 3 inputs: output column **1 0 0 0 0 0 0 0**

??? success "The answer (try first)"

    **NOR**, Y = (A + B + C)': only one 1, in the first row: OR turned round.

**13.** 3 inputs: output column **1 0 0 1 0 1 1 0**

??? success "The answer (try first)"

    **XNOR**, Y = (A ⊕ B ⊕ C)': 1 where an even number of inputs are 1.

**14.** 2 inputs: output column **0 1 1 0**

??? success "The answer (try first)"

    **XOR**, Y = A ⊕ B: 1 where an odd number of inputs are 1.

**15.** 2 inputs: output column **1 1 1 0**

??? success "The answer (try first)"

    **NAND**, Y = (A·B)': only one 0, in the last row: AND turned round.

**16.** 2 inputs: output column **0 1 1 1**

??? success "The answer (try first)"

    **OR**, Y = A + B: only one 0, in the first row (every input 0).

**17.** 3 inputs: output column **0 0 0 0 0 0 0 1**

??? success "The answer (try first)"

    **AND**, Y = A·B·C: only one 1, in the last row (every input 1).

**18.** 2 inputs: output column **1 0 0 0**

??? success "The answer (try first)"

    **NOR**, Y = (A + B)': only one 1, in the first row: OR turned round.

**19.** 3 inputs: output column **0 1 1 0 1 0 0 1**

??? success "The answer (try first)"

    **XOR**, Y = A ⊕ B ⊕ C: 1 where an odd number of inputs are 1.

**20.** 2 inputs: output column **1 0 0 1**

??? success "The answer (try first)"

    **XNOR**, Y = (A ⊕ B)': 1 where an even number of inputs are 1.

## Where "switching algebra" comes from

In 1938 Claude Shannon, a student in the USA, showed that George Boole's algebra describes circuits of switches exactly: switches in series behave as AND, switches in parallel as OR. That is why Boolean algebra is also called **switching algebra**, and why every computer is built from it.

## The staircase light in full colour

![The staircase light: an XOR gate](../../assets/images/ch03/colour-an-xor.jpg)

*The staircase light:* flip either switch and the light changes; it is on when the two switches are in different positions: XOR.

**In one line:** **XOR** gives 1 when its inputs **differ** (with more inputs: an **odd** number of 1s); **XNOR** is XOR turned round: 1 when the inputs are the **same**.
