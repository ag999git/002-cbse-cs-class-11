# Chapter 16: Python Modules: What possible outputs? (20)

*Chapter 16 · Questions (online). Two marks each, as in the papers. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

For each program, say which outputs are possible, and give the minimum and maximum value of each random variable. A / in an option separates printed lines. Every output was found by running the program for every value its random calls can give, and checked against 400 real runs; the answer lists them.

**Q1.** What possible outputs are expected? (a) `Agra-Pune-Delhi-` (b) `Pune-Delhi-Goa-` (c) `Delhi-Goa-Kochi-` (d) `Goa-` [2] *(E · 16.6)*

```python
import random
cities = ["Agra", "Pune", "Delhi", "Goa", "Kochi"]
s = random.randint(0, 2)
e = random.randint(2, 3)
for i in range(s, e + 1):
    print(cities[i], end="-")
```

**Answer.** (a) and (b) are possible. (c) is impossible: it ends at `"Kochi"`, position 4, so it needs `e` = 4; `e` is at most 3. (d) is impossible: it starts at `"Goa"`, position 3, so it needs `s` = 3; `s` is at most 2. Minimum and maximum: `s`: 0 and 2; `e`: 2 and 3.

*Every output:* `Agra-Pune-Delhi-`; `Agra-Pune-Delhi-Goa-`; `Pune-Delhi-`; `Pune-Delhi-Goa-`; `Delhi-`; `Delhi-Goa-`.

**Q2.** What possible outputs are expected? (a) `Tue Mon` (b) `Mon Tue` (c) `Thu Wed` (d) `Fri Wed` [2] *(E · 16.6)*

```python
import random
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
a = random.randint(1, 3)
b = random.randint(0, 2)
print(days[a], days[b])
```

**Answer.** (a) and (c) are possible. (b) is impossible: the first day is `days[a]`, and `a` is at least 1, so `"Mon"` cannot come first. (d) is impossible: `"Fri"` is position 4; `a` is at most 3. Minimum and maximum: `a`: 1 and 3; `b`: 0 and 2.

*Every output:* `Tue Mon`; `Tue Tue`; `Tue Wed`; `Wed Mon`; `Wed Tue`; `Wed Wed`; `Thu Mon`; `Thu Tue`; `Thu Wed`.

**Q3.** What possible outputs are expected? (a) `6 7` (b) `4 5` (c) `18 19` (d) `20 21` [2] *(M · 16.6)*

```python
import random
n = random.randrange(2, 20, 4)
print(n, n + 1)
```

**Answer.** (a) and (c) are possible. (b) is impossible: `range(2, 20, 4)` is 2, 6, 10, 14, 18: 4 is not one of them. (d) is impossible: 20 is the stop, never given. Minimum and maximum: `n`: 2 and 18.

*Every output:* `2 3`; `6 7`; `10 11`; `14 15`; `18 19`.

**Q4.** What possible outputs are expected? (a) `10 20 30` (b) `20 30` (c) `10 20` (d) `30 40` [2] *(M · 16.6)*

```python
import random
k = random.randint(1, 3)
while k <= 3:
    print(k * 10, end=" ")
    k = k + 1
```

**Answer.** (a) and (b) are possible. (c) is impossible: the loop always goes on up to `k` = 3, so every output ends with 30. (d) is impossible: 40 needs `k` = 4 inside the loop, but the loop stops when `k` is more than 3. Minimum and maximum: `k` (as picked): 1 and 3.

*Every output:* `10 20 30`; `20 30`; `30`.

**Q5.** What possible outputs are expected? (a) `YTH` (b) `PYT` (c) `HO` (d) `THON` [2] *(M · 16.6)*

```python
import random
word = "PYTHON"
a = random.randint(1, 3)
b = random.randint(3, 5)
print(word[a:b])
```

**Answer.** (a) and (c) are possible. (b) is impossible: `"P"` is position 0; `a` is at least 1. (d) is impossible: `"THON"` is `word[2:6]`, which needs `b` = 6; `b` is at most 5. Minimum and maximum: `a`: 1 and 3; `b`: 3 and 5 (with `a` = 3 and `b` = 3 the slice is empty).

*Every output:* `YT`; `YTH`; `YTHO`; `T`; `TH`; `THO`; (only empty lines); `H`; `HO`.

**Q6.** What possible outputs are expected? (a) `2 4` (b) `1 1` (c) `5 25` (d) `6 36` [2] *(M · 16.6)*

```python
import random
x = int(random.random() * 4) + 2
print(x, x * x)
```

**Answer.** (a) and (c) are possible. (b) is impossible: `int(random() * 4)` is at least 0, so `x` is at least 2. (d) is impossible: `random() * 4` is less than 4, so `x` is at most 3 + 2 = 5. Minimum and maximum: `x`: 2 and 5.

*Every output:* `2 4`; `3 9`; `4 16`; `5 25`.

**Q7.** What possible outputs are expected? (a) `121` (b) `212` (c) `123` (d) `22` [2] *(E · 16.6)*

```python
import random
for i in range(3):
    print(random.randint(1, 2), end="")
```

**Answer.** (a) and (b) are possible. (c) is impossible: each digit is `randint(1, 2)`: 3 is impossible. (d) is impossible: the loop always prints three digits. Minimum and maximum: each digit: 1 and 2.

*Every output:* `111`; `112`; `121`; `122`; `211`; `212`; `221`; `222`.

**Q8.** What possible outputs are expected? (a) `35 62` (b) `48 62` (c) `62 90` (d) `77 90` [2] *(M · 16.6)*

```python
import random
marks = [35, 48, 62, 77, 90]
p = random.randint(1, 3)
print(marks[p - 1], marks[p + 1])
```

**Answer.** (a) and (c) are possible. (b) is impossible: the two marks are two places apart in the list (positions `p − 1` and `p + 1`); 48 and 62 are neighbours. (d) is impossible: 77 and 90 are neighbours too. Minimum and maximum: `p`: 1 and 3.

*Every output:* `35 62`; `48 77`; `62 90`.

**Q9.** What possible outputs are expected? (a) `*` (b) `* / ** / ***` (c) `**` (d) `* / ** / *** / ****` [2] *(E · 16.6)*

```python
import random
n = random.randint(1, 3)
for i in range(1, n + 1):
    print("*" * i)
```

**Answer.** (a) and (b) are possible. (c) is impossible: the first line always has one star. (d) is impossible: four lines need `n` = 4; `n` is at most 3. Minimum and maximum: `n`: 1 and 3. (A / in an option separates the lines.)

*Every output:* `*`; `* / **`; `* / ** / ***`.

**Q10.** What possible outputs are expected? (a) `RED` (b) `PINK` (c) `BLUE` (d) `red` [2] *(E · 16.6)*

```python
import random
colours = ["red", "green", "blue", "pink"]
c = random.randrange(3)
print(colours[c].upper())
```

**Answer.** (a) and (c) are possible. (b) is impossible: `randrange(3)` is 0 to 2; `"pink"` is position 3. (d) is impossible: `upper()` prints capitals. Minimum and maximum: `c`: 0 and 2.

*Every output:* `RED`; `GREEN`; `BLUE`.

**Q11.** What possible outputs are expected? (a) `Leh:Munnar:` (b) `Leh:Munnar:Ooty:Shimla:` (c) `Ooty:Munnar:Leh:` (d) `Leh:` [2] *(H · 16.6)*

```python
import random
places = ["Shimla", "Ooty", "Munnar", "Leh"]
v = random.randint(0, 3)
for i in range(3, v, -1):
    print(places[i], end=":")
```

**Answer.** (a) and (d) are possible. (b) is impossible: `range(3, v, -1)` stops before `v`, and `v` is at least 0, so position 0, `"Shimla"`, is never printed. (c) is impossible: the loop counts down from 3, so `"Leh"` comes first. Minimum and maximum: `v`: 0 and 3 (with 3, nothing is printed).

*Every output:* `Leh:Munnar:Ooty:`; `Leh:Munnar:`; `Leh:`; (nothing printed).

**Q12.** What possible outputs are expected? (a) `2` (b) `7` (c) `1` (d) `6` [2] *(E · 16.6)*

```python
import random
a = random.randint(1, 3)
b = random.randint(1, 3)
print(a + b)
```

**Answer.** (a) and (d) are possible. (b) is impossible: the largest sum is 3 + 3 = 6. (c) is impossible: the smallest sum is 1 + 1 = 2. Minimum and maximum: `a` and `b`: 1 and 3; the sum 2 and 6.

*Every output:* `2`; `3`; `4`; `5`; `6`.

**Q13.** What possible outputs are expected? (a) `1,4,7,` (b) `2,5,8,` (c) `3,6,9,` (d) `1,4,7,10,` [2] *(M · 16.6)*

```python
import random
start = random.randint(1, 2)
for n in range(start, 10, 3):
    print(n, end=",")
```

**Answer.** (a) and (b) are possible. (c) is impossible: it needs `start` = 3; `start` is at most 2. (d) is impossible: 10 is the stop of the range, never printed. Minimum and maximum: `start`: 1 and 2.

*Every output:* `1,4,7,`; `2,5,8,`.

**Q14.** What possible outputs are expected? (a) `NM` (b) `GA` (c) `ONM` (d) `OGA` [2] *(H · 16.6)*

```python
import random
s = "MANGO"
i = random.randint(2, 4)
while i >= 0:
    print(s[i], end="")
    i = i - 2
```

**Answer.** (a) and (b) and (c) are possible. (d) is impossible: `i` goes down by 2, so after `"O"` (position 4) comes position 2, `"N"`, not `"G"`. Minimum and maximum: `i` (as picked): 2 and 4.

*Every output:* `NM`; `GA`; `ONM`.

**Q15.** What possible outputs are expected? (a) `Heads` (b) `Tails` (c) `Heads / Tails` (d) `Edge` [2] *(E · 16.6)*

```python
import random
r = random.random()
if r < 0.5:
    print("Heads")
else:
    print("Tails")
```

**Answer.** (a) and (b) are possible. (c) is impossible: one run prints one line: the `if` and the `else` never both run. (d) is impossible: only the two strings can be printed. Minimum and maximum: `r`: from 0.0 up to, not including, 1.0.

*Every output:* `Heads`; `Tails`.

**Q16.** What possible outputs are expected? (a) `3 2` (b) `5 4` (c) `8 7` (d) `10 9` [2] *(H · 16.6)*

```python
import math, random
x = random.randint(1, 4) * 2.5
print(math.ceil(x), math.floor(x))
```

**Answer.** (a) and (c) are possible. (b) is impossible: `x` = 5.0 is whole: its ceiling and floor are both 5. (d) is impossible: `x` = 10.0 is whole: both are 10. Minimum and maximum: `x`: 2.5 and 10.0.

*Every output:* `3 2`; `5 5`; `8 7`; `10 10`.

**Q17.** What possible outputs are expected? (a) `CSK SRH` (b) `MI KKR` (c) `RCB RCB` (d) `DC CSK` [2] *(M · 16.6)*

```python
import random
teams = ["CSK", "MI", "RCB", "KKR", "SRH", "DC"]
for i in range(2):
    k = random.randrange(0, 6, 2)
    print(teams[k], end=" ")
```

**Answer.** (a) and (c) are possible. (b) is impossible: `k` is 0, 2 or 4: `"MI"` (1) and `"KKR"` (3) are never picked. (d) is impossible: `"DC"` is position 5. Minimum and maximum: each `k`: 0 and 4.

*Every output:* `CSK CSK`; `CSK RCB`; `CSK SRH`; `RCB CSK`; `RCB RCB`; `RCB SRH`; `SRH CSK`; `SRH RCB`; `SRH SRH`.

**Q18.** What possible outputs are expected? (a) `[4, 8]` (b) `[4]` (c) `[4, 8, 15, 16]` (d) `[4, 8, 15, 16, 23]` [2] *(M · 16.6)*

```python
import random
L = [4, 8, 15, 16, 23, 42]
n = random.randint(2, len(L) - 2)
print(L[:n])
```

**Answer.** (a) and (c) are possible. (b) is impossible: it needs `n` = 1; `n` is at least 2. (d) is impossible: it needs `n` = 5; `n` is at most `len(L) - 2`, 4. Minimum and maximum: `n`: 2 and 4.

*Every output:* `[4, 8]`; `[4, 8, 15]`; `[4, 8, 15, 16]`.

**Q19.** What possible outputs are expected? (a) `MM` (b) `LL` (c) `S` (d) `SSS` [2] *(M · 16.6)*

```python
import random
size = {1: "S", 2: "M", 3: "L"}
k = random.randint(1, 3)
print(size[k] * k)
```

**Answer.** (a) and (c) are possible. (b) is impossible: `"L"` is the value of key 3, so it is printed 3 times. (d) is impossible: `"S"` is the value of key 1: printed once. Minimum and maximum: `k`: 1 and 3.

*Every output:* `S`; `MM`; `LLL`.

**Q20.** What possible outputs are expected? (a) `4` (b) `4.0` (c) `3.6666666666666665` (d) `5` [2] *(H · 16.6)*

```python
import random, statistics
a = random.randint(1, 2)
b = random.randint(3, 4)
print(statistics.mean([a, b, 6]))
```

**Answer.** (a) and (c) are possible. (b) is impossible: a whole mean of ints is printed as an int, 4. (d) is impossible: the largest total is 2 + 4 + 6 = 12, a mean of 4. Minimum and maximum: `a`: 1 and 2; `b`: 3 and 4.

*Every output:* `3.3333333333333335`; `3.6666666666666665`; `4`.

