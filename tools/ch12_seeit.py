"""Chapter 12: the two "See it" pages (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O9 and O12; O-B approved):
  see-it-slice-explorer.md  four strings; every start, stop and step offered: Python's slice.indices() gives the cut
                            lines of each choice, stored in the page; the page shows the characters taken and why
  see-it-method-lab.md      twelve strings x the nineteen methods of section 12.8 (with a choice of arguments): what
                            Python gives (value or error) and a one-line reason, stored in the page
Every result is made here by a fresh Python 3.12 (one run per page); the reasons are written by rule from the
results and checked against them. Then node runs tools/ch12_page_test.js, which chooses every option of both pages
and compares what the page shows with Python's results.
Run from the repository root:  py -3.12 tools/ch12_seeit.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_common import D, ROOT, checks, head, ok, run, write  # noqa: E402

# ------------------------------------------------------------------ Slice explorer
SLICE_STRINGS = ['TSH-BLU-M-0499', 'COMPUTER', 'level', 'Riya Sharma']
STEPS = [1, 2, 3, -1, -2]


def slice_data():
    prog = ('import json\nout = []\nfor s in ' + repr(SLICE_STRINGS) + ':\n    n = len(s)\n'
            '    nums = list(range(-n, n + 1)) + [100, -100]\n    opts = [None] + nums\n    cuts, got = [], []\n'
            '    for c in [None] + ' + repr(STEPS) + ':\n        rows, grow = [], []\n        for a in opts:\n'
            '            row, gr = [], []\n            for b in opts:\n                t = slice(a, b, c).indices(n)\n'
            '                row.append("%d,%d,%d" % t)\n                gr.append(s[a:b:c])\n'
            '            rows.append(row)\n            grow.append(gr)\n        cuts.append(rows)\n        got.append(grow)\n'
            '    out.append({"s": s, "nums": nums, "cuts": cuts, "got": got})\nprint(json.dumps(out))\n')
    out = json.loads(run(prog))
    for it in out:
        n = len(it['s'])
        ok(len(it['cuts']) == len(STEPS) + 1 and len(it['cuts'][0]) == len(it['nums']) + 1)
        # the book's own examples, from the same table
        s = it['s']
        if s == 'TSH-BLU-M-0499':
            pos = lambda v: 0 if v is None else 1 + it['nums'].index(v)
            stp = lambda v: 0 if v is None else 1 + STEPS.index(v)
            ok(it['got'][stp(None)][pos(4)][pos(7)] == 'BLU')
            ok(it['got'][stp(None)][pos(10)][pos(100)] == '0499')
            ok(it['got'][stp(-1)][pos(None)][pos(None)] == '9940-M-ULB-HST')
            ok(it['got'][stp(-1)][pos(6)][pos(3)] == 'ULB')
            ok(it['got'][stp(2)][pos(0)][pos(7)] == 'THBU')
        ok(n == len(s))
    return out


def slice_page():
    data = slice_data()
    expected = [it.pop('got') for it in data]
    page = {'strings': data, 'steps': STEPS}
    n_choices = sum((len(it['nums']) + 1) ** 2 * (len(STEPS) + 1) for it in data)
    t = head('See it: the Slice explorer', 'See it, section 12.6',
             f'Choose a string, a start, a stop and a step, and see the characters a slice takes. {n_choices:,} choices; '
             'Python worked out every one when this page was made')
    t += ('**How it works.** Choose one of four strings, then a start, a stop and a step (or leave any of them out, '
          '"(none)"). The page shows the slice as you would write it, what Python gives, the string in boxes with the '
          'characters taken in orange and numbered in the order they are taken, and the reasons: what a missing or '
          'negative number means, and which positions are taken.\n\n'
          '**Remember (section 12.6):** read the start and the stop as **cut lines** between the characters; the '
          'character after the stop line is not taken; a slice never gives an `IndexError`.\n\n'
          '*The numbers offered for the start and the stop run from minus the length to the length, with 100 and −100 '
          'to show a cut beyond the string. Nothing runs in your browser: Python worked out the cut lines of every '
          'choice (`slice.indices()`) when the page was made.*\n\n')
    t += ('<div class="ch12-lab" markdown="0">\n'
          '<p><label>String: <select id="s12-string"></select></label> '
          '<label>Start: <select id="s12-start"></select></label> '
          '<label>Stop: <select id="s12-stop"></select></label> '
          '<label>Step: <select id="s12-step"></select></label> '
          '<button id="s12-reverse" class="md-button">Reverse it: [::-1]</button></p>\n'
          '<div id="s12-answer"></div>\n</div>\n'
          '<script id="s12-data" type="application/json">' + json.dumps(page, separators=(',', ':')) + '</script>\n'
          '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
          '  Ch12Strings.slicePage(JSON.parse(document.getElementById(\'s12-data\').textContent));\n});\n</script>\n\n')
    t += ('**Try these, from the book.** `code[4:7]` (the colour), `code[10:100]` (a stop beyond the end), '
          '`code[7:2]` (the empty string), `code[0:7:2]`, `code[6:3:-1]`, and the Reverse button. Then try a word of '
          'your own in the [notebook](practice-colab-notebook.md).\n')
    write('see-it-slice-explorer.md', t)
    return expected, n_choices


# ------------------------------------------------------------------ Method lab
LAB_STRINGS = ['TSH-BLU-M-0499', '  riya sharma ', ' riya ', 'Riya Sharma', 'riya SHARMA', 'SAVE10', 'save10',
               '0499', '-5', 'banana', ' ', '']
SEARCH_ARGS = ['a', '-', ' ', 'SAVE', 'riya']
GROUPS = [
    ('Change case', ['capitalize()', 'title()', 'lower()', 'upper()']),
    ('Search', [f'{m}("{x}")' for m in ('count', 'find', 'index', 'startswith', 'endswith') for x in SEARCH_ARGS]),
    ('Test (True or False)', ['isdigit()', 'isalpha()', 'isalnum()', 'islower()', 'isupper()', 'isspace()']),
    ('Trim and replace', ['strip()', 'lstrip()', 'rstrip()', 'replace(" ", "")', 'replace("a", "*")',
                          'replace("-", "/")']),
]


def lab_results():
    methods = [m for _, ms in GROUPS for m in ms]
    prog = ('import json\nres = []\nfor s in ' + repr(LAB_STRINGS) + ':\n    row = {}\n    for m in '
            + repr(methods) + ':\n        try:\n            v = eval(repr(s) + "." + m)\n'
            '            row[m] = ["value", repr(v), type(v).__name__]\n        except Exception as x:\n'
            '            row[m] = ["error", type(x).__name__ + ": " + str(x), ""]\n    res.append(row)\n'
            'print(json.dumps(res))\n')
    return json.loads(run(prog)), methods


def q(x):
    return '`"' + x + '"`'


def char_name(ch):
    return {' ': 'a space', '-': 'the minus sign (or hyphen) `-`', '.': 'the point `.`'}.get(ch, q(ch))


def why(s, m, kind, text, value):
    """The one-line reason for a method's result, written by rule (and checked against the result)."""
    name = m.split('(')[0]
    arg = m[m.index('(') + 1:-1]
    x = json.loads(arg.split(', ')[0]) if arg else None
    letters = [c for c in s if c.isalpha()]
    if s == '' and name.startswith('is'):
        return 'The empty string has no characters, and every test gives `False` for it.'
    if name == 'capitalize':
        if s == '':
            return 'No characters, so the empty string comes back.'
        first = s[0]
        rest = 'every other letter is made small' + (' (the capitals of SHARMA too)' if 'SHARMA' in s else '')
        if not first.isalpha():
            return (f'The first character is {char_name(first)}, not a letter, so nothing becomes a capital; ' + rest +
                    '. Only the very first character of the whole string can become a capital.')
        return f'The first character, {q(first)}, becomes a capital; {rest}.'
    if name == 'title':
        if not letters:
            return 'There are no letters, so nothing changes.'
        extra = ''
        if any(not c.isalpha() and c != ' ' for c in s.strip()):
            extra = ' A word here is any run of letters: after a hyphen or a digit, a new word starts.'
        return 'The first letter of each word becomes a capital, and the other letters small.' + extra
    if name in ('lower', 'upper'):
        if not letters:
            return 'There are no letters to change, so the same characters come back.'
        kind_ = 'capital becomes small' if name == 'lower' else 'small letter becomes a capital'
        return f'Every {kind_}; digits, spaces and symbols stay as they are.'
    if name == 'count':
        if value == 0:
            return f'{q(x)} does not appear in the string, so the count is 0.'
        return f'{q(x)} appears {value} time{"s" if value != 1 else ""} in the string.'
    if name in ('find', 'index'):
        if kind == 'error':
            return (f'{q(x)} is not in the string, so `index()` stops the program with a `ValueError`. '
                    '`find()` would give −1 instead.')
        if value == -1:
            return f'{q(x)} is not in the string, so `find()` gives −1, and the program goes on.'
        more = f' (it appears {s.count(x)} times; only the first counts)' if s.count(x) > 1 else ''
        return f'{q(x)} first starts at position {value}{more}.'
    if name in ('startswith', 'endswith'):
        end = 'starts' if name == 'startswith' else 'ends'
        part = s[:len(x)] if name == 'startswith' else s[len(s) - len(x):] if len(x) <= len(s) else s
        if value:
            return f'The string {end} with {q(x)}.'
        if s == '':
            return f'The empty string has no characters, so it cannot {end[:-1]} with {q(x)}.'
        if len(s) < len(x):
            return (f'The string has only {len(s)} character{"s" if len(s) != 1 else ""}, fewer than the '
                    f'{len(x)} of {q(x)}, so it cannot {end[:-1]} with it.')
        note = ''
        if part.lower() == x.lower() and part != x:
            note = ' Capitals and small letters are different characters.'
        return f'It does not: its {"first" if end == "starts" else "last"} {len(x)} character{"s" if len(x) > 1 else ""} ' \
               f'{"are" if len(x) > 1 else "is"} {q(part)}.{note}'
    tests = {'isdigit': ('a digit', str.isdigit), 'isalpha': ('a letter', str.isalpha),
             'isalnum': ('a letter or a digit', str.isalnum), 'isspace': ('white space', str.isspace)}
    if name in tests:
        what, f = tests[name]
        if value:
            return f'Every character is {what}.'
        bad = next(i for i, c in enumerate(s) if not f(c))
        return f'Not every character is {what}: {char_name(s[bad])} at position {bad} is not.'
    if name in ('islower', 'isupper'):
        if not letters:
            return f'There are no letters at all, and `{name}()` needs at least one letter: digits are not letters.'
        if value:
            small = 'small' if name == 'islower' else 'capitals'
            ign = ' (the digits and symbols are ignored)' if len(letters) < len(s) else ''
            return f'It has letters, and all of them are {small}{ign}.'
        bad = next(c for c in letters if (c.isupper() if name == 'islower' else c.islower()))
        return f'{q(bad)} is a {"capital" if name == "islower" else "small letter"}, so not all letters are ' \
               f'{"small" if name == "islower" else "capitals"}.'
    if name in ('strip', 'lstrip', 'rstrip'):
        where = {'strip': 'both ends', 'lstrip': 'the left (the start)', 'rstrip': 'the right (the end)'}[name]
        removed = len(s) - len(value)
        if removed == 0:
            return f'There is no white space at {where}, so the same characters come back.'
        mid = ' The space in the middle stays.' if ' ' in value.strip() else ''
        return f'{removed} space{"s" if removed > 1 else ""} removed at {where}.{mid}'
    if name == 'replace':
        old, new = [json.loads(p) for p in arg.split(', ')]
        n = s.count(old)
        what = {' ': 'space', '-': 'hyphen `-`'}.get(old, q(old))
        if n == 0:
            return f'There is no {what} in the string, so the same characters come back.'
        who = f'Every {what} ({n} of them)' if n > 1 else f'The one {what}'
        if new == '':
            return f'{who} is removed: it is replaced by the empty string.'
        return f'{who} is replaced by {q(new)}.'
    raise ValueError(m)


def lab_page():
    res, methods = lab_results()
    results = []
    for s, row in zip(LAB_STRINGS, res):
        out = {}
        for m in methods:
            kind, text, typ = row[m]
            value = eval(text) if kind == 'value' else None
            # the value must be what this Python computes too: the reason is written from the same value
            if kind == 'value':
                ok(eval(repr(s) + '.' + m) == value, (s, m))
            out[m] = {'kind': kind, 'text': text, 'type': typ, 'why': why(s, m, kind, text, value)}
        results.append(out)
    # spot checks with the book's own tables
    at = lambda s, m: results[LAB_STRINGS.index(s)][m]
    ok(at('  riya sharma ', 'strip()')['text'] == "'riya sharma'")
    ok(at('SAVE10', 'lower()')['text'] == "'save10'")
    ok(at('-5', 'isdigit()')['text'] == 'False' and 'minus' in at('-5', 'isdigit()')['why'])
    ok(at('TSH-BLU-M-0499', 'count("-")')['text'] == '3')
    ok(at('riya SHARMA', 'capitalize()')['text'] == "'Riya sharma'")
    ok(at(' riya ', 'capitalize()')['text'] == "' riya '" and 'not a letter' in at(' riya ', 'capitalize()')['why'])
    ok(at('TSH-BLU-M-0499', 'index("a")')['kind'] == 'error'
       and at('TSH-BLU-M-0499', 'index("a")')['text'] == 'ValueError: substring not found')
    ok(at('save10', 'islower()')['text'] == 'True' and at('0499', 'islower()')['text'] == 'False')
    ok(at('save10', 'startswith("SAVE")')['text'] == 'False' and 'different' in at('save10', 'startswith("SAVE")')['why'])
    ok(at('banana', 'find("a")')['text'] == '1' and 'only the first' in at('banana', 'find("a")')['why'])
    ok(at(' ', 'isspace()')['text'] == 'True' and at('', 'isspace()')['text'] == 'False')
    page = {'strings': LAB_STRINGS, 'groups': [{'name': g, 'methods': ms} for g, ms in GROUPS], 'results': results}
    n = len(LAB_STRINGS) * len(methods)
    t = head('See it: the Method lab', 'See it, section 12.8',
             f'Choose a string and a method, and see what Python gives, and why. {len(LAB_STRINGS)} strings × '
             f'{len(methods)} method calls = {n} results, every one made by Python when this page was made')
    t += ('**How it works.** Choose a string, then a method. The methods are in the four groups of section 12.8; '
          'the ones that search or replace come with a few arguments to choose from. The page shows the call as you '
          'would write it, what Python gives back (and its type), or the error, if the call stops the program; and '
          'the reason.\n\n'
          '**Look out for the surprises (section 12.8):** `"-5".isdigit()`, `"0499".islower()`, '
          '`" riya ".capitalize()`, `"save10".startswith("SAVE")`, `"TSH-BLU-M-0499".title()`, '
          '`"".isspace()`, and `index()` of text that is not there.\n\n'
          '*Strings with spaces at the ends show their length beside them, so the spaces can be counted. Nothing runs '
          'in your browser.*\n\n')
    t += ('<div class="ch12-lab" markdown="0">\n'
          '<p><label>String: <select id="m12-string"></select></label> '
          '<label>Method: <select id="m12-method"></select></label></p>\n'
          '<div id="m12-answer"></div>\n</div>\n'
          '<script id="m12-data" type="application/json">' + json.dumps(page, separators=(',', ':')) + '</script>\n'
          '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
          '  Ch12Strings.methodPage(JSON.parse(document.getElementById(\'m12-data\').textContent));\n});\n</script>\n\n')
    t += ('**After the lab.** The methods outside the syllabus that papers sometimes ask (`swapcase()`, `istitle()`, '
          '`rfind()`) are on [their own page](sometimes-asked-more-methods.md); the [questions](questions/index.md) '
          'ask about the methods by type.\n')
    write('see-it-method-lab.md', t)
    return n


def page_test(expected):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'slice-expected.json'
        p.write_text(json.dumps(expected), encoding='utf-8')
        r = subprocess.run(['node', 'tools/ch12_page_test.js', str(p)], cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')


if __name__ == '__main__':
    expected, n_slices = slice_page()
    n_methods = lab_page()
    page_test(expected)
    print(f'slices {n_slices}, method results {n_methods}; checks: {checks[0]}')
