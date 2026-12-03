# Chapter 11: Errors and Debugging: Case studies (5)

*Chapter 11 · Questions (online). Three short questions on each case. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

## Case 1: Riya's bill *(M · 11.4)*

Riya writes a program to add the prices of a shirt and a pair of jeans:

```python
a = input("Shirt: ")
b = input("Jeans: ")
print("Total:", a + b)
```

Typed: 799, 1499.

**(a)** What does it print?

**Answer.**

```text
Shirt: 799
Jeans: 1499
Total: 7991499
```


**(b)** Which kind of error is it, and why is there no message?

**Answer.** A logical error: `input()` gives strings, and `+` joins two strings, which is allowed.

**(c)** Correct it.

**Answer.**

```python
a = float(input("Shirt: "))
b = float(input("Jeans: "))
print("Total:", a + b)
```

```text
Shirt: 799
Jeans: 1499
Total: 2298.0
```


## Case 2: Arjun's bill splitter *(M · 11.3)*

Arjun tested his program with 4 friends and it worked:

```python
total = 1200
friends = int(input("Friends: "))
print("Each pays", total / friends)
```

Typed: 4.

**(a)** What does it print for 4?

**Answer.**

```text
Friends: 4
Each pays 300.0
```


**(b)** His sister types 0. What happens, and which kind of error is it?

**Answer.**

```text
Friends: 0
ZeroDivisionError: division by zero
```

A run-time error: the line is correct, but 0 makes it impossible.

**(c)** What should Arjun have tested, and how can the program be made safe?

**Answer.** Unusual inputs too: 0, a negative number. Check before dividing:

```python
total = 1200
friends = int(input("Friends: "))
if friends > 0:
    print("Each pays", total / friends)
else:
    print("Type at least 1")
```

```text
Friends: 0
Type at least 1
```


## Case 3: The countdown that never ends *(E · 11.7)*

Meena's program should count down 3, 2, 1, but it keeps printing bigger and bigger numbers:

```python
n = 3
while n > 0:
    print(n)
    n = n + 1
```

**(a)** Which kind of error is it?

**Answer.** A logical error: no message; the loop's condition never becomes false.

**(b)** How does she stop it?

**Answer.** Ctrl+C.

**(c)** Find and correct the mistake.

**Answer.** `n = n + 1` moves `n` away from 0; it should be `n = n - 1`:

```python
n = 3
while n > 0:
    print(n)
    n = n - 1
```

```text
3
2
1
```


## Case 4: The result that worked for months *(M · 11.3)*

A school's result program worked for every student until the topper typed 95:

```python
m = int(input("Marks: "))
if m >= 90:
    prnt("Excellent")
elif m >= 33:
    print("Pass")
else:
    print("Fail")
```

Typed: 95.

**(a)** What did the topper see?

**Answer.**

```text
Marks: 95
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```


**(b)** Why did nobody see the error before?

**Answer.** Line 3 runs only for 90 or more; Python checks a name only when its line runs, so the misspelt `prnt` stayed hidden.

**(c)** What testing rule would have found it at once?

**Answer.** Test every branch: one input for each of `if`, `elif` and `else` (95, 50, 20).

## Case 5: Typing mistakes *(M · 11.3)*

A store's billing program is given two wrong inputs:

```python
price = float(input("Price: "))
qty = int(input("Quantity: "))
print("Bill:", price * qty)
```

Typed: 499, 2.5.

**(a)** What happens when 2.5 is typed for the quantity?

**Answer.**

```text
Price: 499
Quantity: 2.5
ValueError: invalid literal for int() with base 10: '2.5'
```


**(b)** And when ₹499 is typed for the price?

**Answer.**

```text
Price: ₹499
ValueError: could not convert string to float: '₹499'
```


**(c)** Are these errors in the program?

**Answer.** The program is correct for correct inputs; the inputs cannot be converted. Such run-time errors are handled with `try` and `except` (Class XII; see [try and except](../beyond-try-except.md)).

