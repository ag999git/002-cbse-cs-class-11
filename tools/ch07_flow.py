"""Chapter 7: the flowcharts of every program of the printed v17 (19 Dec 2026, from tools/ch06_flow.py; plan
01-all-chapters-of-cbse-11/ch07-data-types-input-output/ch07-online-plan-v17-1.md, O-C, approved "O-A to O-I approved,
build the online pages"; no printed code: linked from the section pages and the index).

Every ```python block of v17 that runs (21: 17 in the sections, 4 in the questions; the two `norun` rows of the
story panel are not programs); a program that reads input() is given the typed values of the book (input=16, 5|2.5) is drawn FROM the program:
  * one box per statement (a statement over several lines is one box, "Lines 1-3"); comment lines get no box (Python
    skips them), which the page says; print() is an output box, every other statement a process box;
  * each box says its line number, so the chart and the printed program use the same numbers;
  * the program is run by Python 3.12 (tools/ch07_trace_child.py): what every line tied and printed, and where Python
    stopped. A program that stops with an error has the box where Python stops drawn in orange, the boxes that ran
    in orange too, the rest grey; a SyntaxError stops Python before anything runs, so only the faulty box is orange;
  * the printed output and error box of v17 are compared with Python's, so the page cannot differ from the book;
  * algo_lib's check() (numbers, Start, Stop, reachable) and its crossing check run on every chart.
Writes book/unit-2/007-ch07-data-types-input-output/practice-flowcharts-of-the-programs.md and its pictures in
book/assets/images/ch07/flow/.  Run from the repository:  py -3.12 -X utf8 tools/ch07_flow.py"""
import ast
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
# 26 Dec 2026 (website for v51, W3): read the printed v51 (v17 + the v50 corrections + Q25-Q27); the name V17 is kept.
V17 = PROJECT / '01-all-chapters-of-cbse-11' / 'ch07-data-types-input-output' / 'ch07-data-types-input-output-v51.md'
CH = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07' / 'flow'
sys.path.insert(0, str(PROJECT / '50-tools'))
from algo_lib import Algo, Edge, Node  # noqa: E402

N_OK = 0
PAGE = 'practice-flowcharts-of-the-programs.md'


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + str(msg))
    N_OK += 1


def unq(s):
    return s[2:] if s.startswith('> ') else ('' if s == '>' else s)


def programs():
    """Every python block of v17: (number, section, title, code, printed output or None, printed error or None)."""
    lines = V17.read_text(encoding='utf-8').split('\n')
    sec, part, q, out = '', '', '', []
    i = 0
    while i < len(lines):
        s = unq(lines[i])
        m = re.match(r'^## (7\.\d)\b', s)
        if m:
            sec, part = m.group(1), ''
        if s.startswith('## Exam Corner') or s.startswith('## Quick practice') or s.startswith('## Questions with'):
            sec, part = 'Q', ''
        mq = re.match(r'^\*\*(Q\d+)\.\*\*', s)
        if mq:
            q = mq.group(1)
        m = re.match(r'^```python(.*)$', s)
        if m:
            opts = m.group(1)
            j, code = i + 1, []
            while not unq(lines[j]).startswith('```'):
                code.append(unq(lines[j])); j += 1
            k = j + 1
            while k < len(lines) and unq(lines[k]).strip() == '':
                k += 1
            printed_out = printed_err = None
            kind = unq(lines[k]).strip() if k < len(lines) else ''
            if kind in ('```output', '```error'):
                b, k2 = [], k + 1
                while not unq(lines[k2]).startswith('```'):
                    b.append(unq(lines[k2])); k2 += 1
                if kind == '```output':
                    printed_out = '\n'.join(b)
                else:
                    printed_err = '\n'.join(b)
            lab = re.search(r'label=([^}]*)', opts)
            label = lab.group(1).strip() if lab else ''
            if sec == 'Q':
                title = q if not label else (label if label.startswith('Q') else f'{q} {label}')
            else:
                title = label or 'A program'
            inp = re.search(r'input=([^\s}]+)', opts)
            if 'norun' in opts:
                i = j + 1
                continue
            out.append({'inputs': inp.group(1).split('|') if inp else [], 'sec': sec, 'title': title, 'code': '\n'.join(code).rstrip('\n'), 'out': printed_out,
                        'err': printed_err, 'opts': opts, 'answers': 'answers' in opts})
            i = j
        i += 1
    return out


def run(code, inputs):
    r = subprocess.run(['py', '-3.12', '-X', 'utf8', '-I', str(ROOT / 'tools' / 'ch07_trace_child.py')],
                       input=json.dumps({'code': code, 'inputs': inputs}), capture_output=True, text=True, encoding='utf-8', timeout=60)
    ok(r.returncode == 0, r.stderr)
    return json.loads(r.stdout)


def strip_comment(line):
    """The code of a line without its trailing comment (a # inside quotes stays)."""
    q, i = None, 0
    while i < len(line):
        c = line[i]
        if q:
            if c == q:
                q = None
        elif c in '"\'':
            q = c
        elif c == '#':
            return line[:i].rstrip()
        i += 1
    return line.rstrip()


def statements(code):
    """[(first line, last line, text, kind)] and the comment lines. kind: output, process, note (an unused string)."""
    lines = code.split('\n')
    comments = [n + 1 for n, s in enumerate(lines) if s.strip().startswith('#')]
    try:
        tree = ast.parse(code)
    except SyntaxError:
        tree = None
    res = []
    if tree:
        for st in tree.body:
            a, b = st.lineno, st.end_lineno
            text = '\n'.join(strip_comment(x) for x in lines[a - 1:b])
            if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'print':
                kind = 'output'
            elif isinstance(st, ast.Expr) and isinstance(st.value, ast.Constant) and isinstance(st.value.value, str):
                kind = 'note'
            elif isinstance(st, ast.Expr):
                kind = 'expr'
            elif isinstance(st, ast.Import):
                kind = 'import'
            else:
                kind = 'process'
            res.append((a, b, text, kind))
    else:
        for n, s in enumerate(lines, 1):
            if s.strip() and not s.strip().startswith('#'):
                t = strip_comment(s)
                res.append((n, n, t, 'output' if re.match(r'^[Pp]rint\(', t) else 'process'))
    return res, comments


def box_text(a, b, text, kind):
    where = f'Line {a}' if a == b else f'Lines {a}–{b}'
    if kind == 'note':
        body = '"""…""" a string\nthat is not used'
    else:
        flat = ' '.join(x.strip() for x in text.split('\n'))
        body = '\n'.join(textwrap.wrap(flat, 40, break_long_words=False, break_on_hyphens=False)) or flat
    return f'{where}\n{body}'


def chart(n, prog, sts, res):
    nodes, edges = [], []
    W = 2.45
    y = 0.0
    nodes.append(Node(1, 'start', 'Start', (0, y)))
    prev_h = 0.34
    for k, (a, b, text, kind) in enumerate(sts, start=2):
        t = box_text(a, b, text, kind)
        h = 0.26 + 0.15 * t.count('\n') + 0.12
        y -= prev_h / 2 + 0.32 + h / 2
        nodes.append(Node(k, 'output' if kind == 'output' else 'process', t, (0, y), next=k + 1,
                          size=(W + (0.15 if kind == 'output' else 0), h)))
        prev_h = h
    last = len(sts) + 2
    y -= prev_h / 2 + 0.32 + 0.17
    nodes.append(Node(last, 'stop', 'Stop', (0, y)))
    nodes[0].next = 2
    for x in nodes[:-1]:
        edges.append(Edge(x.num, x.next))
    al = Algo(f'c07-prog-{n:02d}', prog['title'], nodes, edges)
    ok(al.check(), al.name)
    ok(al.crossings() == [], al.name + ' crossings')
    # the orange path: the boxes that ran (an error program only)
    path = None
    if res['error']:
        el = res['error_line']
        stop_box = next(k for k, (a, b, _, _) in enumerate(sts, start=2) if a <= el <= b)
        path = [stop_box] if res['syntax'] else list(range(1, stop_box + 1))
    p, w, h = al.draw(IMG, style='plain', path=path)
    Path(str(p).replace('.png', '-grey.png')).unlink()
    return p, w, h


def says(names, text=''):
    # 26 Dec 2026 (website for v51): never print id() numbers (rule of 30 Nov): they differ on every run.
    parts = []
    for k, (r, t) in names.items():
        if 'id(' in text and t == 'int':
            parts.append(f'`{k}` is tied to an identity number ({t}; it differs on every run, so the book never prints it)')
        else:
            parts.append(f'`{k}` is tied to `{r}` ({t})')
    return '; '.join(parts)


def walk_rows(sts, res, comments):
    rows = []
    ran = {e['line']: e for e in res['events']}
    printed = {}
    for ln, txt in res.get('pieces', []):
        printed.setdefault(ln, []).append(txt)
    el = res['error_line'] if res['error'] else None
    for a, b, text, kind in sts:
        where = str(a) if a == b else f'{a}–{b}'
        lines_here = range(a, b + 1)
        ev = next((ran[x] for x in lines_here if x in ran), None)
        if el is not None and a <= el <= b:
            if res['syntax']:
                what = f'**Python finds the mistake here, before it runs any line:** `{res["error"]}`'
            else:
                what = f'**Python stops here:** `{res["error"]}`'
        elif res['syntax'] or ev is None:
            what = 'Never runs: ' + ('Python ran no line of the program.' if res['syntax']
                                      else 'Python stopped at an earlier line.')
        else:
            pieces = [p for x in lines_here for p in printed.get(x, [])]
            if kind == 'output':
                shown = ' then '.join('`' + p.rstrip('\n').replace('\n', ' ⏎ ') + '`' if p.strip() else '(an empty line)'
                                      for p in pieces)
                what = f'Prints {shown}'
            elif kind == 'note':
                what = 'Python makes the string and does nothing with it, so nothing is shown'
            elif kind == 'expr':
                what = 'Python works out the value and shows nothing: a script shows a value only with `print()`'
            elif kind == 'import':
                what = 'Loads the module, so its names can be used'
            elif ev['tied']:
                what = says(ev['tied'], text)
            else:
                what = 'Runs; no name changes'
        code = ' '.join(x.strip() for x in text.split('\n')).replace('|', '\\|')
        rows.append(f'| {where} | `{code}` | {what} |')
    return rows


SEC_TITLE = {'7.1': 'Functions: what they are and how to call one', '7.2': "Why data types? A store owner's questions",
             '7.3': 'Numbers: int, float and complex', '7.4': 'True, False and None',
             '7.5': 'Collections: a first look at str, list, tuple and dict', '7.6': 'Mutable and immutable types',
             '7.7': 'Output: print()', '7.8': 'Input: input()', '7.9': 'Type conversion',
             'Q': 'The questions at the end of the chapter'}


def build():
    progs = programs()
    # v51 (26 Dec 2026): 23 programs, Q26 (age.py) and Q27 added after the four question programs of v17
    ok(len(progs) == 23, len(progs))
    ok(sum(p['sec'] != 'Q' for p in progs) == 17 and sum(p['sec'] == 'Q' for p in progs) == 6)
    IMG.mkdir(parents=True, exist_ok=True)
    for f in IMG.glob('c07-prog-*.png'):
        f.unlink()
    t = ('# Practice: the flowcharts of the programs\n\n*Chapter 7 · Practice. The book prints every program of the '
         'chapter with its line numbers. This page draws each one as a flowchart whose boxes carry the same line '
         'numbers, and says line by line what Python did.*\n\n'
         '*Explained.* **The programs of Chapter 7 have no decisions and no loops, so each flowchart is one straight '
         'column: Python runs the lines one after another, from the first to the last.** One box is one statement; a '
         'statement written over several lines is one box. A comment line has no box, because Python skips it. '
         'An output box (a slanted box) is a `print()`; every other statement is a process box (a rectangle). '
         'Decisions (Chapter 9) and loops (Chapter 10) bring the diamonds and the arrows back.\n\n'
         '**When a program has an error,** the orange boxes are those Python ran, and the last orange box is the line '
         'where it stopped; the grey boxes never ran. A `SyntaxError` is found before anything runs, so only the box '
         'with the mistake is orange. A program that reads with `input()` is run with the values typed in the book, '
         'and its output shows them after the prompt, as the screen does. Every result on this page was made by running the program in Python 3.12, and '
         'every output and error is the same as the book\'s.\n\n')
    cur = None
    errors = 0
    stacked = []
    for n, prog in enumerate(progs, 1):
        if prog['sec'] != cur:
            cur = prog['sec']
            head = (f'Section {cur} {SEC_TITLE[cur]}' if cur != 'Q' else SEC_TITLE['Q'])
            t += f'## {head}\n\n'
        sts, comments = statements(prog['code'])
        res = run(prog['code'], prog['inputs'])
        # the page must say what the book says
        if prog['out'] is not None:
            ok(res['output'].rstrip('\n') == prog['out'].rstrip('\n'), (prog['title'], res['output'], prog['out']))
            ok(not res['error'], prog['title'])
        if prog['err'] is not None:
            ok(res['error'] and prog['err'].strip().endswith(res['error']), (prog['title'], res['error'], prog['err']))
        if prog['answers']:
            for line in prog['code'].split('\n'):
                ok(not res['error'], prog['title'])
        if res['error']:
            errors += 1
        p, w, h = chart(n, prog, sts, res)
        anchor = f'p{n:02d}'
        t += f'### {prog["title"]} {{ #{anchor} }}\n\n'
        listing = f'```python linenums="1"\n{prog["code"]}\n```'
        if res['error']:
            listing += f'\n\n**Python says:**\n\n```text\n{res["error"]}\n```'
        elif res['output']:
            listing += f'\n\n**Output:**\n\n```text\n{res["output"].rstrip()}\n```'
        else:
            listing += '\n\n**Output:** nothing is printed.'
        if comments:
            cl = ', '.join(map(str, comments))
            listing += (f'\n\n*Line{"s" if len(comments) > 1 else ""} {cl}: '
                        f'comment{"s" if len(comments) > 1 else ""}, so no box: Python skips '
                        f'{"them" if len(comments) > 1 else "it"}.*')
        px = round(w * 96 * 1.5)
        pic = f'![The flowchart of {prog["title"]}](../../assets/images/ch07/flow/{p.name}){{ width="{px}" }}'
        # 19 Dec 2026: a wide listing (a long line of code, output or error) takes the wider column of the grid and the
        # chart beside it shrank until its labels could not be read: such a program gets its chart under the listing
        widest = max(len(l) for l in listing.split('\n') if not l.startswith('*'))
        if widest > 40:
            t += f'{listing}\n\n{pic}\n\n'
            stacked.append(n)
        else:
            t += f'<div class="grid2" markdown>\n<div markdown>\n\n{listing}\n\n</div>\n<div markdown>\n\n{pic}\n\n</div>\n</div>\n\n'
        t += '| Line | The box | What Python does |\n|:-:|---|---|\n' + '\n'.join(walk_rows(sts, res, comments)) + '\n\n'
    print('charts under their listing (wide programs):', stacked)
    ok(errors == 4, f'{errors} error programs, 4 expected')
    ok('\t' not in t and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t), 'control characters')
    ok(not re.search(r'\b(BM|D|K|L|R|N|M|C|V|P|G|O)\d+\b', t), 'an internal code')
    ok('WhatsApp' not in t)
    (CH / PAGE).write_text(t.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', PAGE, len(progs), 'programs,', errors, 'with errors')


if __name__ == '__main__':
    build()
    print(N_OK, 'checks, 0 wrong')
