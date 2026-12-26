"""Chapter 12: every flowchart of the online pages, made from its Python program (3 Dec 2026; online plan
ch12-online-plan-v3-1.md, O-D approved: the programs of 12.7 on O10, of 12.9 and the nine more programs (BM10) and NCERT's
five problems on O13, the questions' on O14, the longest run of consonants on O17).

The drawing and the box-by-box run are Chapter 10's (tools/ch10_flow.py: Builder) with Chapter 11's walk (a program may
stop with a run-time error). What is new here: string programs tidy their input at once, as in
    name = input("Name: ").strip().title()
Such a line is drawn as TWO boxes, both tied to that line: the input box "Input name", then the process box
"name = name.strip().title()". That is exactly what Python does: input() gives the typed text, then the methods make a
new string from it, and the name is tied to the new string.
Programs of the book are taken from the printed chapter (the newest ch12-strings-vN.md) by their label.
20 Dec 2026 (book v6; online plan ch12-online-plan-v6-1.md, O-C, O-E): the questions under v6's numbers (Q5-Q10,
Q12, Q13, Q16-Q21, Q23), Way 2 of Program 5 (reverse2.py); the two "more programs" that v6 prints (the sum of the
digits = Q18, capitalise each word = Q16) and NCERT problems 3 and 5 (= Q17, Q19) are no longer drawn here: their
printed versions are drawn under their question numbers; two new programs take their places (word-vowels, mask).
Run:  python tools/ch12_flow.py"""
import ast
import copy
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402
from ch12_common import IMG, chapter_md  # noqa: E402

MD = chapter_md()


def block(label):
    """The fenced python block of the chapter whose fence ends with label=<label>."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


def fence_input(label):
    """The typed inputs printed with a program (input=a|b|c on its fence)."""
    for m in re.finditer(r'```python \{([^}]*)\}', MD):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            i = re.search(r'input=(.*?) label=', m.group(1))
            return i.group(1).split('|') if i else []
    raise KeyError(label)


class Builder(F10.Builder):
    """Chapter 10's builder + an input followed by methods drawn as an input box and a process box."""

    def _expand(self, stmts):
        out = []
        for st in stmts:
            v = getattr(st, 'value', None)
            if isinstance(st, ast.Assign) and isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute):
                base = v
                while isinstance(base, ast.Call) and isinstance(base.func, ast.Attribute):
                    base = base.func.value
                if isinstance(base, ast.Call) and getattr(base.func, 'id', '') == 'input':
                    name = st.targets[0].id
                    a = ast.Assign(targets=[ast.Name(name, ast.Store())], value=base)
                    a.lineno = st.lineno
                    whole = ast.get_source_segment(self.src, v)
                    methods = whole[len(ast.get_source_segment(self.src, base)):]
                    b = ast.Pass()
                    b.lineno = st.lineno
                    b._ch12 = f'{name} = {name}{methods}'
                    out += [a, b]
                    continue
            out.append(st)
        return out

    def simple(self, st):
        t = getattr(st, '_ch12', None)
        if t:
            return ('process', F10.pretty(t), t, [st.lineno])
        if (isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and isinstance(st.value.func, ast.Attribute)):
            # a method called on a line of its own (12.8, "Keep the result"): it runs, its new string is not kept
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text + ' (result not kept)'), text, [st.lineno])
        return super().simple(st)

    def seq(self, stmts, x, ytop, tail=None):
        return super().seq(self._expand(stmts), x, ytop, tail)


def run_py(program, typed):
    """A fresh Python: (stdout, last line of stderr or '')."""
    src = re.sub(r'input\("[^"]*"\)', 'input()', program)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], input=''.join(s + '\n' for s in typed),
                       capture_output=True, text=True, encoding='utf-8', timeout=20)
    err = r.stderr.strip().splitlines()
    return r.stdout, (err[-1] if err else '')


@dataclass
class Item:
    key: str
    title: str
    program: str
    examples: list                   # lists of typed inputs; the first is drawn in orange
    where: str
    section: str
    hint: str = ''
    path: list | None = None
    algo: object = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)


ITEMS = {}


def add(key, title, program, examples, where, section, hint=''):
    assert key not in ITEMS, key
    b = Builder('c12-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def walk(item, typed):
    """Box by box (Chapter 11's walk): (boxes, printed text, error or None, box where it stopped or None)."""
    al, stream, env, text, boxes = item.algo, list(typed), {}, '', []
    n = 1
    for _ in range(5000):
        x = al.node(n)
        boxes.append(x.num)
        nxt = x.next
        try:
            if x.kind == 'stop':
                return boxes, text, None, None
            if x.kind == 'input':
                for v in x.reads:
                    if not stream:
                        raise EOFError('EOF when reading a line')
                    env[v] = F10.conv(item.kinds.get(v, 'str'), stream.pop(0))
            elif x.kind == 'process':
                exec(x.do, {}, env)
            elif x.kind == 'output':
                text += str(eval(x.show, {}, env)) + getattr(x, 'end', '\n')
            elif x.kind == 'decision':
                nxt = x.yes if bool(eval(x.test, {}, env)) else x.no
        except Exception as e:  # noqa: BLE001
            return boxes, text, f'{type(e).__name__}: {e}', x.num
        n = nxt
    raise AssertionError((item.key, 'too many steps'))


# ------------------------------------------------------------------ programs written for the online pages (BM10, NCERT)
MORE = {
    'digit-sum': ('s = input("Text: ")\ntotal = 0\nfor ch in s:\n    if ch.isdigit():\n        total = total + int(ch)\n'
                  'print("Sum of the digits:", total)\n'),
    'positions-of': ('s = input("Text: ")\nc = input("Character: ")\nfound = False\nfor i in range(len(s)):\n'
                     '    if s[i] == c:\n        print(c, "at position", i)\n        found = True\nif not found:\n'
                     '    print(c, "is not in the text")\n'),
    'word-vowels': ('s = input("Sentence: ")\ns = s + " "\nword = ""\nn = 0\nfor ch in s:\n    if ch == " ":\n'
                    '        if word != "":\n            print(word, n)\n        word = ""\n        n = 0\n    else:\n'
                    '        word = word + ch\n        if ch.lower() in "aeiou":\n            n = n + 1\n'),
    'mask': ('p = input("Phone: ")\nif len(p) == 10 and p.isdigit():\n    print("*" * 6 + p[-4:])\nelse:\n'
             '    print("Not a 10-digit number")\n'),
    'double': 's = input("Text: ")\nr = ""\nfor ch in s:\n    r = r + ch * 2\nprint(r)\n',
    'alternate': ('s = input("Word: ")\nr = ""\nfor i in range(len(s)):\n    if i % 2 == 1:\n        r = r + s[i].upper()\n'
                  '    else:\n        r = r + s[i]\nprint(r)\n'),
    'has-zero': ('n = int(input("Number: "))\nif "0" in str(n):\n    print(n, "contains a 0")\nelse:\n'
                 '    print(n, "has no 0")\n'),
    'capitalise': ('s = input("Sentence: ")\nr = ""\nprev = " "\nfor ch in s:\n    if prev == " ":\n'
                   '        r = r + ch.upper()\n    else:\n        r = r + ch\n    prev = ch\nprint(r)\n'),
    'pin': ('s = input("Address: ")\npin = ""\nfor i in range(len(s) - 5):\n    part = s[i:i + 6]\n    if part.isdigit():\n'
            '        pin = part\n        break\nif pin == "":\n    print("No PIN code found")\nelse:\n    print("PIN code:", pin)\n'),
    'find-count': ('s = input("Text: ")\nsub = input("Look for: ")\ncount = 0\npos = s.find(sub)\nwhile pos != -1:\n'
                   '    count = count + 1\n    pos = s.find(sub, pos + len(sub))\nprint(sub, "appears", count, "times")\n'),
    'consonants': ('s = input("Word: ").lower()\nbest = 0\nrun = 0\nfor ch in s:\n    if ch.isalpha() and ch not in "aeiou":\n'
                   '        run = run + 1\n        if run > best:\n            best = run\n    else:\n        run = 0\n'
                   'print("Longest run of consonants:", best)\n'),
    'ncert-1': ('chars = letters = digits = symbols = words = 0\nwhile True:\n    line = input("Line (Enter to stop): ")\n'
                '    if line == "":\n        break\n    chars = chars + len(line)\n    words = words + line.count(" ") + 1\n'
                '    for ch in line:\n        if ch.isalpha():\n            letters = letters + 1\n        elif ch.isdigit():\n'
                '            digits = digits + 1\n        elif ch != " ":\n            symbols = symbols + 1\n'
                'print("Characters:", chars, "Words:", words)\nprint("Letters:", letters, "Digits:", digits)\n'
                'print("Special symbols:", symbols)\n'),
    'ncert-3': ('s = input("Text: ")\nc = input("Character to delete: ")\nr = ""\nfor ch in s:\n    if ch != c:\n'
                '        r = r + ch\nprint(r)\n'),
    'ncert-5': 's = input("Sentence: ")\nr = ""\nfor ch in s:\n    if ch == " ":\n        r = r + "-"\n    else:\n        r = r + ch\nprint(r)\n',
    'ncert-reverse': 's = input("Text: ")\nfor i in range(-1, -len(s) - 1, -1):\n    print(s[i], end="")\nprint()\n',
    'secret': ('s = input("Message: ")\nk = int(input("Shift: "))\nr = ""\nfor ch in s:\n    if ch.isupper():\n'
               '        r = r + chr((ord(ch) - 65 + k) % 26 + 65)\n    elif ch.islower():\n'
               '        r = r + chr((ord(ch) - 97 + k) % 26 + 97)\n    else:\n        r = r + ch\nprint(r)\n'),
    'counter-wrong': ('code = input("Code: ")\nfor ch in code:\n    digits = 0\n    if ch.isdigit():\n        digits = digits + 1\n'
                      'print("Digits:", digits)\n'),
}


DEMOS = [('Lengths', 'd-lengths', '12.1'), ('Positions', 'd-positions', '12.2'), ('Position 14', 'd-position-14', '12.2'),
         ('Change one character', 'd-change-one', '12.3'), ('A new string, not a changed one', 'd-new-string', '12.3'),
         ('Escape sequences', 'd-escapes', '12.4'), ('Join and repeat', 'd-join-repeat', '12.5'),
         ('Membership', 'd-membership', '12.5'), ('Codes and comparing', 'd-codes', '12.5'), ('Slices', 'd-slices', '12.6'),
         ('Steps', 'd-steps', '12.6'), ('Slices make changed copies', 'd-changed-copies', '12.6'),
         ('Keep the result', 'd-keep-result', '12.8'), ('index() of text not there', 'd-index-missing', '12.8'),
         ('The order form tidied', 'd-order-tidied', '12.8')]
NO_CHART = [('A quote inside', '12.4')]      # a syntax error: Python runs no line of it, so there is no path to draw


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 12.7 (O10)
    add('each', 'Each character and its code (12.7)', block('Each character'), [[]], 'section 12.7', '12.7',
        '`for ch in "BLU"` takes the items of the string one by one.')
    add('pos-for', 'Positions with `for` (12.7)', block('Positions with for'), [[]], 'section 12.7', '12.7',
        '`range(len(size))` is drawn in its `while` form: `i` from 0 while `i < len(size)`.')
    add('pos-while', 'Positions with `while` (12.7)', block('Positions with while'), [[]], 'section 12.7', '12.7',
        'The same run as the `for` version: the start, the test and the update are written by hand.')
    add('count-digits', 'Count the digits, Pattern 1 (12.7)', block('Count the digits (Pattern 1)'), [[]], 'section 12.7',
        '12.7', 'The counter starts before the loop; the decision adds 1 for each digit.')
    add('first-digit', 'The first digit, Pattern 2 (12.7)', block('The first digit (Pattern 2)'), [[]], 'section 12.7',
        '12.7', 'The `break` leaves the loop at the first digit: the boxes after it are never reached again.')
    add('counter-wrong', 'The counter mistake, run (12.7)', MORE['counter-wrong'], [['TSH-BLU-M-0499'], ['0499-TSH']],
        'section 12.7, Common mistake', '12.7', '`digits = 0` inside the loop runs on every iteration.')
    add('ncert-reverse', "NCERT's reverse by negative positions (12.7)", MORE['ncert-reverse'], [['BLUE'], ['Riya']],
        'NCERT Program 8-3, our words', '12.7', '`i` runs −1, −2, … down to `-len(s)`, so `s[i]` is the string backwards.')
    # ---------------- 12.9 (O13): the seven printed programs (and the order form)
    for lab, key, title, more in (
            ('transform.py', 'transform', 'Transform each character (12.9, `transform.py`)', [['a9 Z!']]),
            ('stats.py', 'stats', 'Count each kind of character (12.9, `stats.py`)', [['Size 42, 2 shirts!']]),
            ('vowels.py', 'vowels', 'Vowels and consonants (12.9, `vowels.py`)', [['AEIOU 123']]),
            ('words.py', 'words', 'Count the words (12.9, `words.py`)', [['   '], ['Cap']]),
            ('reverse.py', 'reverse', 'Reverse a string with a loop (12.9, `reverse.py`)', [['Riya']]),
            ('reverse2.py', 'reverse2', 'Reverse by negative positions, Way 2 (12.9, `reverse2.py`)', [['Riya']]),
            ('palindrome1.py', 'palindrome1', 'Palindrome by a slice (12.9, `palindrome1.py`)', [['Shirt']]),
            ('palindrome2.py', 'palindrome2', 'Palindrome by two positions (12.9, `palindrome2.py`)', [['shirt'], ['noon']]),
            ('order.py', 'order', 'The order form (12.9, `order.py`)', [['Aman', '12345 67890', 'FLAT20', 'JNS-BLK-L-1299']])):
        add(key, title, block(lab), [fence_input(lab)] + more, 'section 12.9', '12.9')
    # ---------------- nine more programs (BM10) and NCERT's problems (O13)
    add('word-vowels', 'Count the vowels in each word', MORE['word-vowels'], [['Two blue shirts'], ['Sky  is  blue']],
        'online', '12.9')
    add('positions-of', 'Every position where a character occurs', MORE['positions-of'], [['banana', 'a'], ['banana', 'z']],
        'online', '12.9')
    add('double', 'Double each character', MORE['double'], [['Hi5!'], ['']], 'online', '12.9')
    add('alternate', 'Capitals at every other position', MORE['alternate'], [['fashion'], ['ab']], 'online', '12.9')
    add('has-zero', 'Does the number contain a 0?', MORE['has-zero'], [['2026'], ['1999']], 'online', '12.9')
    add('mask', 'Hide a phone number but its last four digits', MORE['mask'], [['9876543210'], ['98765'], ['98765 43210']],
        'online', '12.9')
    add('pin', 'Pick out a 6-digit PIN code', MORE['pin'], [['Flat 12, Sector 62, Noida 201301'], ['Flat 12, Noida']],
        'online', '12.9')
    add('find-count', 'Count a substring with a `find()` loop', MORE['find-count'], [['banana', 'an'], ['banana', 'ana'],
        ['banana', 'x']], 'online', '12.9')
    add('ncert-1', "NCERT problem 1: count the characters of lines of text", MORE['ncert-1'],
        [['Riya ordered 2 shirts.', 'Size M, price 499!', ''], ['']], 'NCERT problem 1, our words', '12.9')
    # ---------------- the challenge (O17)
    add('secret', 'The secret code: shift every letter', MORE['secret'], [['Meet at 5', '3'], ['Phhw dw 5', '-3'],
        ['xyz XYZ', '2']], 'online, Challenge', 'C')
    add('consonants', 'The longest run of consonants', MORE['consonants'], [['Strengths'], ['aeiou'], ['rhythm']],
        'online, Challenge', 'C')
    # ---------------- the short programs of 12.1-12.6 and 12.8 (book v6, O-E of plan v6-1): one straight column each
    for lab, key, sec in DEMOS:
        add(key, f'{lab} ({sec})', block(lab), [fence_input(lab)], f'section {sec}', sec)
    # ---------------- the questions (O14)
    add('cy-even', 'Check yourself 12.7 (1): the characters at even positions', block('Even positions'), [[]],
        'Check yourself, 12.7', 'Q')
    for lab, title, more in (('Q5', 'Q5: slices and methods of "Cbse2026"', []),
                             ('Q6', 'Q6: a new string built in three ways', []),
                             ('Q7', 'Q7: every vowel replaced by *', [['AEIOU xyz']]),
                             ('Q8', 'Q8: how many times a character appears', [['shirts', 'z']]),
                             ('Q9', 'Q9: each letter moved to the next one', []),
                             ('Q10', 'Q10: two characters of every second position', []),
                             ('Q12', 'Q12: even positions, then odd positions', [['Riya'], ['']]),
                             ('Q13', 'Q13: forward and backward positions', [['Hi!']]),
                             ('Q16', 'Q16: the first letter of every word a capital', [["riya's blue cap"]]),
                             ('Q17', 'Q17: delete every copy of a character', [['banana', 'z']]),
                             ('Q18', 'Q18: the sum of the digits', [['no digits']]),
                             ('Q19', 'Q19: every blank a hyphen, two ways', [['one']]),
                             ('Q20', 'Q20: words that start with a capital', [['riya ordered a Cap']]),
                             ('Q21', 'Q21: strong or weak password', [['save2026x'], ['Save1']]),
                             ('Q23', 'Q23: capitals, small letters, digits and words', [['ABC def 12']])):
        typed = fence_input(lab)
        add(lab.lower(), title, block(lab), [typed] + more, lab, 'Q')
    # 26 Dec 2026 (website for v51, W3): Q24, new in print in v51 (label initials.py).
    add('q24', 'Q24: the initials of a full name', block('initials.py'), [fence_input('initials.py'), ['Aman']], 'Q24', 'Q')
    return ITEMS


def verify(item):
    """Every box has a line; for every example the flowchart's run prints what Python prints and stops with the same error."""
    n = 0
    for x in item.algo.nodes:
        if x.kind not in ('start', 'stop'):
            assert x.num in item.lines, (item.key, 'box without a line', x.num)
            n += 1
    for typed in item.examples:
        boxes, text, err, stop_box = walk(item, typed)
        out, perr = run_py(item.program, typed)
        assert text == out, (item.key, typed, text, out)
        assert (err or '') == perr, (item.key, typed, err, perr)
        n += 1
    return n


def draw(item, typed=None):
    """The flowchart with the path of `typed` (default: the first example) in orange."""
    a = copy.copy(item.algo)
    typed = item.path if typed is None else typed
    a.name = 'c12-web-' + item.key + '-path'
    boxes, _, _, _ = walk(item, typed)
    p, wd, ht = a.draw(IMG, path=boxes)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return a, p


if __name__ == '__main__':
    total = 0
    for it in items().values():
        total += verify(it)
        draw(it)
    print(len(ITEMS), 'flowcharts;', total, 'checks')
