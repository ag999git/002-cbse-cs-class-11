# Online for 16.5: the `random` module

*Chapter 16 · section 16.5. The three functions on more calls, every range checked on 20,000 calls; scaling `random()`; the flowcharts of `draw.py` and `guess.py`, and four more programs, each with a seeded run.*

**See it:** the [Random lab](see-it-random-lab.md) throws a dice 600 times with each of three functions, and draws the counts.

## Which values can each call give?

Each call was made **20,000 times**, and every different value seen was kept. The table lists them: exactly the values the rule of the book predicts, none missing and none extra.

| Call | Every value seen in 20,000 calls | How many |
|---|---|:-:|
| `random.randint(1, 6)` | 1, 2, 3, 4, 5, 6 | 6 |
| `random.randint(0, 1)` | 0, 1 | 2 |
| `random.randint(-3, 3)` | -3, -2, -1, 0, 1, 2, 3 | 7 |
| `random.randrange(6)` | 0, 1, 2, 3, 4, 5 | 6 |
| `random.randrange(1, 7)` | 1, 2, 3, 4, 5, 6 | 6 |
| `random.randrange(0, 101, 10)` | 0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 | 11 |
| `random.randrange(10, 0, -3)` | 1, 4, 7, 10 | 4 |
| `random.randrange(5, 25, 5)` | 5, 10, 15, 20 | 4 |
| `int(random.random() * 6) + 1` | 1, 2, 3, 4, 5, 6 | 6 |
| `random.randint(1, 6) * 2` | 2, 4, 6, 8, 10, 12 | 6 |

`randint(a, b)` gives a to b, both ends included; `randrange()` gives the numbers `range()` would (a step may even be negative: `range(10, 0, -3)` is 10, 7, 4, 1). `int(random.random() * 6) + 1` gives the same values as `randint(1, 6)`, in one more step. `randint(1, 6) * 2` gives only even numbers: a random number can be worked on like any other.

## Scaling `random()`

`random()` gives a float from 0.0 up to, not including, 1.0. Multiplying stretches that range, and adding moves it:

| Expression | Gives a float from | up to, not including |
|---|:-:|:-:|
| `random.random()` | 0.0 | 1.0 |
| `random.random() * 10` | 0.0 | 10.0 |
| `random.random() * (35 - 15) + 15` | 15.0 | 35.0 |
| `random.random() * 6 + 20` | 20.0 | 26.0 |

In 100,000 calls of `random()` (seed 16), the smallest value was 0.000007 and the largest 0.999999; scaled to 15 to 35 they were 15.0001 and 35.0000. The very end of such a range has a surprise, on the [Further study page](beyond-more-about-modules.md#the-end-of-a-scaled-range).

## The flowcharts of this section's programs

The section's two programs, each with the printed run (seed 16).

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, with the same seed.

### The lucky draw and the OTP (16.5, `draw.py`) {#draw}

*In the book: section 16.5.* Choose the order that wins today's lucky draw, one of the orders numbered 1001 to 1600, and make a 6-digit OTP (a number from 100000 to 999999).

![Flowchart of The lucky draw and the OTP (16.5, draw.py): its path in orange](../../assets/images/ch16/c16-web-draw-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  winner = random.randint(1001, 1600)
 3  print("Lucky order:", winner)
 4  otp = random.randint(100000, 999999)
 5  print("Your OTP is", otp)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random winner = random.randint(1001, 1600) | 1: `import random`; 2: `winner = random.randint(1001, 1600)` |
| 3 | Print "Lucky order:", winner | 3: `print("Lucky order:", winner)` |
| 4 | otp = random.randint(100000, 999999) | 4: `otp = random.randint(100000, 999999)` |
| 5 | Print "Your OTP is", otp | 5: `print("Your OTP is", otp)` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
Lucky order: 1371
Your OTP is 592015
```

**Answer.** `randint()` includes both ends, so order 1600 can win and 999999 is a 6-digit OTP. The run shown is the printed one (seed 16).

### Guess the number (16.5, `guess.py`) {#guess}

*In the book: section 16.5.* The app hides a number from 1 to 100. The customer guesses until the guess is right; after each wrong guess the program says "Too high" or "Too low". At the end it prints the number of tries.

![Flowchart of Guess the number (16.5, guess.py): the path of "50", "25", "40", "47" in orange](../../assets/images/ch16/c16-web-guess-path.png){ width="480" }

*The orange path is the run with the input "50", "25", "40", "47".*

```text
 1  import random
 2  secret = random.randint(1, 100)
 3  tries = 0
 4  while True:
 5      guess = int(input("Your guess: "))
 6      tries = tries + 1
 7      if guess > secret:
 8          print("Too high")
 9      elif guess < secret:
10          print("Too low")
11      else:
12          print("Right! Tries:", tries)
13          break
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random secret = random.randint(1, 100) tries = 0 | 1: `import random`; 2: `secret = random.randint(1, 100)`; 3: `tries = 0` |
| 3 | Input guess | 5: `guess = int(input("Your guess: "))` |
| 4 | tries = tries + 1 | 6: `tries = tries + 1` |
| 5 | guess > secret? | 7: `if guess > secret:` |
| 6 | Print "Too high" | 8: `print("Too high")` |
| 7 | guess < secret? | 9: `elif guess < secret:` |
| 8 | Print "Too low" | 10: `print("Too low")` |
| 9 | Print "Right! Tries:", tries | 12: `print("Right! Tries:", tries)` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen for "50", "25", "40", "47":*

```text
Your guess: 50
Too high
Your guess: 25
Too low
Your guess: 40
Too low
Your guess: 47
Right! Tries: 4
```

**Answer.** The number is drawn once, in box 2, before the loop. The loop has no test of its own (`while True`): the only way out is the `break` of the last branch.

*Other inputs:* "47" → `Right! Tries: 1`; "10", "90", "47" → `Too low` / `Too high` / `Right! Tries: 3`.

## More programs with `random`, with their flowcharts

Four more programs. Each run shown was made with the seed 16, so it can be checked; yours will differ.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, with the same seed.

### Three random numbers from 100 to 999 divisible by 5 {#by-five}

*A program for this page.* Print three random numbers from 100 to 999 that are divisible by 5.

![Flowchart of Three random numbers from 100 to 999 divisible by 5: its path in orange](../../assets/images/ch16/c16-web-by-five-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  for i in range(3):
 3      n = random.randrange(100, 1000, 5)
 4      print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random | 1: `import random` |
| 3 | i = 0 | 2: `for i in range(3):` |
| 4 | i ≤ 2? | 2: `for i in range(3):` |
| 5 | n = random.randrange(100, 1000, 5) | 3: `n = random.randrange(100, 1000, 5)` |
| 6 | Print n | 4: `print(n)` |
| 7 | i = i + 1 | 2: `for i in range(3):` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
560
700
715
```

**Answer.** `range(100, 1000, 5)` holds 100, 105, …, 995: every number from 100 to 999 divisible by 5, and nothing else, so no test is needed.

### Six random numbers with their mean, median and mode {#six-stats}

*A program for this page.* Put six random whole numbers from 1 to 10 in a list, print the list, and print its mean, median and mode.

![Flowchart of Six random numbers with their mean, median and mode: its path in orange](../../assets/images/ch16/c16-web-six-stats-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  import statistics
 3  nums = []
 4  for i in range(6):
 5      nums.append(random.randint(1, 10))
 6  print(nums)
 7  print("Mean:", statistics.mean(nums))
 8  print("Median:", statistics.median(nums))
 9  print("Mode:", statistics.mode(nums))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random import statistics nums = [] | 1: `import random`; 2: `import statistics`; 3: `nums = []` |
| 3 | i = 0 | 4: `for i in range(6):` |
| 4 | i ≤ 5? | 4: `for i in range(6):` |
| 5 | nums.append(random.randint(1, 10)) | 5: `nums.append(random.randint(1, 10))` |
| 6 | i = i + 1 | 4: `for i in range(6):` |
| 7 | Print nums | 6: `print(nums)` |
| 8 | Print "Mean:", statistics.mean(nums) | 7: `print("Mean:", statistics.mean(nums))` |
| 9 | Print "Median:", statistics.median(nums) | 8: `print("Median:", statistics.median(nums))` |
| 10 | Print "Mode:", statistics.mode(nums) | 9: `print("Mode:", statistics.mode(nums))` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
[6, 8, 8, 5, 7, 4]
Mean: 6.333333333333333
Median: 6.5
Mode: 8
```

**Answer.** The list is made by the loop, then the module works out the three values. In a tie for the mode, `mode()` gives the value met first.

### Throw a dice until a 6 comes {#until-six}

*A program for this page.* Throw a dice until a 6 comes; print every throw, and at the end the number of throws.

![Flowchart of Throw a dice until a 6 comes: its path in orange](../../assets/images/ch16/c16-web-until-six-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  throws = 0
 3  n = 0
 4  while n != 6:
 5      n = random.randint(1, 6)
 6      throws = throws + 1
 7      print("Throw", throws, ":", n)
 8  print("A 6 after", throws, "throws")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random throws = 0 n = 0 | 1: `import random`; 2: `throws = 0`; 3: `n = 0` |
| 3 | n ≠ 6? | 4: `while n != 6:` |
| 4 | n = random.randint(1, 6) throws = throws + 1 | 5: `n = random.randint(1, 6)`; 6: `throws = throws + 1` |
| 5 | Print "Throw", throws, ":", n | 7: `print("Throw", throws, ":", n)` |
| 6 | Print "A 6 after", throws, "throws" | 8: `print("A 6 after", throws, "throws")` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
Throw 1 : 3
Throw 2 : 4
Throw 3 : 4
Throw 4 : 3
Throw 5 : 4
Throw 6 : 2
Throw 7 : 4
Throw 8 : 1
Throw 9 : 4
Throw 10 : 6
A 6 after 10 throws
```

**Answer.** The loop's test reads `n` before the first throw, so `n` starts at 0, a value that is not 6. The number of throws cannot be known before the run.

### A quiz with the questions in random order {#quiz}

*A program for this page.* Ask three questions in a random order, each once; read each answer, and at the end print the score out of 3.

![Flowchart of A quiz with the questions in random order: the path of "30", "Delhi", "Mars" in orange](../../assets/images/ch16/c16-web-quiz-path.png){ width="480" }

*The orange path is the run with the input "30", "Delhi", "Mars".*

```text
 1  import random
 2  qs = ["Capital of India?", "5 x 6?", "Largest planet?"]
 3  ans = ["Delhi", "30", "Jupiter"]
 4  score = 0
 5  while len(qs) > 0:
 6      i = random.randrange(len(qs))
 7      print(qs[i])
 8      reply = input("Answer: ")
 9      if reply == ans[i]:
10          score = score + 1
11      qs.pop(i)
12      ans.pop(i)
13  print("Score:", score, "out of 3")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random qs = ["Capital of India?", "5 x 6?", "Largest planet?"] ans = ["Delhi", "30", "Jupiter"] | 1: `import random`; 2: `qs = ["Capital of India?", "5 x 6?", "Largest planet?"]`; 3: `ans = ["Delhi", "30", "Jupiter"]` |
| 3 | score = 0 | 4: `score = 0` |
| 4 | len(qs) > 0? | 5: `while len(qs) > 0:` |
| 5 | i = random.randrange(len(qs)) | 6: `i = random.randrange(len(qs))` |
| 6 | Print qs[i] | 7: `print(qs[i])` |
| 7 | Input reply | 8: `reply = input("Answer: ")` |
| 8 | reply == ans[i]? | 9: `if reply == ans[i]:` |
| 9 | score = score + 1 | 10: `score = score + 1` |
| 10 | qs.pop(i) ans.pop(i) | 11: `qs.pop(i)`; 12: `ans.pop(i)` |
| 11 | Print "Score:", score, "out of 3" | 13: `print("Score:", score, "out of 3")` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen for "30", "Delhi", "Mars":*

```text
5 x 6?
Answer: 30
Largest planet?
Answer: Delhi
Capital of India?
Answer: Mars
Score: 1 out of 3
```

**Answer.** A question asked is removed from both lists (`pop(i)`), so the positions of a question and its answer stay the same, and no question comes twice. This is NCERT's quiz written without functions.

*Other inputs:* "Delhi", "Jupiter", "30" → `5 x 6?` / `Largest planet?` / `Capital of India?` / `Score: 1 out of 3`.


---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
