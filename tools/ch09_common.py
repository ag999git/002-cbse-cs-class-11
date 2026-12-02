"""Chapter 9 online pages: what every generator shares (2 Dec 2026). Pages go to book/unit-2/009-ch09-conditional-statements/."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-2' / '009-ch09-conditional-statements'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch09'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch09-conditional-statements'
PYV = sys.version.split()[0]
FOOT = f'\n---\n\n*Every output on this page was made by running Python {PYV}.*\n'
checks = [0]


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 9 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def run_script(src, stdin=''):
    """A fresh Python: (stdout, last line of stderr). Prompts of input() are shown with the typed value, as on screen."""
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True,
                       encoding='utf-8', input=stdin)
    err = r.stderr.strip().splitlines()
    return r.stdout, (err[-1] if err else '')


def screen(src, typed=()):
    """What the screen shows: each input() prompt followed by what was typed, then the printed lines."""
    pre = ('import builtins\n_in = builtins.input\n'
           'def input(prompt=""):\n    v = _in()\n    print(prompt + v)\n    return v\n')
    out, err = run_script(pre + src, ''.join(t + '\n' for t in typed))
    return out, err


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def program(src, typed=(), label='Output'):
    """A program and its output (run here); it must not stop with an error."""
    out, err = screen(src, typed)
    ok(err == '', f'{src!r} gave {err}')
    return code(src) + f'\n*{label}' + (f' (typed: {", ".join(typed)})' if typed else '') + ':*\n\n' + code(out, 'text'), out


def shell(lines):
    """A shell session: each line in one namespace, its repr (or the error's last line) under it."""
    ns, out = {}, []
    for ln in lines:
        out.append('>>> ' + ln)
        try:
            v = eval(compile(ln, '<shell>', 'eval'), ns)
            if v is not None:
                out.append(repr(v))
        except SyntaxError:
            try:
                exec(compile(ln, '<shell>', 'exec'), ns)
            except SyntaxError as e:
                out.append(f'SyntaxError: {e.msg}')
            except Exception as e:  # noqa: BLE001
                out.append(f'{type(e).__name__}: {e}')
        except Exception as e:  # noqa: BLE001
            out.append(f'{type(e).__name__}: {e}')
    return code('\n'.join(out), 'pycon')


def error_of(src):
    """The last line of the error a program stops with (compile or run)."""
    _, err = run_script(src)
    ok(err != '', f'{src!r} did not stop')
    return err


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'
