# Chapter 7: Data Types, Input and Output: True or false (35)

*Chapter 7 · Questions (online). One mark each. Decide, then give the reason. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** `bool("False")` gives `False`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `True`.

**Q2.** `int(5.999)` gives `6`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `5`.

**Q3.** `float("1e3")` gives `1000.0`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `1000.0`.

**Q4.** `type(7 / 7)` gives `<class 'int'>`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `<class 'float'>`.

**Q5.** `"5" * 2` gives `'55'`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `'55'`.

**Q6.** `len("")` gives `0`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `0`.

**Q7.** `bool([0])` gives `False`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `True`.

**Q8.** `str(None)` gives `'None'`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `'None'`.

**Q9.** `int(False)` gives `0`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `0`.

**Q10.** `round(0.5)` gives `1`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `0`.

**Q11.** `round(1.5)` gives `2`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `2`.

**Q12.** `abs(-2.5)` gives `2.5`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `2.5`.

**Q13.** `2 ** 64 > 2 ** 63` gives `True`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `True`.

**Q14.** `type(3j)` gives `<class 'complex'>`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `<class 'complex'>`.

**Q15.** `[1, 2] == [1, 2]` gives `True`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `True`.

**Q16.** `{"a": 1}["a"]` gives `1`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `1`.

**Q17.** `int("1_000")` gives `1000`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `1000`.

**Q18.** `float("  .5")` gives `0.5`. *(M · 7.1–7.9)*

**Answer.** True. *Why:* Python gives `0.5`.

**Q19.** `bool(None)` gives `True`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `False`.

**Q20.** `type(1e2)` gives `<class 'int'>`. *(M · 7.1–7.9)*

**Answer.** False. *Why:* Python gives `<class 'float'>`.

**Q21.** A tuple can be changed after it is made. *(E · 7.2–7.9)*

**Answer.** False. *Why:* a tuple is immutable; `t[0] = 1` is refused with TypeError.

**Q22.** A string is a sequence of characters. *(E · 7.2–7.9)*

**Answer.** True. *Why:* each character has a numbered place, from 0.

**Q23.** A dictionary keeps its pairs at positions 0, 1, 2 … *(E · 7.2–7.9)*

**Answer.** False. *Why:* it has keys, not positions: `d[0]` looks for the key 0.

**Q24.** `sales = 50` is refused if `sales` was tied to the int 45. *(E · 7.2–7.9)*

**Answer.** False. *Why:* immutable describes the object, not the name: the name is tied to a new object.

**Q25.** An int in Python can overflow like a 32-bit counter. *(E · 7.2–7.9)*

**Answer.** False. *Why:* a Python int grows as needed.

**Q26.** A float can overflow. *(E · 7.2–7.9)*

**Answer.** True. *Why:* `2.0 ** 1024` stops with OverflowError.

**Q27.** `input()` shows the prompt and then waits. *(E · 7.2–7.9)*

**Answer.** True. *Why:* it waits until Enter is pressed.

**Q28.** `int(input())` runs `int()` first, then `input()`. *(E · 7.2–7.9)*

**Answer.** False. *Why:* from the inside out: input() first.

**Q29.** Explicit conversion can lose information. *(E · 7.2–7.9)*

**Answer.** True. *Why:* `int(7.9)` loses the .9.

**Q30.** `None + 1` gives 1. *(E · 7.2–7.9)*

**Answer.** False. *Why:* it is a TypeError: None is no number.

**Q31.** Two names can be tied to the same list. *(E · 7.2–7.9)*

**Answer.** True. *Why:* then a change made through one name is seen through the other.

**Q32.** `type()` and `id()` are built-in functions. *(E · 7.2–7.9)*

**Answer.** True. *Why:* always ready, no import.

**Q33.** The keyword `true` (small t) is a Boolean value. *(E · 7.2–7.9)*

**Answer.** False. *Why:* it is just a name; the value is True.

**Q34.** A set may hold the same item twice. *(E · 7.2–7.9)*

**Answer.** False. *Why:* a set keeps each item once.

**Q35.** `str()` can convert every value to text. *(E · 7.2–7.9)*

**Answer.** True. *Why:* anything can be written as text.

