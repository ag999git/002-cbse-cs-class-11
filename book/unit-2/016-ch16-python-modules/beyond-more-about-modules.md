# Further study: more about modules

*Chapter 16 · sections 16.2, 16.3, 16.5. Not in the syllabus: how `import` finds a module; packages, libraries and `pip`; `datetime`; `collections.Counter`; `math.pow()` and very large numbers; and the end of a scaled float range.*

## How `import` finds a module

When Python meets `import store_info`, it first looks among the modules already loaded (that is why a module runs only once). If it is not there, Python looks through a list of folders, in order, and takes the **first** file of that name it finds:

1. **The folder of the program being run** (or, in the shell, the current folder).
2. The folders named in the setting `PYTHONPATH`, if there is one.
3. The standard library (the **Lib** folder and the modules built into Python).
4. The folder of installed modules, **site-packages**.

The list is `sys.path` (module `sys`). Because the program's own folder comes first, a file `random.py` beside your program is found before the real `random`: the file-name trap of section 16.3. A module that is found nowhere gives `ModuleNotFoundError`.

## Packages, libraries and `pip`

A **package** is a folder of modules; a module inside it is named with a dot, the folder first: `json.decoder` is the module `decoder` of the package `json`. (`os.path` looks the same, but `os` is a module, not a package: `os` itself sets up the name `os.path`.) A **library** is a collection of modules and packages for one kind of work. Thousands of libraries written by others are kept on PyPI, the Python Package Index; the program **`pip`** installs one into site-packages with one command typed in the terminal (not in Python): `pip install <name>`. Class XII uses libraries installed this way (for data and graphs).

## `datetime`: dates and times

The module `datetime` works with dates. A date minus a date is a length of time, whose `.days` is the number of days (Chapter 7 left dates for this chapter):

```text
 1  import datetime
 2  sale = datetime.date(2026, 12, 25)
 3  today = datetime.date(2026, 12, 5)
 4  print(sale - today)
 5  print((sale - today).days, "days to the sale")
 6  print(sale.strftime("%d %B %Y"))
```

*The screen:*

```text
20 days, 0:00:00
20 days to the sale
25 December 2026
```

`datetime.date.today()` gives today's date when the program runs (not shown here: it changes every day).

## `collections.Counter`: Chapter 15's counting dictionary, ready-made

Chapter 15 counted with a dictionary and `get()`:

```text
 1  sizes = ["M", "L", "M", "S", "M", "XL", "L", "M"]
 2  count = {}
 3  for s in sizes:
 4      count[s] = count.get(s, 0) + 1
 5  print(count)
```

*The screen:*

```text
{'M': 4, 'L': 2, 'S': 1, 'XL': 1}
```

The module `collections` has `Counter`, which does the counting in one call. A `Counter` is a dictionary that gives 0 for a missing key (no `KeyError`), and `most_common(n)` gives the n commonest items, commonest first:

```text
 1  from collections import Counter
 2  sizes = ["M", "L", "M", "S", "M", "XL", "L", "M"]
 3  count = Counter(sizes)
 4  print(count)
 5  print(count["M"], count["XXL"])
 6  print(count.most_common(2))
```

*The screen:*

```text
Counter({'M': 4, 'L': 2, 'S': 1, 'XL': 1})
4 0
[('M', 4), ('L', 2)]
```

## `math.pow()` and very large numbers

An int in Python can be as long as memory allows (Chapter 7); a float cannot be larger than about 1.8 × 10³⁰⁸. `**` with whole numbers keeps an int; `math.pow()` always gives a float:

| Expression | Python gives |
|---|---|
| `2 ** 100` | `1267650600228229401496703205376` |
| `math.pow(2, 100)` | `1.2676506002282294e+30` |
| `len(str(2 ** 1000))` | `302` |
| `math.pow(2, 1000)` | `1.0715086071862673e+301` |
| `math.pow(10, 400)` | error: `OverflowError: math range error` |
| `len(str(10 ** 400))` | `401` |

`2 ** 1000` has 302 digits, all exact; `math.pow(2, 1000)` keeps only about 16 of them. `10 ** 400` is a whole number of 401 digits, but as a float it is too large: `OverflowError`.

## The end of a scaled range

The book says that `random.random() * (35 - 15) + 15` is a float from 15.0 up to, **not including**, 35.0. That is true of the exact numbers. But floats are rounded (Chapter 7), and the largest value `random()` can give, 0.9999999999999999, scaled this way, is rounded to 35.0:

| Expression | Python gives |
|---|---|
| `0.9999999999999999 < 1` | `True` |
| `0.9999999999999999 * 20 + 15` | `35.0` |
| `int(0.9999999999999999 * 20 + 15)` | `35` |

So, very rarely (about once in 10¹⁶ calls), `int(random.random() * 20 + 15)` could give 35, which the "up to, not including" rule says it never gives. For whole numbers, use `randint(15, 34)` or `randrange(15, 35)`, which work with whole numbers and never meet this. **In the exam**, answer by the rule: up to, not including, 35.


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
