"""Chapter 11: every flowchart of the online pages, made from its Python program (3 Dec 2026; online plan
ch11-online-plan-v4-1.md, O-D approved: the programs of the text on their section pages, the questions' on O11, none for a
program that never runs because of a syntax error).

The drawing and the box-by-box run are Chapter 10's (tools/ch10_flow.py: Builder, walk). What is new here: a program may
stop with a RUN-TIME ERROR (that is what Chapter 11 is about). Then
  * walk() stops at the box whose line fails and gives the error's last line;
  * that must be exactly the error a fresh Python gives for the same inputs, and the text printed before it the same;
  * the orange path ends at that box, and the page says "Python stops here".
Programs of the book are taken from the printed chapter (the newest ch11-errors-and-debugging-vN.md) by their label, with
the underline marks of the corrections removed.
Used by tools/ch11_pages.py (section pages) and tools/ch11_qflow.py (O11). Run:  python tools/ch11_flow.py"""
import copy
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch11-errors-and-debugging'
_V = max(CH.glob('ch11-errors-and-debugging-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
MD = _V.read_text(encoding='utf-8')
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch11'
IMG.mkdir(parents=True, exist_ok=True)


def blocks(label):
    """Every fenced python block of the chapter whose fence has label=<label> (in order), marks removed."""
    out = []
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            out.append(m.group(2).replace('⟦', '').replace('⟧', '') + '\n')
    assert out, label
    return out


def block_after(text, label):
    """The first block labelled <label> after the place where <text> appears in the chapter."""
    i = MD.index(text)
    m = re.search(r'```python \{[^}]*label=' + re.escape(label) + r'\}\n(.*?)\n```', MD[i:], re.S)
    assert m, (text, label)
    return m.group(1).replace('⟦', '').replace('⟧', '') + '\n'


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
    b = F10.Builder('c11-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def walk(item, typed):
    """Box by box with Chapter 10's walk; on an error, the box that failed is the last of the path."""
    al, stream, env, text, boxes = item.algo, list(typed), {}, '', []

    def _input(prompt=''):
        if not stream:
            raise EOFError('EOF when reading a line')
        return stream.pop(0)
    g = {'input': _input}
    n = 1
    for _ in range(3000):
        x = al.node(n)
        boxes.append(x.num)
        nxt = x.next
        try:
            if x.kind == 'stop':
                return boxes, text, None, None
            if x.kind == 'input':
                for v in x.reads:
                    env[v] = F10.conv(item.kinds.get(v, 'str'), stream.pop(0))
            elif x.kind == 'process':
                exec(x.do, g, env)
            elif x.kind == 'output':
                text += str(eval(x.show, g, env)) + getattr(x, 'end', '\n')
            elif x.kind == 'decision':
                nxt = x.yes if bool(eval(x.test, g, env)) else x.no
        except Exception as e:  # noqa: BLE001
            return boxes, text, f'{type(e).__name__}: {e}', x.num
        n = nxt
    raise AssertionError((item.key, 'too many steps'))


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 11.3
    add('percent', 'The percentage calculator (11.3): a letter typed for a digit', blocks('A letter typed for a digit')[0],
        [['4o'], ['40']], 'section 11.3', '11.3',
        'With 4o the path ends at box 3: int() cannot make a number of "4o", so Python stops there; with 40 it reaches Stop.')
    add('noclass', 'A class with no students (11.3): the error in the untested branch', blocks('A class with no students')[0],
        [['0', '0'], ['40', '2400'], ['20', '900']], 'section 11.3', '11.3',
        'Only the No branch of the decision divides; it fails only when students is 0.')
    # ---------------- 11.4
    add('marks3', 'Three test marks added (11.4): joined, not added', blocks('Three test marks added')[0],
        [['45', '38', '50']], 'section 11.4', '11.4', 'input() gives strings, so + joins them.')
    marks_fixed = ('t1 = int(input("Test 1: "))\nt2 = int(input("Test 2: "))\nt3 = int(input("Test 3: "))\n'
                   'print("Total:", t1 + t2 + t3)\n')
    add('marks3-fixed', 'Three test marks added, corrected (11.4)', marks_fixed, [['45', '38', '50']], 'section 11.4', '11.4',
        'int() round every input(): the total is 133.')
    add('sum1n', 'Meant to add 1 to n (11.4): one short', blocks('Meant to add 1 to n')[0], [['4'], ['1'], ['5']],
        'section 11.4', '11.4', 'range(1, n) stops before n: 4 is never added.')
    add('sum1n-fixed', 'Meant to add 1 to n, corrected (11.4)', blocks('Meant to add 1 to n')[0].replace('range(1, n)', 'range(1, n + 1)'),
        [['4'], ['1'], ['5']], 'section 11.4', '11.4', 'range(1, n + 1): 10 for n = 4.')
    # ---------------- 11.5
    three = blocks('One program, three mistakes')[0]
    add('three', 'One program, three mistakes (11.5): run 3, after the two names are corrected',
        three.replace('prise', 'price').replace('Print', 'print'), [[]], 'section 11.5', '11.5',
        'No message, but 10 * "5" repeats the string ten times: a logical error.')
    add('three-fixed', 'One program, three mistakes (11.5): all three corrected',
        three.replace('prise', 'price').replace('Print', 'print').replace('price = "5"', 'price = 5'), [[]],
        'section 11.5', '11.5', 'price is a number: Total: 50.')
    # ---------------- 11.6
    add('line2', 'The mistake is on line 2 (11.6)', blocks('The mistake is on line 2')[0], [['3', '450', '1200', '799'], ['0']],
        'section 11.6', '11.6', 'count stays 0, so the division in box 7 fails although the mistake is in box 2.')
    add('line2-fixed', 'The mistake is on line 2, corrected (11.6)', blocks('The mistake is on line 2')[0].replace('count = 0', 'count = items'),
        [['3', '450', '1200', '799'], ['2', '100', '300']], 'section 11.6', '11.6', 'count = items: the average is printed.')
    # ---------------- 11.8 worked examples (corrected programs: the given ones never run, they have syntax errors)
    corrected = blocks('Corrected')
    add('we1', 'Worked example 1 (11.8): even or odd, corrected', corrected[0], [['7'], ['10']], 'section 11.8, Worked example 1', '11.8')
    add('we2', 'Worked example 2 (11.8): the sum of 1 to 5, corrected', corrected[1], [[]], 'section 11.8, Worked example 2', '11.8')
    add('we3', 'Worked example 3 (11.8): the cost of 3 shirts, corrected', corrected[2], [['499'], ['1299.5']],
        'section 11.8, Worked example 3', '11.8')
    # ---------------- questions (O11)
    add('q-ec', 'Exam Corner, rewrite: pass or fail, corrected', corrected[3], [['33'], ['32']], 'Exam Corner', 'Q')
    add('q5', 'Q5: the even numbers up to n, corrected', corrected[4], [['4'], ['1'], ['7']], 'Q5', 'Q')
    add('q6', 'Q6: the bills until 0, corrected', corrected[5], [['450', '1200', '0'], ['0']], 'Q6', 'Q')
    m = re.search(r'\*\*Q7\.\*\*.*?```python \{lines norun\}\n(.*?)\n```', MD, re.S)
    q7 = m.group(1) + '\n'
    add('q7', 'Q7: as given (average and ratio)', q7, [['450', '1200'], ['6', '0']], 'Q7', 'Q')
    add('q7-fixed', 'Q7: corrected', q7.replace('a + b / 2', '(a + b) / 2').replace(
        'print("Ratio:", a / b)', 'if b != 0:\n    print("Ratio:", a / b)'), [['450', '1200'], ['6', '0']], 'Q7', 'Q')
    add('q8', 'Q8: the largest until 0, as written', blocks('As written')[0], [['9', '4', '2', '0'], ['4', '9', '12', '0']], 'Q8', 'Q')
    add('q8-fixed', 'Q8: the largest until 0, corrected', corrected[6], [['9', '4', '2', '0'], ['4', '9', '12', '0']], 'Q8', 'Q')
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
        if perr:
            assert err == perr, (item.key, typed, err, perr)
            # the box where the flowchart stops holds the line where Python stops
            line = int(re.search(r'line (\d+)', run_trace(item.program, typed)).group(1))
            assert stop_box is not None and line in item.lines[stop_box], (item.key, typed, stop_box, line)
        else:
            assert err is None, (item.key, typed, err)
        n += 1
    return n


def run_trace(program, typed):
    src = re.sub(r'input\("[^"]*"\)', 'input()', program)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], input=''.join(s + '\n' for s in typed),
                       capture_output=True, text=True, encoding='utf-8', timeout=20)
    return [ln for ln in r.stderr.splitlines() if 'line ' in ln][-1]


def draw(item, typed=None):
    """The flowchart with the path of `typed` (default: the first example) in orange."""
    a = copy.copy(item.algo)
    typed = item.path if typed is None else typed
    a.name = 'c11-web-' + item.key + '-path'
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
