# Homework sheets: Chapter 12

*Chapter 12 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. What is the length of `"Ram  Lal"`? Explain. *(12.1)*
2. For `s = "VARANASI"`, give the forward and the backward position of the first `"N"`. *(12.2)*
3. Why does `s[0] = "Y"` fail for a string `s`? How do you get the changed string? *(12.3)*
4. What do `\n` and `\t` stand for? How many characters is `"a\tb"`? *(12.4)*
5. Why is `"Zoo" < "ant"` `True`, though z comes after a? *(12.5)*
6. Why does `"Silk"[10]` stop the program but `"Silk"[1:10]` does not? *(12.6)*
7. Differentiate between `find()` and `index()`. *(12.8)*
8. Why is `"99.5".isdigit()` `False`? Why is `"abc123".islower()` `True`? *(12.8)*

## Sheet B: what does Python give? (1 mark each, 2 for a program)

Write the value of each expression, then what each program prints.

With `s = "BENGALURU"`:

1. `s[3:8]`
2. `s[-3:]`
3. `s[::3]`
4. `s[6:2:-1]`
5. `s.count("U")`
6. `s.find("GAL")`
7. `s.lower().capitalize()`

8. `"Saree" * 2 + "!"`
9. `"ice" in "Price"`
10. `"  red tie ".strip().title()`
11. `"10-20-30".replace("-", "+")`
12. `ord("D") - ord("A")`

13. What does this program print?

   ```python
   s = "Jodhpur"
   for i in range(0, len(s), 3):
       print(i, s[i])
   ```

14. What does this program print?

   ```python
   s = "Hampi 2024"
   r = ""
   for ch in s:
       if ch.isalpha():
           r = ch + r
   print(r)
   ```

15. What does this program print?

   ```python
   s = "AbCdE"
   n = 0
   for ch in s:
       if ch.isupper():
           n = n + 1
   print(n, s.lower())
   ```


## Sheet C: write the program (3 marks each)

1. Read a word and print it with its first and last letters as capitals, the rest small: `"kanpur"` gives `"KanpuR"`.
2. Read a string and print how many times a character typed by the user appears in it, ignoring capitals, using a loop (not `count()`).
3. Read a sentence and print it with the words joined by no spaces and each word starting with a capital ("blue silk saree" gives "BlueSilkSaree").
4. Read a string and say whether it reads the same from both ends when the spaces are removed and capitals ignored.
