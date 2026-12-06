"""Chapter 16 online pages: what every generator shares (5 Dec 2026; adapted from ch15_common.py). Pages go to
book/unit-2/016-ch16-python-modules/. Every output and every error message is made here by running Python (a fresh
interpreter for each program). A program that uses random is run with random.seed(SEED) first, as the printed runs are
(seed=16), so every run shown can be checked; a program may bring files of its own (a module such as store_info.py)."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-2' / '016-ch16-python-modules'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch16'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch16-python-modules'
PYV = sys.version.split()[0]
FOOT = (f'\n---\n\n*Every output and every error message on this page was made by running Python {PYV}; every run of a '
        f'program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*\n')
checks = [0]
SYNTAX_KINDS = ('SyntaxError', 'IndentationError', 'TabError')
SEED = 16


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 16 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def uses_random(src):
    return re.search(r'\b(import random|from random import)', src) is not None


def _tidy(stderr):
    """Show program.py as on a student's screen, and drop the frames of the runner."""
    s = re.sub(r'File "[^"]*[\\/](program|[a-z_]+)\.py"', lambda m: f'File "{m.group(1)}.py"', stderr)
    lines = s.split('\n')
    out = []
    skip = False
    for ln in lines:
        if ln.startswith('  File "run.py"') or ln.startswith('  File "<frozen runpy>"'):
            skip = True
            continue
        if skip and ln.startswith('    '):
            continue
        skip = False
        out.append(ln)
    return '\n'.join(out)


def _run(src, typed, echo, seed, extra=None):
    pre = ''
    if seed is not None and uses_random(src):
        pre += f'import random as _r\n_r.seed({seed})\n'
    if echo:
        pre += ('import builtins as _b\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n    print(v)\n'
                '    return v\n_b.input = _echo\n')
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        for name, text in (extra or {}).items():
            (Path(d) / name).write_text(text, encoding='utf-8')
        (Path(d) / 'run.py').write_text(pre + 'import runpy\nrunpy.run_path("program.py", run_name="__main__")\n',
                                        encoding='utf-8')
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', 'run.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=120)
    return r.stdout, _tidy(r.stderr)


def run_file(src, typed=(), echo=True, seed=SEED, extra=None):
    """(screen, stderr) of program.py. With echo, each input() prompt is followed by what was typed, as on the
    screen. extra: other files beside it (name -> text)."""
    return _run(src, typed, echo, seed, extra)


def traceback_of(src, typed=(), seed=SEED, extra=None):
    """(stdout, stderr) of program.py, inputs not echoed."""
    return _run(src, typed, False, seed, extra)


def last_line(stderr):
    ls = stderr.strip().splitlines()
    return ls[-1] if ls else ''


def error_line_no(stderr):
    ns = re.findall(r'File "program\.py", line (\d+)', stderr)
    return int(ns[-1]) if ns else None


def outcome(src, typed=()):
    """(kind, screen, message, line): kind is 'syntax', 'run-time' or 'none' (the program ended normally)."""
    out, err = traceback_of(src, typed)
    msg = last_line(err)
    if not msg:
        return 'none', out, '', None
    kind = 'syntax' if msg.split(':')[0] in SYNTAX_KINDS else 'run-time'
    return kind, out, msg, error_line_no(err)


def message_of(line_or_src, extra=None):
    """The last line of the error a short program gives (it must give one)."""
    _, err = traceback_of(line_or_src if line_or_src.endswith('\n') else line_or_src + '\n', extra=extra)
    m = last_line(err)
    ok(m != '', f'{line_or_src!r} gave no error')
    return m


def screen(src, typed=(), seed=SEED, extra=None):
    """What the screen shows (prompts and typed values) and the error's last line, or ''."""
    out, err = run_file(src if src.endswith('\n') else src + '\n', typed, seed=seed, extra=extra)
    return out, last_line(err)


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def numbered(src):
    ls = src.rstrip('\n').split('\n')
    return '\n'.join(f'{i:>2}  {ln}' for i, ln in enumerate(ls, 1))


def cell(s):
    return s.replace('|', '\\|')


def c(s):
    """Inline code safe in a table cell."""
    s = s.replace('|', '\\|')
    return f'`` {s} ``' if '`' in s else f'`{s}`'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def sometimes_box(md):
    return ('<div class="syl-box syl-box--sometimes" markdown="1">\n<p class="syl-box__label">Sometimes asked</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def chapter_md():
    """The newest printed chapter, ch16-python-modules-vN.md."""
    v = max(CH.glob('ch16-python-modules-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


def run(src, seed=SEED):
    """stdout of a short program run by a fresh Python (it must not fail)."""
    out, err = traceback_of(src if src.endswith('\n') else src + '\n', seed=seed)
    ok(err == '', (src, err))
    return out


def val(expr, setup='import math, random, statistics'):
    """repr of an expression's value, as the shell shows it, made by a fresh Python."""
    return run(f'{setup}\nprint(repr({expr}))').rstrip('\n')


def evals(setup, exprs):
    """For each expression, what Python gives after `setup`: ('value', repr) or ('error', 'Name: message'). One fresh
    Python for the whole list."""
    prog = (setup + '\nimport json as _j\n_r = []\nfor _e in ' + repr(list(exprs)) + ':\n    try:\n'
            '        _r.append(["value", repr(eval(_e))])\n    except Exception as _x:\n'
            '        _r.append(["error", type(_x).__name__ + ": " + str(_x)])\nprint(_j.dumps(_r))\n')
    out = run(prog, seed=None)
    return [tuple(x) for x in json.loads(out)]


def shown(r):
    return c(r[1]) if r[0] == 'value' else f'error: {c(r[1])}'


def table(setup, exprs, head=('Expression', 'Python gives')):
    rs = evals(setup, exprs)
    return (f'| {head[0]} | {head[1]} |\n|---|---|\n' + ''.join(f'| {c(e)} | {shown(r)} |\n' for e, r in zip(exprs, rs))
            + '\n'), rs
