# Online for 5.4: flowcharts: symbols, rules and the three building blocks

*Chapter 5 · section 5.4. The book explains the flowchart symbols, the rules, and sequence, selection and repetition. This page links more flowchart symbols that a few older papers ask, and holds, beyond the syllabus, why the ATM allows only three PIN tries and how it pays an amount in the fewest notes.*

| Online page | What you will find |
|---|---|
| [More flowchart symbols](sometimes-asked-more-symbols.md) | *Sometimes asked:* the document, predefined process, off-page connector and other symbols, with where each is used |

**When to scan:** when a paper shows a symbol that is not in the symbols table of section 5.4.

## Why only three PIN tries? (beyond the syllabus)

*Beyond the syllabus.* A 4-digit PIN has 10 × 10 × 10 × 10 = **10,000** possible values, from 0000 to 9999. A thief who could try one PIN a second would try them all in 10,000 seconds, about **2 hours 46 minutes**: trying every value is called **brute force**. With only three tries, the chance of guessing is 3 in 10,000, and then the card is blocked. The limit of three is a **repetition with a count**, the PIN loop of the ATM flowchart: it is part of the algorithm.

## The fewest notes for an amount (beyond the syllabus)

*Beyond the syllabus.* The machine holds only ₹500, ₹200 and ₹100 notes, so it can pay only a multiple of ₹100 (₹250 cannot be made): that is why the ATM algorithm checks the amount. To use the fewest notes, it takes **as many of the largest note as fit**, then the next, then the next:

| Amount | ₹500 | ₹200 | ₹100 | Notes |
|:-:|:-:|:-:|:-:|:-:|
| ₹100 | 0 | 0 | 1 | 1 |
| ₹300 | 0 | 1 | 1 | 2 |
| ₹400 | 0 | 2 | 0 | 2 |
| ₹900 | 1 | 2 | 0 | 3 |
| ₹1,600 | 3 | 0 | 1 | 4 |
| ₹2,800 | 5 | 1 | 1 | 7 |
| ₹4,700 | 9 | 1 | 0 | 10 |

*Reading the table:* ₹2,800 = five ₹500 + one ₹200 + one ₹100, **7 notes**. Every row was checked against every other way of making the amount: none uses fewer notes. With these three notes, "largest first" always gives the fewest; with other notes it may not (₹600 from ₹500, ₹300 and ₹100 notes is two ₹300 notes, not ₹500 + ₹100).

## The picture of section 5.4 in full colour

![A student at an ATM: the card in one hand, the PIN typed with the other](../../assets/images/ch05/colour-atm.jpg){ width="560" }

*A student at an ATM: the card in one hand, the PIN typed with the other.*

**In one line:** every flowchart is built from three blocks: **sequence** (do in order), **selection** (choose) and **repetition** (repeat); one Start, one Stop, and Yes and No on every diamond.
