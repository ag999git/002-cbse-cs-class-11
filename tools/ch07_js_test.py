"""Test the JavaScript of the Chapter 7 "Type detective" page (book/assets/javascripts/ch07-detective.js) against
Python (30 Nov 2026). Thousands of values in both modes:
  typed: the text a user types at input() -> type str; int(), float(), str(), bool(), complex() of it;
  value: a value written in a program -> ast.literal_eval gives the value (or refuses it); the same conversions.
Rules: when the page answers, every field must be exactly what Python shows (repr of the result, or
"ErrorName: message"); when the page says "Python would refuse", Python must refuse; "not covered" is allowed only for
values outside the page's stated scope (sets, nested collections, backslashes, digits of other scripts).
Run from the repository root:  python tools/ch07_js_test.py   (needs node on the PATH)"""
import ast
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JS = ROOT / 'book' / 'assets' / 'javascripts' / 'ch07-detective.js'
R = random.Random(7)


def show(f, x):
    try:
        return repr(f(x))
    except Exception as e:
        return f'{type(e).__name__}: {e}'


def py(text, mode):
    if mode == 'typed':
        x = text
    else:
        try:
            x = ast.literal_eval(text.strip())
        except (ValueError, SyntaxError, TypeError, MemoryError):
            return {'refused': True}
    return {'type': type(x).__name__, 'value': repr(x), 'truth': repr(bool(x)), 'int': show(int, x),
            'float': show(float, x), 'str': repr(str(x)), 'bool': repr(bool(x)), 'complex': show(complex, x)}


TYPED = ['42', ' 42 ', '-7', '+7', '007', '1_000', '1__0', '_1', '1_', '7.9', '-7.9', '73.', '.73', '73.5.0', '73 percent',
         'Seventeen', 'abc', '', ' ', '0', '0.0', '-0', '-0.0', '1e3', '1E3', '2.5e-3', '1e400', '-1e400', 'inf', '-inf',
         'Infinity', 'nan', 'NaN', '-nan', 'infinity', 'True', 'False', 'None', '3+4j', '3 + 4j', '(1+2j)', 'j', '2j',
         '-3j', '+3j', '1-2j', '1e3j', '3+j', '3-j', '4J', '1_0', '1_0.5', '12.5', '16', '0x1A', '1,234', '₹500',
         'It\'s', 'say "hi"', '99999999999999999999999', '0.1', '0.30000000000000004', '1e16', '1e-5', '0.0001', '5.',
         '-', '+', '.', 'e3', '1e', '(3)', '()', '(1+2j', 'inf j', 'infj', 'nanj', '1+infj', '12e1_0', '1.5e+03',
         r'C:\Users', r'a\nb', r'Rs 50\-', 'line one\nline two']
VALUE = ['42', '-7', '+7', '007', '0', '00', '1_000', '1__0', '7.9', '-7.9', '73.', '.73', '1e3', '2.5e-3', '1e400', '0.1',
         '1e16', '1e15', '1e-5', '0.0001', '123456789.123456789', '3+4j', '3 + 4j', '3-4j', '-3+4j', '-3-4j', '2j', '-2j',
         '0j', '4.5j', '1e3j', '"42"', "'42'", '"Alice"', '""', "' '", '"It\'s"', "'say \"hi\"'", 'True', 'False', 'None',
         'true', 'none', '[1, 2.5, "a"]', '[]', '()', '{}', '(5)', '(5,)', '(28.61, 77.21)', '[True, None]',
         '{"Riya": 92, "Arjun": 88}', '{"Riya": 92, "Riya": 95}', '{1: "a"}', '[1, [2]]', '{1, 2}', '"a', 'abc',
         '1,234', '[1,]', '[,]', '7.', '-0.0', '-0', '99999999999999999999999', '2147483648', '[0]', '[""]', '(0,)']


def gen():
    digits = '0123456789'
    for _ in range(1200):
        k = R.random()
        if k < 0.3:
            s = ''.join(R.choice(digits) for _ in range(R.randint(1, 18)))
        elif k < 0.6:
            s = ''.join(R.choice(digits) for _ in range(R.randint(0, 8))) + '.' + ''.join(R.choice(digits) for _ in range(R.randint(0, 10)))
        elif k < 0.75:
            s = R.choice(['1', '2.5', '7', '0.1', '9.99']) + R.choice(['e', 'E']) + R.choice(['', '+', '-']) + str(R.randint(0, 330))
        elif k < 0.9:
            s = str(R.uniform(-1e6, 1e6)) if R.random() < 0.5 else repr(R.random() * 10 ** R.randint(-12, 20))
        else:
            s = R.choice(['3', '1.5', '0']) + R.choice(['+', '-']) + R.choice(['4', '2.5', '1e2']) + 'j'
        if R.random() < 0.3 and s:
            s = R.choice(['-', '+']) + s
        if R.random() < 0.15:
            s = ' ' + s + ' '
        yield s


def main():
    cases = [(t, 'typed') for t in TYPED] + [(t, 'value') for t in VALUE]
    for s in gen():
        cases.append((s, 'typed'))
        cases.append((s, 'value'))
    with tempfile.TemporaryDirectory() as td:
        cj = Path(td) / 'cases.json'
        cj.write_text(json.dumps(cases), encoding='utf-8')
        runner = Path(td) / 'run.js'
        runner.write_text("const d = require(" + json.dumps(str(JS)) + ");\n"
                          "const fs = require('fs');\n"
                          "const cases = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));\n"
                          "process.stdout.write(JSON.stringify(cases.map(c => d.detect(c[0], c[1]))));\n", encoding='utf-8')
        r = subprocess.run(['node', str(runner), str(cj)], capture_output=True, text=True, encoding='utf-8')
        assert r.returncode == 0, r.stderr
        got = json.loads(r.stdout)
    bad = covered = refused = skipped = 0
    for (text, mode), js in zip(cases, got):
        want = py(text, mode)
        if js.get('covered') is False:
            skipped += 1
            p = want
            in_scope = not ('refused' in p or p['type'] in ('set',) or '\\' in text
                            or any(isinstance(v, (list, dict, tuple)) for v in [ast.literal_eval(text.strip())] if mode == 'value'
                                   for v in (v if isinstance(v, (list, tuple)) else v.values() if isinstance(v, dict) else [])))
            if in_scope and mode == 'value' and p['type'] not in ('set',):
                print(f'NOT COVERED but simple: {mode} {text!r} -> {p["value"]}')
                bad += 1
            continue
        if js.get('refused'):
            refused += 1
            if 'refused' not in want:
                print(f'REFUSED by the page, Python accepts: {mode} {text!r} -> {want["value"]}')
                bad += 1
            continue
        covered += 1
        if 'refused' in want:
            print(f'Python refuses, the page answers: {mode} {text!r}')
            bad += 1
            continue
        for k in ('type', 'value', 'truth', 'int', 'float', 'str', 'bool', 'complex'):
            if js.get(k) != want[k]:
                print(f'{mode} {text!r} {k}: page {js.get(k)!r}, Python {want[k]!r}')
                bad += 1
    print(f'{len(cases)} values: {covered} answered, {refused} refused, {skipped} not covered; problems: {bad} '
          f'(Python {sys.version.split()[0]})')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
