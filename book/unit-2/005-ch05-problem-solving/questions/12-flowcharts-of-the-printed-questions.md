# Practice: the flowcharts of the printed questions

*Chapter 5 · Practice. The book prints questions Q22 and Q24 to Q34 (most of them NCERT's exercises) with their answers in words and says "the flowchart of every algorithm below, with its walk-through, is on the online question pages". Here they are. Every flowchart was run on many inputs and compared with a separate check; every number of the printed answers was checked against it.*

*Every number on this page was computed by a program (`tools/ch05_exercises.py`, `tools/ch05_sections.py`) and checked.*

| Question | Algorithm | Pattern |
|:-:|---|---|
| Q22 | [Divide the first number by the second](#q22-divide) | one choice |
| Q24 | [The bill, and the bill with 5% GST](#q24-bill-gst) | sequence |
| Q25 | [The aggregate and the percentage of three subjects](#q25-aggregate) | sequence |
| Q26 | [Child, Teenager or Adult](#q26-age) | choices in a ladder |
| Q27 | [Accept only whole numbers from 1 to 100 (the improved algorithm)](#q27-accept) | one choice |
| Q28 | [GREEN, BLUE, ORANGE or ALL COLOURS ARE BEAUTIFUL](#q28-colours) | choices in a ladder |
| Q29 | [The largest and the smallest of four numbers](#q29-four-numbers) | choices in a row |
| Q30 | [Single Digit, Double Digit or Big (the corrected algorithm)](#q30-digits) | choices in a ladder |
| Q31 | [Collect ₹200 from your family](#q31-gifts) | loop until a total |
| Q32 | [The light bulb that does not glow](#q32-bulb) | choices, with actions |
| Q33 | [The monthly water bill](#q33-water-bill) | choices in a ladder |
| Q34 | [Going to school, with the choices of a real morning](#q34-school) | choices, with actions |

*Question Q23 (a loop that runs a fixed number of times) is answered in the book with its pseudocode; the same kind of counted loop is drawn in worked examples W9 and W10.*

## Q22. Divide the first number by the second { #q22-divide }

*The question:* Write pseudocode that reads two numbers, divides the first by the second and displays the quotient.

![Flowchart of question Q22](../../../assets/images/ch05/c05-ex-q22-divide.png){ width="395" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT a, b
 3  IF b = 0 THEN
 4      PRINT 'Cannot divide by 0'
    ELSE
 5      COMPUTE q = a / b
 6      PRINT q
    END IF
```

</div>
<div markdown>

**Python**

```python
a = int(input())
b = int(input())
if b == 0:
    print('Cannot divide by 0')
else:
    q = a / b
    print(q)
```

</div>
</div>

**Walk-through for the input 17, 4**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT a, b` | a = 17, b = 4 |
| 3 | `IF b = 0 THEN` | 4 = 0? No |
| 5 | `COMPUTE q = a / b` | 17 / 4 = 4.25 |
| 6 | `PRINT q` | prints 4.25 |
| 7 | `STOP` | end |

**Output:** 4.25


**Walk-through for the input 5, 0**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT a, b` | a = 5, b = 0 |
| 3 | `IF b = 0 THEN` | 0 = 0? Yes |
| 4 | `PRINT 'Cannot divide by 0'` | prints Cannot divide by 0 |
| 7 | `STOP` | end |

**Output:** Cannot divide by 0

*Note:* The IF comes first because division by 0 has no answer: 0 is the boundary value of the divisor.

*Tested on 5 inputs: the flowchart gave the expected answer every time.*

## Q24. The bill, and the bill with 5% GST { #q24-bill-gst }

*The question:* Write pseudocode that reads the price and the quantity of an item, and prints the bill and the bill with 5% GST added.

![Flowchart of question Q24](../../../assets/images/ch05/c05-ex-q24-bill-gst.png){ width="199" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT price, quantity
 3  COMPUTE bill = price × quantity
 4  COMPUTE gst_bill = bill + bill × 5 / 100
 5  PRINT bill
 6  PRINT gst_bill
```

</div>
<div markdown>

**Python**

```python
price = int(input())
quantity = int(input())
bill = price * quantity
gst_bill = bill + bill * 5 / 100
print(bill)
print(gst_bill)
```

</div>
</div>

**Walk-through for the input 120, 3**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT price, quantity` | price = 120, quantity = 3 |
| 3 | `COMPUTE bill = price × quantity` | bill = 360 |
| 4 | `COMPUTE gst_bill = bill + bill × 5 / 100` | gst_bill = 378.0 |
| 5 | `PRINT bill` | prints 360 |
| 6 | `PRINT gst_bill` | prints 378.0 |
| 7 | `STOP` | end |

**Output:** 360 / 378.0

*Note:* Python writes the bill with GST as 378.0, because dividing by 100 gives a decimal number; on paper it is ₹378.

*Tested on 4 inputs: the flowchart gave the expected answer every time.*

## Q25. The aggregate and the percentage of three subjects { #q25-aggregate }

*The question:* Write pseudocode that reads the marks (out of 100) in Computer Science, Mathematics and Physics, and works out the aggregate and the percentage.

![Flowchart of question Q25](../../../assets/images/ch05/c05-ex-q25-aggregate.png){ width="201" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT cs, maths, physics
 3  COMPUTE aggregate = cs + maths + physics
 4  COMPUTE percentage = aggregate / 300 × 100
 5  PRINT aggregate
 6  PRINT percentage
```

</div>
<div markdown>

**Python**

```python
cs = int(input())
maths = int(input())
physics = int(input())
aggregate = cs + maths + physics
percentage = aggregate / 300 * 100
print(aggregate)
print(percentage)
```

</div>
</div>

**Walk-through for the input 84, 75, 90**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT cs, maths, physics` | cs = 84, maths = 75, physics = 90 |
| 3 | `COMPUTE aggregate = cs + maths + physics` | aggregate = 249 |
| 4 | `COMPUTE percentage = aggregate / 300 × 100` | percentage = 83.0 |
| 5 | `PRINT aggregate` | prints 249 |
| 6 | `PRINT percentage` | prints 83.0 |
| 7 | `STOP` | end |

**Output:** 249 / 83.0

*Note:* Out of 300, because there are three subjects of 100 marks each.

*Tested on 4 inputs: the flowchart gave the expected answer every time.*

## Q26. Child, Teenager or Adult { #q26-age }

*The question:* Write pseudocode that prints "Child" for an age below 13, "Teenager" for 13 to 19 and "Adult" for 20 or more.

![Flowchart of question Q26](../../../assets/images/ch05/c05-ex-q26-age.png){ width="589" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT age
 3  IF age < 13 THEN
 4      PRINT 'Child'
    ELSE
 5      IF age < 20 THEN
 6          PRINT 'Teenager'
        ELSE
 7          PRINT 'Adult'
        END IF
    END IF
```

</div>
<div markdown>

**Python**

```python
age = int(input())
if age < 13:
    print('Child')
else:
    if age < 20:
        print('Teenager')
    else:
        print('Adult')
```

</div>
</div>

**Walk-through for the input 12**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT age` | age = 12 |
| 3 | `IF age < 13 THEN` | 12 < 13? Yes |
| 4 | `PRINT 'Child'` | prints Child |
| 8 | `STOP` | end |

**Output:** Child


**Walk-through for the input 13**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT age` | age = 13 |
| 3 | `IF age < 13 THEN` | 13 < 13? No |
| 5 | `IF age < 20 THEN` | 13 < 20? Yes |
| 6 | `PRINT 'Teenager'` | prints Teenager |
| 8 | `STOP` | end |

**Output:** Teenager


**Walk-through for the input 20**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT age` | age = 20 |
| 3 | `IF age < 13 THEN` | 20 < 13? No |
| 5 | `IF age < 20 THEN` | 20 < 20? No |
| 7 | `PRINT 'Adult'` | prints Adult |
| 8 | `STOP` | end |

**Output:** Adult

*Note:* The second question is only "age < 20?": the flowchart reaches it only when the age is not below 13.

*Tested on 40 inputs: the flowchart gave the expected answer every time.*

## Q27. Accept only whole numbers from 1 to 100 (the improved algorithm) { #q27-accept }

*The question:* An algorithm should accept only whole numbers from 1 to 100: INPUT n; IF (0 ≤ n) AND (n ≤ 100) THEN ACCEPT ELSE REJECT. Improve it.

![Flowchart of question Q27](../../../assets/images/ch05/c05-ex-q27-accept.png){ width="395" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT n
 3  IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN
 4      PRINT 'ACCEPT'
    ELSE
 5      PRINT 'REJECT'
    END IF
```

</div>
<div markdown>

**Python**

```python
n = float(input())
if n == int(n) and 1 <= n and n <= 100:
    print('ACCEPT')
else:
    print('REJECT')
```

</div>
</div>

**Walk-through for the input 0**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 0 |
| 3 | `IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN` | 0 whole AND 1 ≤ 0 AND 0 ≤ 100? No |
| 5 | `PRINT 'REJECT'` | prints REJECT |
| 6 | `STOP` | end |

**Output:** REJECT


**Walk-through for the input 1**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 1 |
| 3 | `IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN` | 1 whole AND 1 ≤ 1 AND 1 ≤ 100? Yes |
| 4 | `PRINT 'ACCEPT'` | prints ACCEPT |
| 6 | `STOP` | end |

**Output:** ACCEPT


**Walk-through for the input 100**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 100 |
| 3 | `IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN` | 100 whole AND 1 ≤ 100 AND 100 ≤ 100? Yes |
| 4 | `PRINT 'ACCEPT'` | prints ACCEPT |
| 6 | `STOP` | end |

**Output:** ACCEPT


**Walk-through for the input 101**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 101 |
| 3 | `IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN` | 101 whole AND 1 ≤ 101 AND 101 ≤ 100? No |
| 5 | `PRINT 'REJECT'` | prints REJECT |
| 6 | `STOP` | end |

**Output:** REJECT


**Walk-through for the input 5.5**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 5.5 |
| 3 | `IF n = int(n) AND 1 ≤ n AND n ≤ 100 THEN` | 5.5 whole AND 1 ≤ 5.5 AND 5.5 ≤ 100? No |
| 5 | `PRINT 'REJECT'` | prints REJECT |
| 6 | `STOP` | end |

**Output:** REJECT

*Note:* The old algorithm accepted 0 and 5.5. The boundary values 0, 1, 100 and 101, and one fraction, show the fault.

*Tested on 8 inputs: the flowchart gave the expected answer every time.*

## Q28. GREEN, BLUE, ORANGE or ALL COLOURS ARE BEAUTIFUL { #q28-colours }

*The question:* Write an algorithm that reads a number and writes GREEN if it is from 5 up to 15 (15 not included), BLUE from 15 up to 25, ORANGE from 25 up to 35, and otherwise ALL COLOURS ARE BEAUTIFUL.

![Flowchart of question Q28](../../../assets/images/ch05/c05-ex-q28-colours.png){ width="640" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT n
 3  IF 5 ≤ n AND n < 15 THEN
 4      PRINT 'GREEN'
    ELSE
 5      IF 15 ≤ n AND n < 25 THEN
 6          PRINT 'BLUE'
        ELSE
 7          IF 25 ≤ n AND n < 35 THEN
 8              PRINT 'ORANGE'
            ELSE
 9              PRINT 'ALL COLOURS ARE BEAUTIFUL'
            END IF
        END IF
    END IF
```

</div>
<div markdown>

**Python**

```python
n = int(input())
if 5 <= n and n < 15:
    print('GREEN')
else:
    if 15 <= n and n < 25:
        print('BLUE')
    else:
        if 25 <= n and n < 35:
            print('ORANGE')
        else:
            print('ALL COLOURS ARE BEAUTIFUL')
```

</div>
</div>

**Walk-through for the input 10**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 10 |
| 3 | `IF 5 ≤ n AND n < 15 THEN` | 5 ≤ 10 AND 10 < 15? Yes |
| 4 | `PRINT 'GREEN'` | prints GREEN |
| 10 | `STOP` | end |

**Output:** GREEN


**Walk-through for the input 15**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 15 |
| 3 | `IF 5 ≤ n AND n < 15 THEN` | 5 ≤ 15 AND 15 < 15? No |
| 5 | `IF 15 ≤ n AND n < 25 THEN` | 15 ≤ 15 AND 15 < 25? Yes |
| 6 | `PRINT 'BLUE'` | prints BLUE |
| 10 | `STOP` | end |

**Output:** BLUE


**Walk-through for the input 25**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 25 |
| 3 | `IF 5 ≤ n AND n < 15 THEN` | 5 ≤ 25 AND 25 < 15? No |
| 5 | `IF 15 ≤ n AND n < 25 THEN` | 15 ≤ 25 AND 25 < 25? No |
| 7 | `IF 25 ≤ n AND n < 35 THEN` | 25 ≤ 25 AND 25 < 35? Yes |
| 8 | `PRINT 'ORANGE'` | prints ORANGE |
| 10 | `STOP` | end |

**Output:** ORANGE


**Walk-through for the input 35**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 35 |
| 3 | `IF 5 ≤ n AND n < 15 THEN` | 5 ≤ 35 AND 35 < 15? No |
| 5 | `IF 15 ≤ n AND n < 25 THEN` | 15 ≤ 35 AND 35 < 25? No |
| 7 | `IF 25 ≤ n AND n < 35 THEN` | 25 ≤ 35 AND 35 < 35? No |
| 9 | `PRINT 'ALL COLOURS ARE BEAUTIFUL'` | prints ALL COLOURS ARE BEAUTIFUL |
| 10 | `STOP` | end |

**Output:** ALL COLOURS ARE BEAUTIFUL

*Note:* 15 is BLUE, not GREEN, and 35 belongs to no colour range: every number falls in exactly one range.

*Tested on 45 inputs: the flowchart gave the expected answer every time.*

## Q29. The largest and the smallest of four numbers { #q29-four-numbers }

*The question:* Write an algorithm that reads four numbers and prints the largest and the smallest of them.

![Flowchart of question Q29](../../../assets/images/ch05/c05-ex-q29-four-numbers.png){ width="225" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT a, b, c, d
 3  COMPUTE large = a, COMPUTE small = a
 4  IF b > large THEN
 5      COMPUTE large = b
    END IF
 6  IF b < small THEN
 7      COMPUTE small = b
    END IF
 8  IF c > large THEN
 9      COMPUTE large = c
    END IF
10  IF c < small THEN
11      COMPUTE small = c
    END IF
12  IF d > large THEN
13      COMPUTE large = d
    END IF
14  IF d < small THEN
15      COMPUTE small = d
    END IF
16  PRINT large
17  PRINT small
```

</div>
<div markdown>

**Python**

```python
a = int(input())
b = int(input())
c = int(input())
d = int(input())
large = a
small = a
if b > large:
    large = b
if b < small:
    small = b
if c > large:
    large = c
if c < small:
    small = c
if d > large:
    large = d
if d < small:
    small = d
print(large)
print(small)
```

</div>
</div>

**Walk-through for the input 7, 3, 9, 3**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT a, b, c, d` | a = 7, b = 3, c = 9, d = 3 |
| 3 | `COMPUTE large = a, COMPUTE small = a` | large = 7, small = 7 |
| 4 | `IF b > large THEN` | 3 > 7? No |
| 6 | `IF b < small THEN` | 3 < 7? Yes |
| 7 | `COMPUTE small = b` | small = 3 |
| 8 | `IF c > large THEN` | 9 > 7? Yes |
| 9 | `COMPUTE large = c` | large = 9 |
| 10 | `IF c < small THEN` | 9 < 3? No |
| 12 | `IF d > large THEN` | 3 > 9? No |
| 14 | `IF d < small THEN` | 3 < 3? No |
| 16 | `PRINT large` | prints 9 |
| 17 | `PRINT small` | prints 3 |
| 18 | `STOP` | end |

**Output:** 9 / 3

*Note:* The first number starts as both the largest and the smallest seen so far.

*Tested on 6 inputs: the flowchart gave the expected answer every time.*

## Q30. Single Digit, Double Digit or Big (the corrected algorithm) { #q30-digits }

*The question:* An algorithm should call a number "Single Digit", "Double Digit" or "Big": INPUT n; IF n < 9 THEN "Single Digit"; ELSE IF n < 99 THEN "Double Digit"; ELSE "Big". Verify it for 5, 9, 47, 99, 100 and 200, and correct it.

![Flowchart of question Q30](../../../assets/images/ch05/c05-ex-q30-digits.png){ width="588" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT n
 3  IF n < 10 THEN
 4      PRINT 'Single Digit'
    ELSE
 5      IF n < 100 THEN
 6          PRINT 'Double Digit'
        ELSE
 7          PRINT 'Big'
        END IF
    END IF
```

</div>
<div markdown>

**Python**

```python
n = int(input())
if n < 10:
    print('Single Digit')
else:
    if n < 100:
        print('Double Digit')
    else:
        print('Big')
```

</div>
</div>

**Walk-through for the input 5**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 5 |
| 3 | `IF n < 10 THEN` | 5 < 10? Yes |
| 4 | `PRINT 'Single Digit'` | prints Single Digit |
| 8 | `STOP` | end |

**Output:** Single Digit


**Walk-through for the input 9**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 9 |
| 3 | `IF n < 10 THEN` | 9 < 10? Yes |
| 4 | `PRINT 'Single Digit'` | prints Single Digit |
| 8 | `STOP` | end |

**Output:** Single Digit


**Walk-through for the input 47**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 47 |
| 3 | `IF n < 10 THEN` | 47 < 10? No |
| 5 | `IF n < 100 THEN` | 47 < 100? Yes |
| 6 | `PRINT 'Double Digit'` | prints Double Digit |
| 8 | `STOP` | end |

**Output:** Double Digit


**Walk-through for the input 99**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 99 |
| 3 | `IF n < 10 THEN` | 99 < 10? No |
| 5 | `IF n < 100 THEN` | 99 < 100? Yes |
| 6 | `PRINT 'Double Digit'` | prints Double Digit |
| 8 | `STOP` | end |

**Output:** Double Digit


**Walk-through for the input 100**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 100 |
| 3 | `IF n < 10 THEN` | 100 < 10? No |
| 5 | `IF n < 100 THEN` | 100 < 100? No |
| 7 | `PRINT 'Big'` | prints Big |
| 8 | `STOP` | end |

**Output:** Big


**Walk-through for the input 200**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT n` | n = 200 |
| 3 | `IF n < 10 THEN` | 200 < 10? No |
| 5 | `IF n < 100 THEN` | 200 < 100? No |
| 7 | `PRINT 'Big'` | prints Big |
| 8 | `STOP` | end |

**Output:** Big

**The old algorithm, dry run** (as in the book): IF n < 9 … ELSE IF n < 99 …

| n | The old algorithm prints | Right? |
|:-:|---|---|
| 5 | Single Digit | yes |
| 9 | Double Digit | **no** |
| 47 | Double Digit | yes |
| 99 | Big | **no** |
| 100 | Big | yes |
| 200 | Big | yes |

*Note:* The old tests "n < 9" and "n < 99" were wrong for 9 and 99; "n < 10" and "n < 100" are right for all six.

*Tested on 250 inputs: the flowchart gave the expected answer every time.*

## Q31. Collect ₹200 from your family { #q31-gifts }

*The question:* You need ₹200 and collect it from your parents, uncles, aunts and grandparents, each of whom gives ₹10, ₹20 or ₹50, until the total reaches ₹200. Write the algorithm.

![Flowchart of question Q31](../../../assets/images/ch05/c05-ex-q31-gifts.png){ width="247" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  SET total = 0
 3  WHILE total < 200
 4      INPUT gift
 5      COMPUTE total = total + gift
    END WHILE
 6  PRINT total
```

</div>
<div markdown>

**Python**

```python
total = 0
while total < 200:
    gift = int(input())
    total = total + gift
print(total)
```

</div>
</div>

**Walk-through for the input 50, 20, 10, 50, 50, 20**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `SET total = 0` | total = 0 |
| 3 | `WHILE total < 200` | 0 < 200? Yes |
| 4 | `INPUT gift` | gift = 50 |
| 5 | `COMPUTE total = total + gift` | total = 50 |
| 3 | `WHILE total < 200` | 50 < 200? Yes |
| 4 | `INPUT gift` | gift = 20 |
| 5 | `COMPUTE total = total + gift` | total = 70 |
| … | `…` | rounds 3–5 |
| 3 | `WHILE total < 200` | 180 < 200? Yes |
| 4 | `INPUT gift` | gift = 20 |
| 5 | `COMPUTE total = total + gift` | total = 200 |
| 3 | `WHILE total < 200` | 200 < 200? No |
| 6 | `PRINT total` | prints 200 |
| 7 | `STOP` | end |

**Output:** 200

*Note:* The loop asks "total < 200?", the same as stopping at "total ≥ 200". A last gift may take the total past 200 (180 + 50 = 230), so the test must not be "total = 200".

*Tested on 5 inputs: the flowchart gave the expected answer every time.*

## Q32. The light bulb that does not glow { #q32-bulb }

*The question:* A light bulb does not glow. If it is not switched on, switch it on; if it still does not glow, or was on already, check whether it is burnt out; replace a burnt-out bulb, otherwise call an electrician.

![Flowchart of question Q32](../../../assets/images/ch05/c05-ex-q32-bulb.png){ width="430" }

**Pseudocode**

```text
 2  INPUT on
 3  IF on = 'Yes' THEN
 4      SET now = No
    ELSE
 5      SWITCH IT ON
 6      INPUT now
    END IF
 7  IF now = 'No' THEN
 8      INPUT burnt
 9      IF burnt = 'Yes' THEN
10          REPLACE THE BULB
        ELSE
11          CALL AN ELECTRICIAN
        END IF
    END IF
```

**Walk-through for the answers No, Yes**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT on` | on = No |
| 3 | `IF on = 'Yes' THEN` | Is the bulb switched No? No |
| 5 | `SWITCH IT ON` | act = Switch it on |
| 6 | `INPUT now` | now = Yes |
| 7 | `IF now = 'No' THEN` | Is it still dark? No |
| 12 | `STOP` | end |

**What is done:** Switch it on.


**Walk-through for the answers Yes, Yes**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT on` | on = Yes |
| 3 | `IF on = 'Yes' THEN` | Is the bulb switched Yes? Yes |
| 4 | `SET now = No` | now = No |
| 7 | `IF now = 'No' THEN` | Is it still dark? Yes |
| 8 | `INPUT burnt` | burnt = Yes |
| 9 | `IF burnt = 'Yes' THEN` | Is it Yes out? Yes |
| 10 | `REPLACE THE BULB` | act = Replace the bulb |
| 12 | `STOP` | end |

**What is done:** Replace the bulb.


**Walk-through for the answers No, No, No**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT on` | on = No |
| 3 | `IF on = 'Yes' THEN` | Is the bulb switched No? No |
| 5 | `SWITCH IT ON` | act = Switch it on |
| 6 | `INPUT now` | now = No |
| 7 | `IF now = 'No' THEN` | Is it still dark? Yes |
| 8 | `INPUT burnt` | burnt = No |
| 9 | `IF burnt = 'Yes' THEN` | Is it No out? No |
| 11 | `CALL AN ELECTRICIAN` | act = Call an electrician |
| 12 | `STOP` | end |

**What is done:** Switch it on; Call an electrician.

*Note:* The printed answer has three questions (switched on? glowing now? burnt out?). A flowchart drawn as blocks needs one more box: when the switch was already on, the bulb still does not glow, so both roads meet at "Is it still dark?". The "Look" boxes are where you look at the bulb: the input of this algorithm. Actions are rectangles; the questions are diamonds.

*Tested on 5 inputs: the flowchart gave the expected answer every time.*

## Q33. The monthly water bill { #q33-water-bill }

*The question:* Write an algorithm for the monthly water bill: the first 100 units at ₹5 a unit, the next 150 units at ₹10 a unit, and every unit above 250 at ₹20 a unit, plus a meter charge of ₹75.

![Flowchart of question Q33](../../../assets/images/ch05/c05-ex-q33-water-bill.png){ width="593" }

<div class="grid2" markdown>
<div markdown>

**Pseudocode**

```text
 2  INPUT units
 3  IF units ≤ 100 THEN
 4      COMPUTE charge = units × 5
    ELSE
 5      IF units ≤ 250 THEN
 6          COMPUTE charge = 100 × 5 + (units - 100) × 10
        ELSE
 7          COMPUTE charge = 100 × 5 + 150 × 10 + (units - 250) × 20
        END IF
    END IF
 8  COMPUTE bill = charge + 75
 9  PRINT bill
```

</div>
<div markdown>

**Python**

```python
units = int(input())
if units <= 100:
    charge = units * 5
else:
    if units <= 250:
        charge = 100 * 5 + (units - 100) * 10
    else:
        charge = 100 * 5 + 150 * 10 + (units - 250) * 20
bill = charge + 75
print(bill)
```

</div>
</div>

**Walk-through for the input 80**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT units` | units = 80 |
| 3 | `IF units ≤ 100 THEN` | 80 ≤ 100? Yes |
| 4 | `COMPUTE charge = units × 5` | 80 × 5 = 400 |
| 8 | `COMPUTE bill = charge + 75` | 400 + 75 = 475 |
| 9 | `PRINT bill` | prints 475 |
| 10 | `STOP` | end |

**Output:** 475


**Walk-through for the input 200**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT units` | units = 200 |
| 3 | `IF units ≤ 100 THEN` | 200 ≤ 100? No |
| 5 | `IF units ≤ 250 THEN` | 200 ≤ 250? Yes |
| 6 | `COMPUTE charge = 100 × 5 + (units - 100) × 10` | charge = 1500 |
| 8 | `COMPUTE bill = charge + 75` | 1500 + 75 = 1575 |
| 9 | `PRINT bill` | prints 1575 |
| 10 | `STOP` | end |

**Output:** 1575


**Walk-through for the input 300**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `INPUT units` | units = 300 |
| 3 | `IF units ≤ 100 THEN` | 300 ≤ 100? No |
| 5 | `IF units ≤ 250 THEN` | 300 ≤ 250? No |
| 7 | `COMPUTE charge = 100 × 5 + 150 × 10 + (units - 250) × 20` | charge = 3000 |
| 8 | `COMPUTE bill = charge + 75` | 3000 + 75 = 3075 |
| 9 | `PRINT bill` | prints 3075 |
| 10 | `STOP` | end |

**Output:** 3075

*Note:* 500 = 100 × 5 (the whole first slab) and 2000 = 100 × 5 + 150 × 10 (the first two slabs). Check the boundary values: 100 units give 575 and 250 units give 2,075.

*Tested on 10 inputs: the flowchart gave the expected answer every time.*

## Q34. Going to school, with the choices of a real morning { #q34-school }

*The question:* An algorithm for going to school: wake up; get ready; take the lunch box; take the bus; get off the bus; reach school. Improve it to include other options.

![Flowchart of question Q34](../../../assets/images/ch05/c05-ex-q34-school.png){ width="597" }

**Pseudocode**

```text
 2  WAKE UP
 3  INPUT holiday
 4  IF holiday = 'Yes' THEN
 5      STAY AT HOME
    ELSE
 6      GET READY, TAKE THE LUNCH BOX
 7      INPUT rain
 8      IF rain = 'Yes' THEN
 9          TAKE AN UMBRELLA
        END IF
10      INPUT bus
11      IF bus = 'Yes' THEN
12          TAKE THE BUS
        ELSE
13          ASK A PARENT TO DROP YOU
        END IF
14      REACH SCHOOL
    END IF
```

**Walk-through for the answers No, Yes, No**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `WAKE UP` | act = Wake up |
| 3 | `INPUT holiday` | holiday = No |
| 4 | `IF holiday = 'Yes' THEN` | Is it a No? No |
| 6 | `GET READY, TAKE THE LUNCH BOX` | act = Get ready, take the lunch box |
| 7 | `INPUT rain` | rain = Yes |
| 8 | `IF rain = 'Yes' THEN` | Is it raining? Yes |
| 9 | `TAKE AN UMBRELLA` | act = Take an umbrella |
| 10 | `INPUT bus` | bus = No |
| 11 | `IF bus = 'Yes' THEN` | Is the No at the stop? No |
| 13 | `ASK A PARENT TO DROP YOU` | act = Ask a parent to drop you |
| 14 | `REACH SCHOOL` | act = Reach school |
| 15 | `STOP` | end |

**What is done:** Wake up; Get ready, take the lunch box; Take an umbrella; Ask a parent to drop you; Reach school.


**Walk-through for the answers Yes**

| Step | Pseudocode | What happens |
|:-:|---|---|
| 1 | `START` | begin |
| 2 | `WAKE UP` | act = Wake up |
| 3 | `INPUT holiday` | holiday = Yes |
| 4 | `IF holiday = 'Yes' THEN` | Is it a Yes? Yes |
| 5 | `STAY AT HOME` | act = Stay at home |
| 15 | `STOP` | end |

**What is done:** Wake up; Stay at home.

*Note:* The first algorithm was only a sequence. The improved one has three choices (selection): a holiday, rain, and a missed bus. The "Look" boxes are the inputs: what you see that morning; the actions are rectangles.

*Tested on 5 inputs: the flowchart gave the expected answer every time.*
