# Chapter 7: Data Types, Input and Output: Assertion and reason (15)

*Chapter 7 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true.

**Q1.** A: `"3" + "4"` gives `"34"`. R: `+` joins two strings. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* both true, and R explains A.

**Q2.** A: `int(3.9)` gives 3. R: `int()` rounds to the nearest whole number. *(M · 7.2–7.9)*

**Answer.** (c). *Why:* A is true; R is false: int() cuts off the fraction, it does not round.

**Q3.** A: A list is mutable. R: An item of a list can be replaced in place, keeping the list's identity. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R is what "mutable" means.

**Q4.** A: `bool("False")` is True. R: A non-empty string counts as True. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q5.** A: `0.1 + 0.2 == 0.3` is False. R: A float stores most decimal fractions as approximations. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q6.** A: `type((1))` is int. R: Round brackets always make a tuple. *(M · 7.2–7.9)*

**Answer.** (c). *Why:* A is true; R is false: without a comma, brackets only group.

**Q7.** A: `input()` returns a string. R: A keyboard sends characters. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q8.** A: A Python int never overflows. R: Python keeps an int in as much memory as it needs. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q9.** A: `None` and `0` are different values. R: `None` is the value of type NoneType; 0 is an int. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q10.** A: `print()` returns `None`. R: `print()` shows its values on the screen. *(M · 7.2–7.9)*

**Answer.** (b). *Why:* both true, but showing is not returning: R does not explain A.

**Q11.** A: `d = {"a": 1}` and `d["b"]` gives KeyError. R: A dictionary finds a value only by a key it has. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q12.** A: `(4, 5)[0]` gives 4. R: A tuple is read with square brackets, like every sequence. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q13.** A: `round(6.5)` gives 6. R: Python rounds an exact half to the even neighbour. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

**Q14.** A: A string cannot be changed in place. R: Every collection is mutable. *(M · 7.2–7.9)*

**Answer.** (c). *Why:* A is true; R is false: str and tuple are collections that cannot be changed.

**Q15.** A: `float("12.5")` gives 12.5. R: `float()` accepts a number with a point written in digits. *(M · 7.2–7.9)*

**Answer.** (a). *Why:* R explains A.

