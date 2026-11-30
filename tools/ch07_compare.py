"""Chapter 7 online page 0710 "Compare: types in Python, Java and JavaScript" (30 Nov 2026; online plan
ch07-online-plan-v9-1.md, O2; BOOK-METHOD 6.14: other languages in words in print, their code online).
Every Python output is made by running Python; every Java program is compiled and run with the JDK found on the PATH
(javac, java; Java 17 on Anurag's laptop, 21 on the toshiba computer); every JavaScript line is run with Node.js.
C is described in words only (no C compiler on these computers).
Run from the repository root:  python tools/ch07_compare.py"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
JAVAC, JAVA, NODE = shutil.which('javac'), shutil.which('java'), shutil.which('node')
assert JAVAC and JAVA and NODE, 'needs javac, java and node on the PATH'
checks = 0


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def py(src):
    p = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True, encoding='utf-8')
    return p.stdout.rstrip('\n') if p.returncode == 0 else (p.stdout + p.stderr.strip().split('\n')[-1]).strip()


def java(body):
    """Compile and run a Java main() body; return its output, or the compiler's first error, or the runtime error."""
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'Main.java'
        f.write_text('public class Main {\n    public static void main(String[] args) {\n' +
                     ''.join(f'        {l}\n' for l in body.split('\n')) + '    }\n}\n', encoding='utf-8')
        c = subprocess.run([JAVAC, str(f)], capture_output=True, text=True, cwd=d)
        if c.returncode:
            msg = c.stderr.split('\n')[0].split('error: ', 1)[1]
            return 'compile error: ' + msg.replace(': ', ':\n  ', 1)      # two lines, so the box is not too wide
        r = subprocess.run([JAVA, '-cp', d, 'Main'], capture_output=True, text=True)
        if r.returncode:
            first = [l for l in r.stderr.split('\n') if 'Exception' in l][0]
            return (r.stdout + 'run-time error: ' + first.split(': ', 1)[0].split()[-1].split('.')[-1]).strip()
        return r.stdout.rstrip('\n')


def js(src):
    r = subprocess.run([NODE, '-e', src], capture_output=True, text=True)
    return r.stdout.rstrip('\n')


def fence(lang, code):
    return f'```{lang}\n{code}\n```\n'


def three(py_src, java_src, js_src, py_out, java_out, js_out):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{fence("python", py_src)}\n{fence("text", py_out)}'
            f'</div>\n\n<div markdown>\n**Java**\n\n{fence("java", java_src)}\n{fence("text", java_out)}</div>\n\n'
            f'<div markdown>\n**JavaScript**\n\n{fence("javascript", js_src)}\n{fence("text", js_out)}</div>\n\n</div>\n\n')


def main():
    t = ('# Compare: types in Python, Java and JavaScript\n\n*Chapter 7 · Compare. Chapter 7 compares Python with other '
         'languages in words: Java\'s fixed types and its 32-bit int, `true` in small letters, `null`. Here the same '
         'small programs are run in all three languages, so you can see the difference for yourself. You do not need to '
         'learn Java or JavaScript for the exam.*\n\n')
    v = java('System.out.println(System.getProperty("java.version"));')
    ok(v[:2].isdigit())

    # 1. a name's type
    p1, j1, s1 = 'sales = 45\nsales = "Alice"\nprint(sales)', 'int sales = 45;\nsales = "Alice";', 'let sales = 45;\nsales = "Alice";\nconsole.log(sales);'
    po, jo, so = py(p1), java(j1), js(s1)
    ok(po == 'Alice' and jo.startswith('compile error: incompatible types') and so == 'Alice', (po, jo, so))
    t += ('## 1. Can a name change its type?\n\nIn Java you **declare** the type of a name before you use it, and it can '
          'hold only that type for ever (static typing, section 6.7). Python and JavaScript tie a name to any value.\n\n'
          + three(p1, j1, s1, po, jo, so) +
          'Java refuses the program before it runs: the compiler checks the types. Python and JavaScript accept it.\n\n')

    # 2. the size of an int
    p2 = 'big = 2147483647\nprint(big + 1)'
    j2 = 'int big = 2147483647;\nSystem.out.println(big + 1);'
    s2 = 'let big = 9007199254740992;\nconsole.log(big + 1);'
    po, jo, so = py(p2), java(j2), js(s2)
    ok(po == '2147483648' and jo == '-2147483648' and so == '9007199254740992', (po, jo, so))
    t += ('## 2. How big can a whole number be?\n\nA Java `int` is kept in 32 bits. Add 1 to the largest one, and it '
          '**overflows**: it rolls over to the most negative number (section 7.3). Python\'s `int` simply grows. '
          'JavaScript keeps every number as a float (64 bits), so above 2⁵³ = 9 007 199 254 740 992 it can no longer '
          'tell neighbouring whole numbers apart: adding 1 changes nothing.\n\n' + three(p2, j2, s2, po, jo, so) +
          'C behaves like Java here: an ordinary `int` has a fixed size, and going past its largest value goes wrong.\n\n')

    # 3. 0.1 + 0.2
    p3, j3, s3 = 'print(0.1 + 0.2)', 'System.out.println(0.1 + 0.2);', 'console.log(0.1 + 0.2);'
    po, jo, so = py(p3), java(j3), js(s3)
    ok(po == jo == so == '0.30000000000000004', (po, jo, so))
    t += ('## 3. Is 0.1 + 0.2 a Python problem?\n\nNo. All three languages store a float in the same 64-bit binary form '
          '(a world standard, IEEE 754), so all three give the same answer (section 7.3):\n\n'
          + three(p3, j3, s3, po, jo, so))

    # 4. true and false
    p4, j4, s4 = 'ok = True\nprint(ok)', 'boolean ok = True;', 'let ok = True;'
    po, jo = py(p4), java(j4)
    sr = subprocess.run([NODE, '-e', s4], capture_output=True, text=True)
    so = 'run-time error: ReferenceError: True is not defined' if 'ReferenceError' in sr.stderr else sr.stdout.strip()
    ok(po == 'True' and jo.startswith('compile error: cannot find symbol') and so.startswith('run-time error: ReferenceError'),
       (po, jo, so))
    t += ('## 4. True or true?\n\nPython writes its two Boolean values with capital letters; Java and JavaScript write '
          '`true` and `false` in small letters. So `True` in Java or JavaScript is just an unknown name, as `true` is in '
          'Python (section 7.4):\n\n' + three(p4, j4, s4, po, jo, so))

    # 5. no value
    p5 = 'eve_sales = None\nprint(eve_sales)\nprint(eve_sales + 1)'
    j5 = 'Integer eveSales = null;\nSystem.out.println(eveSales);\nSystem.out.println(eveSales + 1);'
    s5 = 'let eveSales = null;\nconsole.log(eveSales);\nconsole.log(eveSales + 1);'
    po, jo, so = py(p5), java(j5), js(s5)
    ok(po.startswith('None\nTypeError') and jo.startswith('null\nrun-time error: NullPointerException') and so == 'null\n1',
       (po, jo, so))
    t += ('## 5. A value that is not there\n\nPython has `None`; Java and JavaScript have `null` (and SQL has NULL, Class '
          'XII). What happens when you calculate with "no value"?\n\n' + three(p5, j5, s5, po, jo, so) +
          'Python and Java both stop, with an error. JavaScript quietly treats `null` as 0 and prints 1: the kind of '
          'silent mistake that made the owner\'s average wrong in section 7.4.\n\n')

    # 6. changing one letter of a string
    p6 = 'name = "Alice"\nname[0] = "a"\nprint(name)'
    j6 = 'String name = "Alice";\nname[0] = \'a\';'
    s6 = 'let name = "Alice";\nname[0] = "a";\nconsole.log(name);'
    po, jo, so = py(p6), java(j6), js(s6)
    ok(po.startswith('TypeError') and jo.startswith('compile error: array required') and so == 'Alice', (po, jo, so))
    t += ('## 6. Can one letter of a string be changed?\n\nIn all three languages a string is **immutable** (section '
          '7.6). The difference is how each one tells you:\n\n' + three(p6, j6, s6, po, jo, so) +
          'Python stops with a clear `TypeError`; Java refuses the program before it runs; JavaScript says nothing and '
          'leaves the string unchanged, so the mistake may go unnoticed.\n\n')

    t += '''## The six differences in one table

| Question | Python | Java | JavaScript |
|---|---|---|---|
| Can a name change its type? | Yes (dynamic typing) | No: the type is declared | Yes |
| Largest whole number | None: an int grows | 2 147 483 647 for an `int` (then it overflows) | Exact only up to 2⁵³ |
| 0.1 + 0.2 | 0.30000000000000004 | The same | The same |
| The Boolean values | `True`, `False` | `true`, `false` | `true`, `false` |
| "No value" | `None` | `null` | `null` (and `undefined`) |
| Changing a letter of a string | Refused: `TypeError` | Refused before the program runs | Silently ignored |

---

*Every program on this page was run: Python ''' + sys.version.split()[0] + ''', Java ''' + v + ''' (compiled with javac), and
Node.js ''' + js('console.log(process.versions.node)') + '''.*
'''
    (D / 'compare-types-in-java-and-javascript.md').write_text(t, encoding='utf-8')
    print(f'wrote compare-types-in-java-and-javascript.md; {checks} checks')


if __name__ == '__main__':
    main()
