# Revise: Exam Bytes of Chapter 5

*Chapter 5 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 18 of them: the 17 printed in the book, with their sections, and 1 more that is online only (the book had no room for it on the page).*

## Section 5.2: Input is the data, not the device

**Input is the data, not the device:** in an algorithm, the input is the marks or the PIN, not the keyboard; the output is the result, not the screen.

## Section 5.3: Finite means it stops

**Finite means it stops:** an algorithm may have many steps, but every path must reach Stop; "keep asking for the PIN" with no limit is not an algorithm.

## Section 5.5: Arrows with heads

**Arrows with heads:** an arrow without a head does not show which box comes next; draw a head on every flow line.

## Section 5.5: Counted or conditional loop

If the number of rounds is known before the loop starts (n terms), it is counted; if it stops on a value typed in (until 0), it is conditional.

## Section 5.5: Check before dividing

**Check before dividing:** before dividing by a count, test that it is not 0 (the trap of W7).

## Section 5.5: Euclid in one rule

**Euclid in one rule:** divide the larger number by the smaller, then each divisor by its remainder, until the remainder is 0; the last divisor is the GCD.

## Section 5.5: Oval or rounded rectangle

**Oval or rounded rectangle:** both are accepted for Start and Stop; draw the same shape in both places.

## Section 5.5: Three blocks, other names

**Three blocks, other names:** sequence (sequential), selection (selective, decision, branching), repetition (iterative, loop).

## Section 5.5: Input, process, output first

**Input, process, output first:** name what goes in, the work to be done and what comes out; the steps then follow from these three.

## Section 5.5: Even or odd

**Even or odd:** a number is even when the remainder after dividing it by 2 is 0; in Python this is `n % 2 == 0` (Chapter 8).

## Section 5.5: One exit or two

**One exit or two:** a rectangle or a parallelogram has exactly one way out; a diamond has exactly two, Yes and No.

## Section 5.5: Walk-through or trace table

**Walk-through or trace table:** a walk-through lists every step as it runs; a trace table (section 5.7) keeps only the values, one row for each round.

## Section 5.5: GCD × LCM = the product

**GCD × LCM = the product:** for any two numbers, GCD × LCM = a × b; for 30 and 21, 3 × 210 = 630.

## Section 5.5: Remainder, not quotient

Euclid's method keeps the remainder of each division; the quotient is never used.

## Section 5.6: Keywords in capitals, the rest in plain words

In `INPUT marks` and `IF marks ≥ 33 THEN PRINT "Pass"` the capitals show each step at a glance; the examiner looks for them.

## End of the chapter: Loop or decision? Follow the arrows

If a path from a diamond goes back up to an earlier box, the diamond controls a loop; if both paths go on down and meet later, it is a decision (IF … ELSE).

## Questions: Say what each name holds

"Input n (the number of terms)" or "total = 0 (the sum so far)" shows the examiner your plan, and costs only a few words.

## Online only (not in the printed book)

### Questions: Answer in the form asked

"Write an algorithm" wants numbered steps in simple English; "write pseudocode" wants keywords (INPUT, IF … THEN … ELSE); "draw a flowchart" wants boxes. One form in place of another can lose marks.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
