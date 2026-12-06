# Chapter 16: Python Modules: Formulas as Python expressions (15)

*Chapter 16 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Write each formula as one Python expression, using the names of the syllabus (`radians()` for degrees). The values used for the answer are given; each answer was run after `import math`.

**Q1.** √(b² − 4ac) (for `a, b, c = 1, 7, 12`) *(E · 16.4)*

**Answer.** `math.sqrt(b * b - 4 * a * c)`, which gives `1.0`.

**Q2.** πr²h (the volume of a cylinder) (for `r, h = 3, 10`) *(E · 16.4)*

**Answer.** `math.pi * r * r * h`, which gives `282.7433388230814`.

**Q3.** |x − y| (for `x, y = 4, 11`) *(E · 16.4)*

**Answer.** `math.fabs(x - y)`, which gives `7.0`.

**Q4.** xʸ (for `x, y = 2, 5`) *(E · 16.4)*

**Answer.** `math.pow(x, y)`, which gives `32.0`.

**Q5.** ⌈a / b⌉ (for `a, b = 17, 5`) *(E · 16.4)*

**Answer.** `math.ceil(a / b)`, which gives `4`.

**Q6.** ⌊a / b⌋ (for `a, b = 17, 5`) *(E · 16.4)*

**Answer.** `math.floor(a / b)`, which gives `3`.

**Q7.** sin x + cos x, x in degrees (for `x = 90`) *(E · 16.4)*

**Answer.** `math.sin(math.radians(x)) + math.cos(math.radians(x))`, which gives `1.0`.

**Q8.** 2πr (for `r = 0.5`) *(E · 16.4)*

**Answer.** `2 * math.pi * r`, which gives `3.141592653589793`.

**Q9.** √(s(s − a)(s − b)(s − c)), s = (a + b + c) / 2 (Heron) (for `a, b, c = 3, 4, 5; s = (a + b + c) / 2`) *(M · 16.4)*

**Answer.** `math.sqrt(s * (s - a) * (s - b) * (s - c))`, which gives `6.0`.

**Q10.** eˣ (for `x = 0`) *(M · 16.4)*

**Answer.** `math.pow(math.e, x)`, which gives `1.0`.

**Q11.** (1 + r/100)ⁿ (for `r, n = 10, 2`) *(M · 16.4)*

**Answer.** `math.pow(1 + r / 100, n)`, which gives `1.2100000000000002`.

**Q12.** √x + √y (for `x, y = 9, 16`) *(M · 16.4)*

**Answer.** `math.sqrt(x) + math.sqrt(y)`, which gives `7.0`.

**Q13.** tan 45° *(M · 16.4)*

**Answer.** `math.tan(math.radians(45))`, which gives `0.9999999999999999`.

**Q14.** the cube root of x (for `x = 27`) *(M · 16.4)*

**Answer.** `math.pow(x, 1 / 3)`, which gives `3.0`.

**Q15.** ⌈√n⌉ (for `n = 10`) *(M · 16.4)*

**Answer.** `math.ceil(math.sqrt(n))`, which gives `4`.

