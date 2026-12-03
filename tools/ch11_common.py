"""Chapter 11 online pages: what every generator shares (3 Dec 2026). Pages go to book/unit-2/011-ch11-errors-and-debugging/.
Every output and every error message is made here by running Python (a fresh interpreter for each program)."""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-2' / '011-ch11-errors-and-debugging'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch11'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch11-errors-and-debugging'
PYV = sys.version.split()[0]
FOOT = f'\n---\n\n*Every output and every error message on this page was made by running Python {PYV}.*\n'
checks = [0]
SYNTAX_KINDS = ('SyntaxError', 'IndentationError', 'TabError')


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 11 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def _tidy(stderr):
    """Python names a file with a syntax error by its full path: show program.py, as on a student's screen."""
    return re.sub(r'File "[^"]*program\.py"', 'File "program.py"', stderr)


def run_file(src, typed=(), echo=True):
    """Run src as program.py in a fresh Python. Returns (screen, stderr). With echo, each input() prompt is followed by
    what was typed, as on the screen."""
    pre = ''
    if echo:
        pre = ('import builtins as _b\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n    print(v)\n'
               '    return v\n_b.input = _echo\n')
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        (Path(d) / 'run.py').write_text(pre + 'import runpy\nrunpy.run_path("program.py", run_name="__main__")\n'
                                        if echo else src, encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', 'run.py' if echo else 'program.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=20)
    return r.stdout, _tidy(r.stderr)


def traceback_of(src, typed=()):
    """The traceback exactly as Python prints it for program.py run directly (no echo of inputs)."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', 'program.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=20)
    return r.stdout, _tidy(r.stderr)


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


def message_of(line_or_src):
    """The last line of the error a short program gives (it must give one)."""
    _, err = traceback_of(line_or_src if line_or_src.endswith('\n') else line_or_src + '\n')
    m = last_line(err)
    ok(m != '', f'{line_or_src!r} gave no error')
    return m


def screen(src, typed=()):
    """What the screen shows (prompts and typed values) and the error's last line, or ''."""
    out, err = run_file(src if src.endswith('\n') else src + '\n', typed)
    return out, last_line(err)


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def numbered(src):
    ls = src.rstrip('\n').split('\n')
    return '\n'.join(f'{i:>2}  {ln}' for i, ln in enumerate(ls, 1))


def cell(s):
    """Text for a table cell: code in backticks, | escaped."""
    return s.replace('|', '\\|')


def c(s):
    """Inline code safe in a table cell (backticks inside are avoided by using double backticks)."""
    s = s.replace('|', '\\|')
    return f'`` {s} ``' if '`' in s else f'`{s}`'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def further_box(md):
    """H5: a further-study part inside an exam page (Anurag, 3 Dec 2026)."""
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')
