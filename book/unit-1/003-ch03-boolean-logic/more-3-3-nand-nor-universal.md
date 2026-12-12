# Online for 3.3: NAND, NOR and the universal gates

*Chapter 3 · section 3.3. The book explains NAND and NOR, and why they are called universal gates. This page builds NOT, AND and OR from NAND gates only and then from NOR gates only, each tested row by row; draws a NAND gate made of four transistors; and explains why AND and OR alone can never make a NOT.*

| Online page | What you will find |
|---|---|
| [Circuits with NAND gates only, or NOR gates only (20 questions)](questions/11-nand-nor-only.md) | Twenty questions on circuits of NAND gates only and NOR gates only, with answers |
| [The gate player](see-it-gate-player.md) | Press the inputs of NAND and NOR and watch the output |

## NOT, AND and OR from NAND gates only

### NOT from NAND gates

Join both inputs of one NAND gate: A·A = A, so (A·A)' = A'.

![NOT built from NAND gates only](../../assets/images/ch03/c03-nand-not.png){ width="380" }

**Tested row by row:** the NAND circuit (A·A)' and the NOT gate A' give the same output in every row.

| A | NAND circuit: (A·A)' | NOT: A' |
|:-:|:-:|:-:|
| 0 | 1 | 1 |
| 1 | 0 | 0 |

### AND from NAND gates

A NAND gives (A·B)'; a second NAND used as a NOT turns it round again: ((A·B)')' = A·B.

![AND built from NAND gates only](../../assets/images/ch03/c03-nand-and.png){ width="380" }

**Tested row by row:** the NAND circuit ((A·B)'·(A·B)')' and the AND gate A·B give the same output in every row.

| A | B | NAND circuit: ((A·B)'·(A·B)')' | AND: A·B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

### OR from NAND gates

Two NANDs used as NOTs give A' and B'; a third NAND gives (A'·B')' = A + B (De Morgan, section 3.6).

![OR built from NAND gates only](../../assets/images/ch03/c03-nand-or.png){ width="380" }

**Tested row by row:** the NAND circuit (A'·B')' and the OR gate A + B give the same output in every row.

| A | B | NAND circuit: (A'·B')' | OR: A + B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

**Count the gates:** NOT needs one NAND gate, AND needs two, OR needs three.

## NOT, AND and OR from NOR gates only

### NOT from NOR gates

Join both inputs of one NOR gate: A + A = A, so (A + A)' = A'.

![NOT built from NOR gates only](../../assets/images/ch03/c03-nor-not.png){ width="380" }

**Tested row by row:** the NOR circuit (A + A)' and the NOT gate A' give the same output in every row.

| A | NOR circuit: (A + A)' | NOT: A' |
|:-:|:-:|:-:|
| 0 | 1 | 1 |
| 1 | 0 | 0 |

### OR from NOR gates

A NOR gives (A + B)'; a second NOR used as a NOT turns it round again: ((A + B)')' = A + B.

![OR built from NOR gates only](../../assets/images/ch03/c03-nor-or.png){ width="380" }

**Tested row by row:** the NOR circuit ((A + B)' + (A + B)')' and the OR gate A + B give the same output in every row.

| A | B | NOR circuit: ((A + B)' + (A + B)')' | OR: A + B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 |

### AND from NOR gates

Two NORs used as NOTs give A' and B'; a third NOR gives (A' + B')' = A·B (De Morgan, section 3.6).

![AND built from NOR gates only](../../assets/images/ch03/c03-nor-and.png){ width="380" }

**Tested row by row:** the NOR circuit (A' + B')' and the AND gate A·B give the same output in every row.

| A | B | NOR circuit: (A' + B')' | AND: A·B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

**Count the gates:** NOT needs one NOR gate, OR needs two, AND needs three.

## A NAND gate made of four transistors

Inside a chip, a gate is built from **transistors**: tiny switches that are opened and closed not by a finger but by a voltage (1 or 0) on their third wire, the **gate** wire. A NAND gate needs only four of them, which is one reason chips are built from NAND gates.

![A NAND gate made of four transistors](../../assets/images/ch03/c03-cmos-nand.png){ width="420" }

*Reading the figure:* the top two transistors (with a small circle) conduct when their input is **0**, and they stand **side by side** (in parallel) between the supply and the output: either one can pull Y up to 1. The bottom two conduct when their input is **1**, and they stand **one after the other** (in series) between the output and 0 V: only both together can pull Y down to 0.

| A | B | Top pair: which conduct? | Bottom pair: a full path to 0 V? | Y |
|:-:|:-:|---|---|:-:|
| 0 | 0 | A and B | no | 1 |
| 0 | 1 | A | no | 1 |
| 1 | 0 | B | no | 1 |
| 1 | 1 | none | yes: both conduct | 0 |

Y is 0 only when A and B are both 1: the NAND rule, (A·B)'.

## Why AND and OR alone can never make a NOT

A NOT must turn a 1 into a 0. Feed an AND gate or an OR gate only 1s and the output is always 1 (1·1 = 1, 1 + 1 = 1); feed them only 0s and the output is always 0. So a circuit of AND and OR gates, however large, gives 1 when every input is 1: it can never give the opposite of its input. NAND and NOR have the "turn it round" built in, the bubble, and so they can make NOT, and from NOT, AND and OR, everything else.

**In one line:** **NAND** is AND turned round and **NOR** is OR turned round; each is a **universal gate**, because NOT, AND and OR, and so every circuit, can be built from it alone.
