# Chapter 8: Operators and Expressions: Case studies (6)

*Chapter 8 · Questions (online). Three or four marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** A phone store gives 8% off on any phone above ₹20000. Write the condition for the discount, and the price after it for a phone of ₹25000. *(3–4 marks · 8)*

**Answer.** `price > 20000`; `price * (1 - 8 / 100)` is 23000.0.

**Q2.** A cab app charges ₹50 plus ₹12 per km and adds ₹30 at night. Write one expression for the fare, with `km` and `night` (True/False). *(3–4 marks · 8)*

**Answer.** `50 + 12 * km + 30 * night` works: `True` counts as 1. Clearer: `50 + 12 * km + (30 if night else 0)` (Chapter 9).

**Q3.** A school marks a student "promoted" if marks ≥ 33 in every subject. With `m1, m2, m3`, write the condition. *(3–4 marks · 8)*

**Answer.** `m1 >= 33 and m2 >= 33 and m3 >= 33`.

**Q4.** A shopping app shows "Free delivery" if the total is above 999 or the customer is a member. Write it; what does it give for total 800, member True? *(3–4 marks · 8)*

**Answer.** `total > 999 or member` gives True (the right side decides).

**Q5.** A video is 3725 seconds long. Write expressions for its hours, minutes and seconds. *(3–4 marks · 8)*

**Answer.** `3725 // 3600` is 1; `3725 % 3600 // 60` is 2; `3725 % 60` is 5.

**Q6.** A form leaves `phone` as `None` if not filled. Write the test for "not filled", and explain why `is` is used. *(3–4 marks · 8)*

**Answer.** `phone is None`: there is one None object; the style guide asks for `is`.

