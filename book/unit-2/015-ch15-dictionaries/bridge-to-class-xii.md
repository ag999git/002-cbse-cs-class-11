---
syllabus: further
---

# Bridge to Class XII: a stack from a dictionary

*Chapter 15 · section 15.8. Not in the Class XI syllabus: the Class XII question "push the items of a dictionary that pass a test onto a stack, then pop them", written first without functions, then as Class XII writes it.*

**A stack** is a list used from one end only: `append()` puts an item on the top (a **push**), and `pop()` takes the top item off (a **pop**). The last item pushed is the first popped, like plates on a pile. Class XII papers often ask: "a dictionary holds items and prices; push the items priced above a limit onto a stack, then pop and display them until the stack is empty". Every step is Class XI work: a loop over a dictionary, a test, `append()`, `pop()`.

## In Class XI words

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  stack = []
 3  for item in prices:
 4      if prices[item] > 300:
 5          stack.append(item)
 6  print("Stack:", stack)
 7  while stack:
 8      print("Popped:", stack.pop())
 9  print("Stack empty")
```

*The screen:*

```text
Stack: ['T-shirt', 'Jeans']
Popped: Jeans
Popped: T-shirt
Stack empty
```

Lines 3 to 5 **push** each item priced above 300; lines 7 and 8 **pop** until the stack is empty (`while stack:` is `False` for an empty list). The items come off in the opposite order.

## As Class XII writes it

In Class XII the two parts are **functions**, written with `def`, and called by name.

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  stack = []
 3  
 4  def push(d):
 5      for item in d:
 6          if d[item] > 300:
 7              stack.append(item)
 8  
 9  def pop_all():
10      while stack:
11          print(stack.pop(), end=" ")
12      print()
13  
14  push(prices)
15  pop_all()
```

*The screen:*

```text
Jeans T-shirt
```


---

*Every output and every error message on this page was made by running Python 3.12.7.*
