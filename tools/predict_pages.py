"""'Predict, then run' (Part D, Chapter 21; plan part-d-plan-v51-2.md, step 5; 26 Dec 2026): one page for each
Python chapter (6-16), with short programs the book does not print and the website does not already ask. For each
item the student writes a prediction, runs it, and writes what Python gave; the page then shows Python's answer.
Every answer is made here by running Python 3.12 (-I); every item is checked against the printed chapters (v51) and
every other page of the website, as a whole program and line by line (lines that repeat are listed for reading).
Run: py -3.12 -X utf8 tools/predict_pages.py"""
import html, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
OUT = BOOK / 'practical' / '021-practical-file' / 'predict'
CHAPTERS = ROOT.parents[1] / '01-all-chapters-of-cbse-11'
PY = ['py', '-3.12', '-I', '-X', 'utf8', '-c']

TITLES = {6: 'Getting Started with Python', 7: 'Data Types, Input and Output', 8: 'Operators and Expressions',
          9: 'Conditional Statements', 10: 'Loops', 11: 'Errors and Debugging', 12: 'Strings', 13: 'Lists',
          14: 'Tuples', 15: 'Dictionaries', 16: 'Python Modules'}

ITEMS = {
 6: ['a, b = 4, 9\nb, a = a, b\nprint(a, b)',
     'x = y = 7\nx = x + 1\nprint(x, y)',
     'print("Class", 11, "CS")',
     'n = 5\nn = "five"\nprint(n)',
     'print(10 + 2)    # 10 + 2\nprint("10 + 2")',
     'price = 250\nPrice = 300\nprint(price)',
     'a = 3\nb = a\na = 8\nprint(b)',
     '_count = 2\nprint(_count * 3)',
     '2nd = 5\nprint(2nd)',
     'print("He said \'yes\'")',
     'for = 3\nprint(for)',
     'k = 6.0\nprint(type(k))'],
 7: ['print(int("42") + 8)',
     'print("42" + "8")',
     'print(float(7))',
     'print(int(7.9), int(-7.9))',
     'print(str(3.50))',
     'print(type(None))',
     'print(bool(""), bool(" "))',
     'print(type([1, 2]), type((1, 2)))',
     'print(int("  45  "))',
     'print(complex(2, -3))',
     'print(float("2e3"))',
     'x = input("? ")    # the user types 12\nprint(x * 2)'],
 8: ['print(17 // 5, 17 % 5)',
     'print(-17 // 5, -17 % 5)',
     'print(2 ** -1)',
     'print(10 / 4, 10 // 4)',
     'print(5 > 3 and 2 > 8)',
     'print(not 0, not "")',
     'print(4 or 0, 0 and 9)',
     'print(7 + 3 * 2 ** 2)',
     'print(1 < 3 < 2)',
     'x = 10\nx += x * 2\nprint(x)',
     'print(9.0 // 2)',
     'print("ab" * 3 + "c")'],
 9: ['n = 0\nif n:\n    print("A")\nelse:\n    print("B")',
     'x = 15\nif x > 10:\n    print("big")\nif x > 5:\n    print("medium")',
     'x = 15\nif x > 10:\n    print("big")\nelif x > 5:\n    print("medium")',
     's = "yes"\nif s == "Yes":\n    print(1)\nelse:\n    print(2)',
     'a, b = 4, 4\nif a > b:\n    print("a")\nelif a < b:\n    print("b")\nelse:\n    print("same")',
     'x = -3\nif x < 0:\n    x = -x\nprint(x)',
     'n = 24\nif n % 4 == 0 and n % 6 == 0:\n    print("by 12")',
     'x = 5\nif x > 2:\nprint(x)',
     'age = 17\nif age >= 18:\n    print("vote")\nprint("done")',
     'y = 2000\nif y % 100 == 0:\n    if y % 400 == 0:\n        print("leap")\n    else:\n        print("not")',
     'm = 59.5\nif m >= 60:\n    print("pass")\nelif m >= 33:\n    print("compartment")',
     'code = "XL"\nif code == "S" or "M":\n    print("small")\nelse:\n    print("large")'],
 10: ['for i in range(2, 10, 3):\n    print(i)',
      'for i in range(5, 0, -2):\n    print(i, end=" ")',
      't = 0\nfor i in range(1, 5):\n    t += i\nprint(t)',
      'i = 1\nwhile i < 20:\n    i = i * 3\nprint(i)',
      'for c in "abc":\n    print(c * 2)',
      'for i in range(3):\n    if i == 1:\n        continue\n    print(i)',
      'for i in range(10):\n    if i == 3:\n        break\nprint(i)',
      'for i in range(4, 1, -1):\n    pass\nprint(i)',
      'n = 0\nwhile n < 3:\n    n += 1\nelse:\n    print("end", n)',
      'count = 0\nfor i in range(3):\n    for j in range(4):\n        count += 1\nprint(count)',
      'for i in range(0):\n    print("x")\nprint("y")',
      's = 0\nfor i in range(11, 0, -4):\n    s += i\nprint(s)'],
 11: ['n = 0\nprint(100 % n)',
      'print("5" + 5)',
      'marks = 80\nprint(Marks)',
      'x = int("seven")',
      'bill = [499, 299\nprint(bill)',
      'if True:\nprint("x")',
      'n = 10\nprint(n // 3 * 3 + n % 3)',
      'L = [1, 2]\nprint(L[2])',
      'd = {"a": 1}\nprint(d["b"])',
      'size = "M"\nprint(size - 1)',
      'from math import squareroot',
      'a, b = 4, 6\nprint("average:", a + b / 2)'],
 12: ['s = "CLASSROOM"\nprint(s[2:6])',
      's = "CLASSROOM"\nprint(s[-4:])',
      's = "CLASSROOM"\nprint(s[::3])',
      'print("banana".count("an"))',
      'print("banana".find("z"), "banana".find("n"))',
      'print("hello world".title())',
      'print("a,b,,c".split(","))',
      'print("-".join("abc"))',
      'print("  hi  ".strip() + "!")',
      'print("Python"[10:] == "")',
      's = "abc"\ns[0] = "A"',
      'print("Ab1".isalnum(), "Ab 1".isalnum())'],
 13: ['L = [3, 1, 2]\nL.append([4])\nprint(len(L))',
      'L = [3, 1, 2]\nL.extend([4, 5])\nprint(L)',
      'L = [5, 2, 9]\nprint(L.sort())',
      'L = [5, 2, 9]\nprint(sorted(L, reverse=True), L)',
      'L = [10, 20, 30, 40]\nL[1:3] = [0]\nprint(L)',
      'L = [1, 2, 3]\nprint(L * 2)',
      'L = [4, 8, 4, 2]\nL.remove(4)\nprint(L)',
      'L = [4, 8, 4, 2]\nprint(L.pop(1), L)',
      'L = [[1, 2], [3, 4]]\nprint(L[1][0])',
      'L = [1, 2, 3]\nL.insert(10, 9)\nprint(L)',
      'print([1, 2, 3] < [1, 3])',
      'L = list("abc")\nL.reverse()\nprint(L)'],
 14: ['t = (5)\nprint(type(t))',
      't = (5,)\nprint(t * 3)',
      't = (1, 2, 3)\na, b, c = t\nprint(b)',
      't = (4, 2, 4, 1)\nprint(t.count(4), t.index(1))',
      't = (1, [2, 3])\nt[1].append(4)\nprint(t)',
      'print((1, 2) + (3, 4) * 2)',
      't = tuple("hey")\nprint(t)',
      't = (9, 3, 7)\nprint(sorted(t))',
      'print(max(("pen", "ink", "nib")))',
      't = ("a", "b")\ndel t[0]',
      't = (10, 20, 30, 40)\nprint(t[1:3])',
      'print(len(()), len((0,)))'],
 15: ['d = {"a": 1, "b": 2}\nd["a"] = 5\nprint(d)',
      'd = {"a": 1, "b": 2}\nprint(d.get("c", 0))',
      'd = {"x": 1, "x": 2}\nprint(d)',
      'd = {"a": 1, "b": 2}\nprint(list(d.keys()))',
      'd = {"a": 1, "b": 2}\nprint(len(d), "a" in d, 1 in d)',
      'd = {"a": 1}\nd.update({"b": 2, "a": 3})\nprint(d)',
      'd = {"a": 1, "b": 2}\nprint(d.pop("a"), d)',
      'd = {"a": 1}\ndel d["a"]\nprint(d)',
      'd = dict([("x", 1), ("y", 2)])\nprint(d)',
      'd = {[1]: "a"}',
      'd = {"b": 20, "a": 10, "c": 30}\nprint(sorted(d.values(), reverse=True)[0])',
      'd = dict.fromkeys(["x", "y"], 0)\nprint(d)'],
 16: ['import math\nprint(math.ceil(4.1), math.floor(-4.1))',
      'import math\nprint(math.sqrt(49))',
      'import math\nprint(math.pow(5, 2))',
      'import math\nprint(math.fabs(-3))',
      'from math import pi\nprint(round(pi, 3))',
      'import statistics as st\nprint(st.mean([2, 4, 9]))',
      'import statistics\nprint(statistics.median([3, 1, 4, 2]))',
      'import statistics\nprint(statistics.mode([2, 3, 3, 5, 5, 5]))',
      'import random\nx = random.randint(1, 1)\nprint(x)',
      'import random\nprint(random.random() < 1)',
      'import math\nprint(sqrt(16))',
      'import random\nprint(random.randrange(5, 6))'],
}
INPUTS = {'x = input("? ")    # the user types 12\nprint(x * 2)': '12\n'}

def run(code):
    r = subprocess.run(PY + [code], input=INPUTS.get(code, ''), capture_output=True, text=True, encoding='utf-8', timeout=60)
    out = r.stdout
    if code in INPUTS:                       # the screen shows the typed value after the prompt
        out = out.replace('? ', '? ' + INPUTS[code].strip() + '\n', 1)
    if r.returncode:
        last = [l for l in r.stderr.strip().splitlines() if l.strip()][-1]
        assert re.match(r'\w+(Error|Exception)\b', last), (code, r.stderr)
        out = out + last + '\n'
    return out.rstrip('\n')

def squash(s):
    return re.sub(r'\s+', '', s)

def corpus():
    texts = {}
    for n in range(1, 21):
        for f in CHAPTERS.glob(f'ch{n:02d}-*/ch{n:02d}-*-v51.md'):
            texts['print ' + f.name] = f.read_text(encoding='utf-8')
    for f in CHAPTERS.glob('ch2[123]-*/ch2[123]-*-v[0-9].md'):
        texts['print ' + f.name] = f.read_text(encoding='utf-8')
    for f in BOOK.rglob('*.md'):
        if OUT in f.parents: continue
        texts['online ' + str(f.relative_to(BOOK))] = f.read_text(encoding='utf-8', errors='replace')
    for f in (ROOT / 'notebooks').glob('*.ipynb'):
        texts['online ' + f.name] = f.read_text(encoding='utf-8', errors='replace')
    return {k: squash(html.unescape(v)).replace('\\n', '').replace('\\"', '"') for k, v in texts.items()}

def overlap(items):
    C = corpus()
    whole, lines = [], []
    for n, L in items.items():
        for code in L:
            s = squash(code)
            hits = [k for k, v in C.items() if s in v]
            if hits: whole.append((n, code, hits[:3]))
            for ln in code.splitlines():
                t = squash(ln.split('#')[0])
                if len(t) >= 16 and not t.startswith('import'):
                    h = [k for k, v in C.items() if t in v]
                    if h: lines.append((n, ln, h[:2]))
    return whole, lines

def page(n, items):
    rows = []
    for i, code in enumerate(items, 1):
        pid = f'ch{n:02d}-{i:02d}'
        ans = run(code)
        rows.append(f"""<div class="pr-item" data-pr="{pid}">
<p class="pr-num"><b>{i}.</b></p>
<pre class="pr-code"><code>{html.escape(code)}</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="{max(2, ans.count(chr(10)) + 1)}" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="{max(2, ans.count(chr(10)) + 1)}" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{html.escape(ans)}</pre>
</div>""")
    return f"""# Predict, then run: Chapter {n}, {TITLES[n]}

*Chapter 21 · The practical workbook · {len(items)} short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

{'**Not every program here stops with an error.** Some run and print a result, which may still be wrong for what the program meant (a logical error): then the prediction is what they print.' + chr(10) + chr(10) if n == 11 else ''}**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
{chr(10).join(rows)}
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
"""

INDEX_HEAD = """# Predict, then run

*Chapter 21 · The practical workbook · For each Python chapter, short programs the book does not print: predict what each prints, run it, compare. Your answers are kept in this browser only.*

| Chapter | Programs |
|---|:-:|
"""

def main():
    whole, lines = overlap(ITEMS)
    for n, code, hits in whole:
        print('REPEAT', n, repr(code), hits)
    for n, ln, hits in lines:
        print('line also in', n, repr(ln), hits)
    if whole and '--force' not in sys.argv:
        sys.exit('items repeat print or online: replace them')
    OUT.mkdir(parents=True, exist_ok=True)
    names, rows = [], []
    for n, L in ITEMS.items():
        assert len(L) == len(set(L)) == 12, n
        name = f'ch{n:02d}-predict.md'
        (OUT / name).write_text(page(n, L), encoding='utf-8')
        names.append(name); rows.append(f'| [Chapter {n}: {TITLES[n]}]({name}) | {len(L)} |')
    (OUT / 'index.md').write_text(INDEX_HEAD + '\n'.join(rows) + '\n', encoding='utf-8')
    (OUT / '.pages').write_text('title: "Predict, then run"\nnav:\n  - index.md\n' + ''.join(f'  - {x}\n' for x in names), encoding='utf-8')
    total = sum(len(L) for L in ITEMS.values())
    for f in OUT.glob('*.md'):
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', f.read_text(encoding='utf-8')), f
    print(total, 'items on', len(names), 'pages; whole repeats', len(whole), '; lines to read', len(lines))

main()
