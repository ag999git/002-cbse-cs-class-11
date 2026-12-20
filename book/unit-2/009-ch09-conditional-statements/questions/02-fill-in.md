# Chapter 9: Conditional Statements: Fill in the blanks (30)

*Chapter 9 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.0.*

**Q1.** The three kinds of flow of control are sequential, conditional and ____. *(E · 9.1)*

**Answer.** iterative

**Q2.** A statement made of a header line and a block is a ____ statement. *(E · 9.1)*

**Answer.** compound

**Q3.** An assignment such as `x = 5` is a ____ statement. *(E · 9.1)*

**Answer.** simple

**Q4.** An `if` statement may have many `elif` parts but at most ____ `else`, and it comes last. *(E · 9.5)*

**Answer.** one

**Q5.** The lines under a header that belong to it are called its ____ (or suite). *(E · 9.2)*

**Answer.** block (body)

**Q6.** PEP 8 asks for ____ spaces for each level of indentation. *(E · 9.2)*

**Answer.** four

**Q7.** The statement that does nothing is ____. *(E · 9.2)*

**Answer.** `pass`

**Q8.** A block with only a comment stops with "expected an ____ block". *(M · 9.2)*

**Answer.** indented

**Q9.** Mixing tabs and spaces in a block gives a ____. *(M · 9.2)*

**Answer.** `TabError`

**Q10.** A line indented with no header above it gives "IndentationError: ____ indent". *(M · 9.2)*

**Answer.** unexpected

**Q11.** `if` runs its block only when the condition counts as ____. *(E · 9.3)*

**Answer.** true

**Q12.** In a flowchart, a decision is drawn as a ____. *(E · 9.3)*

**Answer.** diamond

**Q13.** A decision box has two arrows, labelled ____ and ____. *(E · 9.3)*

**Answer.** Yes, No

**Q14.** `else` has ____ condition of its own. *(E · 9.4)*

**Answer.** no

**Q15.** In an `if`–`else`, exactly ____ of the two blocks runs. *(E · 9.4)*

**Answer.** one

**Q16.** `n % 2 == 0` is `True` when `n` is ____. *(E · 9.4)*

**Answer.** even

**Q17.** `elif` stands for ____. *(E · 9.5)*

**Answer.** "else if"

**Q18.** In a chain, Python runs the block of the ____ true condition only. *(E · 9.5)*

**Answer.** first

**Q19.** To avoid a hidden branch, put the ____ condition first. *(M · 9.5)*

**Answer.** narrowest (highest)

**Q20.** An `elif` written after the `else` gives a ____. *(M · 9.5)*

**Answer.** `SyntaxError`

**Q21.** An `if` inside the block of another `if` is a ____ `if`. *(E · 9.6)*

**Answer.** nested

**Q22.** In Python, an `else` belongs to the `if` it ____ with. *(M · 9.6)*

**Answer.** lines up

**Q23.** In C and Java, the trap of an `else` going to the nearest `if` is called the ____ `else`. *(H · 9.6)*

**Answer.** dangling

**Q24.** 0, `None` and empty values count as ____. *(E · 9.7)*

**Answer.** false

**Q25.** "A number from 1 to 100, both included" is the chain ____. *(E · 9.7)*

**Answer.** `1 <= n <= 100`

**Q26.** `if x == 1 or 2:` should be written `if x == 1 or ____:`. *(M · 9.7)*

**Answer.** `x == 2`

**Q27.** `not (a or b)` is the same as `not a ____ not b`. *(M · 9.7)*

**Answer.** `and`

**Q28.** A year divisible by 100 is a leap year only if it is also divisible by ____. *(M · 9.8)*

**Answer.** 400

**Q29.** A program that shows numbered choices and does what the user picks is ____-driven. *(E · 9.8)*

**Answer.** menu

**Q30.** A condition stored in a variable, such as `can_vote = age >= 18`, has the type ____. *(M · 9.7)*

**Answer.** `bool`

