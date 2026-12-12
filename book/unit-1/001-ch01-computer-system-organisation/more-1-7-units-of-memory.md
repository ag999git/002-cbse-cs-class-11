# Online for 1.7: units of memory

*Chapter 1 · section 1.7. The book explains bits and bytes, the units from KB to PB, and how to convert between them. This page links the converter, conversions step by step, arranging and comparing sizes, and the challenges; works out how many photos fit on a 64 GB card and, beyond the syllabus, gives the units after PB.*

| Online page | What you will find |
|---|---|
| [Units of memory: converter and self-quiz (opens in Google Colab)](https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/ch01-units-of-memory.ipynb) | Type a size in any unit and see it in every other; a self-quiz with answers |
| [converting units of memory (60 questions)](questions/08-unit-conversions.md) | Conversions, each answer worked out step by step |
| [arranging and comparing sizes (60 questions)](questions/09-arrange-and-compare.md) | Sizes given in different units, arranged and compared |
| [how many files fit (20 questions)](questions/10-how-many-fit.md) | How many photos, songs or films fit on a card, a pen drive or a disk |
| [More practice on units of memory, and 1000 or 1024?](challenge-units-of-memory.md) | 1000 or 1024? Why a disk sold as "1 TB" shows only about 931 GB |

## How many photos fit on a 64 GB card?

A phone photo is about 4 MB. How many fit on a 64 GB memory card?

1. **Make the units the same.** GB is the bigger unit, so multiply: 64 GB = 64 × 1024 MB = **65 536 MB**.
2. **Divide by the size of one photo.** 65 536 ÷ 4 = **16 384 photos**.
3. **Check the answer is a whole number.** Only whole photos fit; here the division comes out exact. If it did not, you would drop the fraction, never round up.

**The card you buy holds a little less.** The maker counts 64 GB as 64 000 000 000 bytes, which is about 61 035 MB counted in 1024s (shown as about 59.6 GB), so about **15 258 photos** fit. In the exam, use 1 GB = 1024 MB, as the book does, unless the question says otherwise. The same reason makes a "1 TB" disk show about 931 GB.

## After PB: EB, ZB, YB

*Beyond the syllabus (in NCERT).* The syllabus asks for the units up to PB; the NCERT textbook goes on to three more, each again 1024 times the one before.

| Unit | Equal to | Power of 2 | Bytes |
|---|---|---|---|
| 1 exabyte (EB) | 1024 PB | 2⁶⁰ bytes | 1 152 921 504 606 846 976 |
| 1 zettabyte (ZB) | 1024 EB | 2⁷⁰ bytes | 1 180 591 620 717 411 303 424 |
| 1 yottabyte (YB) | 1024 ZB | 2⁸⁰ bytes | 1 208 925 819 614 629 174 706 176 |

**Where you meet them.** A 64-bit processor can address 2⁶⁴ bytes = 16 × 2⁶⁰ bytes = **16 EB** (section 1.4 of the book); the data stored by all the world's computers together is counted in zettabytes.

**In one line:** **8 bits = 1 byte**, and every unit from KB to PB is **1024 times** the one before it; big unit → small unit: multiply; small unit → big unit: divide.
