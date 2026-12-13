# Online for 5.3: algorithms

*Chapter 5 · section 5.3. The book explains why an algorithm comes before the program, its five characteristics, the ATM algorithm and Euclid's method for the GCD. This page links the ATM algorithm run along every path and Euclid's method for more pairs, and holds, beyond the syllabus, Knuth's list of what every algorithm must have.*

| Online page | What you will find |
|---|---|
| [The ATM algorithm, run by run](explained-atm-algorithm.md) | *Explained:* the 13 steps of the ATM run along every path: the right PIN at once, one wrong PIN, three wrong PINs, an amount more than the balance; the value of the wrong tries after each step |
| [Euclid's GCD](step-by-step-euclid-gcd.md) | *Step by step:* Euclid's method for more pairs (84 and 36, 1071 and 462, 17 and 5, 8 and 8, 12 and 18), each drawn with its tiles, why it works, and the LCM from the GCD |

**Where do people get stuck?** At a jump such as "go back to step 4": the ATM page shows every step that runs, in order, so you can see the jump happen. In Euclid's method, at the swap when the smaller number comes first: the pair 12 and 18 shows it.

## Knuth's list (beyond the syllabus)

*Beyond the syllabus.* The computer scientist **Donald Knuth** listed what every algorithm must have. His list and the book's five characteristics (precision, uniqueness, finiteness, input, output) say nearly the same:

| Knuth | What it means | In the book |
|---|---|---|
| Finiteness | It stops after a finite number of steps | Finiteness |
| Definiteness | Every step is exact: only one meaning | Precision |
| Input: zero or more | "Print 1 to 10" needs no input at all | Input |
| Output: one or more | An algorithm that gives nothing back solves nothing | Output |
| Effectiveness | Every step can really be done, by hand if need be: "print tomorrow's Sensex" is exact but impossible | (not in the book's list) |

*Reading the table:* Knuth adds **effectiveness**; the book adds **uniqueness** (the same input always gives the same result). So an algorithm **may have no input**, but it **always has an output**.

## The picture of section 5.3 in full colour

![A student at an ATM: the card in one hand, the PIN typed with the other](../../assets/images/ch05/colour-atm.jpg){ width="560" }

*A student at an ATM: the card in one hand, the PIN typed with the other.*

**In one line:** an **algorithm** is a finite list of exact steps that turns the input into the output; it is written and checked **before** the program.
