"""Chapter 3 online pages for the printed v12 (10 Dec 2026; Anurag: "v12 approved, start the chapter 3 website update";
K5 "one QR code per section", as Chapters 1 and 2):
  more-3-1 ... more-3-8   one page per section, opened by the section's printed code (0309, 0310, 0311, 0303, 0304,
                          0302, 0306, 0305); each links every page of its section, keeps every promise of the printed
                          "Online for" paragraph, and holds what v12 moved online under the three-types rule (the
                          Venn diagrams of the gates, Shannon, four inputs, bubble pushing, the postulates, the
                          redundant-literal and consensus laws, the traps table, the eight-row tables of worked
                          examples 3, 13 and 14, the water-pump case study);
  see-it-*.md             five interactive pages, logic in book/assets/javascripts/ch03-logic.js (tested against
                          50-tools/boolean_lib.py by tools/ch03_js_test.py);
  revise-online.md        flashcards, glossary, the whole map, cover and recall, the traps (the printed 0313 paragraph);
  index.md                every page, section by section (the printed 0301 paragraph says so).
Every table, column and answer is computed here with boolean_lib and asserted.
Run from the repository:  py -3.12 tools/ch03_sections.py"""
import itertools
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO.parent.parent / '50-tools'))
sys.path.insert(0, str(REPO / 'tools'))
import boolean_lib as bl  # noqa: E402
from boolean_lib import Not, And, Or  # noqa: E402
from ch03_data import SENT20, NAND_BUILDS, NOR_BUILDS  # noqa: E402

CH = REPO / 'book' / 'unit-1' / '003-ch03-boolean-logic'
IMG = '../../assets/images/ch03/'
COLAB = ('https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/'
         'ch03-boolean-playground.ipynb')
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    ok('\t' not in text and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), 'control characters in ' + name)
    ok(not re.search(r'\b(BM|D|K|L|R|N|C|V|P)\d+\b', text), 'an internal code in ' + name)
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def img(name, alt, width=None):
    ok((REPO / 'book' / 'assets' / 'images' / 'ch03' / name).exists(), name)
    return f'![{alt}]({IMG}{name})' + (f'{{ width="{width}" }}' if width else '') + '\n\n'


TITLE = {}


def read_titles():
    for f in CH.glob('*.md'):
        first = next((x for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# ')), '')
        if first:
            t = first[2:].split(': ', 1)[-1]
            TITLE[f.name] = t[0].upper() + t[1:]
    TITLE['questions/index.md'] = 'Questions with answers, by type'
    for f in (CH / 'questions').glob('*.md'):
        first = next((x for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# ')), '# ?')
        q = first[2:].split(': ')[-1]
        TITLE['questions/' + f.name] = q[0].upper() + q[1:]


def table(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for link, what in rows:
        if link.startswith('http'):
            t += f'| [Boolean playground (opens in Google Colab)]({link}) | {what} |\n'
            continue
        ok((CH / link.split('#')[0]).exists(), link)
        t += f'| [{TITLE[link.split("#")[0]]}]({link}) | {what} |\n'
    return t


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 3 · section {sec}. {book} This page {adds}*\n\n'


def answer(text):
    return '??? success "The answer (try first)"\n\n    ' + text.replace('\n', '\n    ') + '\n\n'


def truth(exprs, letters=None, names=None):
    """A truth table with one column per expression (in the book's notation), computed."""
    es = [bl.parse(e) for e in exprs]
    vs = letters or sorted(set().union(*(bl.names(e) for e in es)))
    heads = names or [bl.show(e) for e in es]
    t = '| ' + ' | '.join(vs + heads) + ' |\n|' + ':-:|' * (len(vs) + len(heads)) + '\n'
    for c in itertools.product((0, 1), repeat=len(vs)):
        env = dict(zip(vs, c))
        t += '| ' + ' | '.join([str(v) for v in c] + [str(bl.ev(e, env)) for e in es]) + ' |\n'
    return t


def col(expr, letters):
    e = bl.parse(expr)
    return [bl.ev(e, dict(zip(letters, c))) for c in itertools.product((0, 1), repeat=len(letters))]


def chain(start, steps):
    """A worked answer: every line must equal the start in every row. steps: [(expression, law)]."""
    s = bl.parse(start)
    out = start
    for ex, law in steps:
        ok(bl.equal(s, bl.parse(ex)), f'{start} -> {ex}')
        out += f'<br>= {ex}' + (f' *({law})*' if law else '')
    return out


# ================================================================ the five See-it pages
NOTE = ('\n\n*Nothing you do here is stored or sent. Every rule on this page follows the book\'s own program '
        '(`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*\n')


def see_switches():
    t = ('# See it: add switches, watch the rows\n\n*Chapter 3 · section 3.1. The book explains why a truth table '
         'with n inputs has 2ⁿ rows; here you add the inputs one at a time and see the rows double.*\n\n'
         'Each input of a truth table is a **switch** with two positions: 0 (off) and 1 (on). Start with one switch: '
         'two rows. Press *Add a switch*: every row you had appears **twice**, once with the new switch at 0 and once '
         'at 1. Press *Show the next row* to fill the table in counting order, or *Show all rows*.\n\n'
         '<div class="ch12-lab" markdown="0">\n'
         '<p><button id="sw31-add" class="md-button md-button--primary">Add a switch</button> '
         '<button id="sw31-remove" class="md-button">Remove a switch</button> '
         '<button id="sw31-next" class="md-button">Show the next row</button> '
         '<button id="sw31-all" class="md-button">Show all rows</button></p>\n'
         '<p id="sw31-switches"></p>\n<p id="sw31-say" class="ch12-note"></p>\n<div id="sw31-table"></div>\n'
         '<h3>Count in 0s and 1s up to 1111</h3>\n'
         '<p>The rows of a truth table count in binary. Press <i>Add 1</i> and watch four switches count from 0000 '
         'to 1111, the last row of a table with four inputs.</p>\n'
         '<p><button id="sw31-up" class="md-button md-button--primary">Add 1</button> '
         '<button id="sw31-reset" class="md-button">Back to 0000</button></p>\n'
         '<p id="sw31-count" class="ch03-count"></p>\n</div>\n'
         '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () { Ch03Logic.switchRows(\'sw31\'); });\n'
         '</script>\n\n'
         '**What this shows.** One switch gives 2 rows, two give 2 × 2 = 4, three give 8, four give 16: each new '
         'switch **doubles** the rows, so n inputs give **2ⁿ** rows. The rows are always written in counting order, '
         '000, 001, 010 … 111, so that no row is missed and none is written twice.' + NOTE)
    write('see-it-switches-and-rows.md', t)


def see_gates():
    t = ('# See it: the gate player\n\n*Chapter 3 · sections 3.2 to 3.4. The book gives each gate\'s symbol, rule and '
         'truth table; here you press the inputs and watch the output and its row of the table.*\n\n'
         'Choose a gate. Press an input to change it between 0 and 1: the lamp shows the output, and the row of the '
         'truth table that you are on lights up. With *three inputs*, AND, OR, NAND and NOR keep their rule; XOR '
         'gives 1 when an **odd** number of inputs are 1.\n\n'
         '<div class="ch12-lab" markdown="0">\n'
         '<p><label>Gate <select id="gp32-gate">' +
         ''.join(f'<option{" selected" if g == "AND" else ""}>{g}</option>'
                 for g in ['NOT', 'AND', 'OR', 'NAND', 'NOR', 'XOR', 'XNOR']) +
         '</select></label> <label>Inputs <select id="gp32-n"><option value="2" selected>two</option>'
         '<option value="3">three</option></select></label></p>\n'
         '<p id="gp32-inputs"></p>\n<p id="gp32-out" class="ch03-big"></p>\n<p id="gp32-rule" class="ch12-note"></p>\n'
         '<div id="gp32-table"></div>\n</div>\n'
         '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () { Ch03Logic.gatePlayer(\'gp32\'); });\n'
         '</script>\n\n'
         '**Try these.** (1) With AND, find the only row that gives 1. (2) With OR, find the only row that gives 0. '
         '(3) With NAND and then NOR, do the same: what changed? (4) With three inputs, set XOR to 1, 1, 1: is the '
         'output 0 or 1, and why?\n\n' +
         answer('(1) A = 1 and B = 1 (every input 1). (2) A = 0 and B = 0 (every input 0). (3) NAND gives 0 only '
                'in the row where AND gave 1, and NOR gives 1 only in the row where OR gave 0: each is its gate '
                'turned round. (4) 1: three inputs are 1, an odd number.') + NOTE)
    ok(col('A·B', 'AB') == [0, 0, 0, 1] and col('A + B', 'AB') == [0, 1, 1, 1])
    ok(col("(A·B)'", 'AB') == [1, 1, 1, 0] and col("(A + B)'", 'AB') == [1, 0, 0, 0])
    ok(col('A ⊕ B ⊕ C', 'ABC')[-1] == 1)
    write('see-it-gate-player.md', t)


def see_staircase():
    t = ('# See it: the staircase switches\n\n*Chapter 3 · section 3.4 (and the 3-input XOR of section 3.5). The '
         'book explains why two staircase switches make an XOR gate; here you flip them.*\n\n'
         'A light on a staircase has a switch at the bottom and one at the top. Flip **either** switch and the light '
         'changes. Each switch is an input (down = 0, up = 1); the light is the output. Then press *Add a middle '
         'switch*: a long corridor with three switches is a **3-input XOR**.\n\n'
         '<div class="ch12-lab" markdown="0">\n'
         '<p id="st34-switches"></p>\n<p id="st34-light" class="ch03-big"></p>\n'
         '<p><button id="st34-middle" class="md-button">Add a middle switch</button></p>\n'
         '<div id="st34-table"></div>\n</div>\n'
         '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () { Ch03Logic.staircase(\'st34\'); });\n'
         '</script>\n\n'
         '**What this shows.** With two switches the light is on when the switches are in **different** positions: '
         'that is XOR, A ⊕ B. Every flip changes the light, so the light is on when the number of switches that are '
         'up is **odd**. That is why a 3-input XOR gives 1 for 1, 1, 1 (three is odd), the trap of section 3.5.\n\n' +
         img('c03-fig-xor3.png', 'A 3-input XOR built from two XOR gates', '420') +
         '*Reading the figure:* a 3-input XOR is two 2-input XOR gates in a chain: (A ⊕ B) ⊕ C. Each XOR flips its '
         'output once for every input that is 1.' + NOTE)
    ok(col('A ⊕ B', 'AB') == [0, 1, 1, 0] and col('A ⊕ B ⊕ C', 'ABC') == [0, 1, 1, 0, 1, 0, 0, 1])
    write('see-it-staircase-switches.md', t)


def see_maker():
    t = ('# See it: the truth-table maker\n\n*Chapter 3 · section 3.5. The book makes the truth table of an '
         'expression column by column; here you type any expression and watch it being made, and check a table you '
         'made yourself.*\n\n'
         '**How to type.** Letters for inputs; **\'** (the key beside Enter) for NOT; **·** or **\\*** or a full stop '
         'for AND (or simply write the letters side by side: AB); **+** for OR; **⊕** or **^** for XOR; brackets as '
         'usual. Up to five letters.\n\n'
         '<div class="ch12-lab" markdown="0">\n'
         '<p><label>Expression <input id="tm35-expr" class="ch03-input" value="(A·B + C\')\'" size="28"></label> '
         '<button id="tm35-make" class="md-button md-button--primary">Make the table</button></p>\n'
         '<p id="tm35-error" class="ch03-error"></p>\n'
         '<p><button id="tm35-next" class="md-button">Work out the next column</button> '
         '<button id="tm35-all" class="md-button">Show every column</button></p>\n'
         '<p id="tm35-say" class="ch12-note"></p>\n<div id="tm35-table"></div>\n'
         '<h3>Check your own table</h3>\n'
         '<p>Made the table on paper first? Type your <b>output column</b>, top to bottom (for example 0111, or '
         '0, 1, 1, 1), and press <i>Check</i>: any row that differs is marked.</p>\n'
         '<p><label>My output column <input id="tm35-mine" class="ch03-input" size="24"></label> '
         '<button id="tm35-check" class="md-button">Check</button></p>\n<p id="tm35-check-say"></p>\n</div>\n'
         '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () { Ch03Logic.tableMaker(\'tm35\'); });\n'
         '</script>\n\n'
         '**The order of the columns** is the order the book uses: inside the brackets first, then '
         'NOT, then AND, then OR (B-N-A-O). A NOT over a bracket comes after the bracket\'s own column.\n\n'
         '**Try these** (expressions from the printed chapter): A + B\'C · (A + B)(A\' + C) · A·B + A\'·C + B·C · '
         'T\'·W + S · A ⊕ B ⊕ C.' + NOTE)
    write('see-it-truth-table-maker.md', t)


VENN_STEPS = [
    ('c03-venn-dm-row1-v11-1.png', 'All cases, A, and A\'',
     'The rectangle holds every case; circle A holds the cases where A is 1. **A** is everything inside circle A; '
     '**A\'** is **everything outside it**. A and A\' together fill the rectangle and never overlap.'),
    ('c03-venn-dm-row2-v11-1.png', 'B, B\', and A\' and B\' together',
     '**B** is everything inside circle B; **B\'** is everything outside it. The third picture puts A\' and B\' on '
     'one rectangle: the pale parts are outside **one** circle only, the deeper part is outside **both**, and the '
     'overlap in the middle is covered by neither.'),
    ('c03-venn-dm-row3-v11-1.png', 'A + B, (A + B)\', and A\' · B\'',
     '**The first law.** A + B shades both circles; its NOT, **(A + B)\'**, shades everything **outside both '
     'circles**. A\' · B\' is 1 only where A\' and B\' are both 1: the deeper part of step 2, again everything '
     'outside both circles. The same picture: **(A + B)\' = A\' · B\'**.'),
    ('c03-venn-dm-row4-v11-1.png', 'A · B, (A · B)\', and A\' + B\'',
     '**The second law.** A · B shades only the overlap; its NOT, **(A · B)\'**, shades **everything except the '
     'overlap**. A\' + B\' is 1 wherever A\' or B\' is 1: every pale or deeper part of step 2, again everything '
     'except the overlap. The same picture: **(A · B)\' = A\' + B\'**.'),
    ('c03-venn-dm-row5-v11-1.png', 'A\' + B\', (A\' + B\')\', and A · B',
     'Take the NOT once more. A\' + B\' is everything except the overlap, so **(A\' + B\')\'** is the overlap '
     'alone: the picture of **A · B**. In the same way, (A\' · B\')\' = A + B.')]
VENN_PAIRS = [("(A + B)'", "A'·B'"), ("(A·B)'", "A' + B'"), ("(A + B)'", "A' + B'"), ("(A·B)'", "A'·B'"),
              ("(A' + B')'", 'A·B'), ("A + A'·B", 'A + B')]


def see_venn():
    for p, (l, r) in enumerate(VENN_PAIRS):
        ok(bl.equal(bl.parse(l), bl.parse(r)) == (p not in (2, 3)), 'venn pair ' + l)
    # the pictures shade what the text says
    ok(col("(A + B)'", 'AB') == [1, 0, 0, 0] and col("(A·B)'", 'AB') == [1, 1, 1, 0])
    data = {'imgBase': '../' + IMG, 'steps': [{'img': f, 'alt': a, 'text': re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', x)}
                                      for f, a, x in VENN_STEPS], 'pairs': VENN_PAIRS}
    for f, _, _ in VENN_STEPS:
        img(f, '')
    pairs = ' '.join(f'<button id="vn36-pair{i}" class="md-button">{l} and {r}</button>'
                     for i, (l, r) in enumerate(VENN_PAIRS))
    t = ('# See it: De Morgan\'s laws in Venn diagrams\n\n*Chapter 3 · section 3.6. The book proves De Morgan\'s '
         'laws with truth tables; here you see them in Venn diagrams, step by step, and then shade any expression '
         'yourself.*\n\n'
         '**How to read every picture.** The **rectangle** stands for every possible case. **Circle A** holds the '
         'cases where A is 1, and **circle B** the cases where B is 1. Where the circles overlap, both are 1; outside '
         'both, both are 0. The **shaded** part is where the expression is 1. A\' is read "A prime" or "NOT A".\n\n'
         '<div class="ch12-lab" markdown="0">\n'
         '<p><img id="vn36-pic" class="ch03-venn-pic" src="" alt=""></p>\n<p id="vn36-cap"></p>\n'
         '<p><button id="vn36-prev" class="md-button">Previous step</button> '
         '<button id="vn36-nextstep" class="md-button md-button--primary">Next step</button></p>\n'
         '<h3>Shade it yourself</h3>\n'
         '<p>Type two expressions in A and B (or press one of the pairs). Each is shaded from its own truth table. '
         'The same picture means the two are equal.</p>\n'
         f'<p>{pairs}</p>\n'
         '<div class="ch03-venn-pair"><div><p><label>Left <input id="vn36-eL" class="ch03-input" '
         'value="(A + B)\'" size="16"></label></p><canvas id="vn36-cL" width="300" height="190"></canvas>'
         '<p id="vn36-rL" class="ch12-note"></p><p id="vn36-errL" class="ch03-error"></p></div>'
         '<div><p><label>Right <input id="vn36-eR" class="ch03-input" value="A\'·B\'" size="16"></label></p>'
         '<canvas id="vn36-cR" width="300" height="190"></canvas><p id="vn36-rR" class="ch12-note"></p>'
         '<p id="vn36-errR" class="ch03-error"></p></div></div>\n'
         '<p><button id="vn36-compare" class="md-button md-button--primary">Shade both</button></p>\n'
         '<p id="vn36-verdict"></p>\n</div>\n'
         f'<script id="vn36-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>\n'
         '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
         '  Ch03Logic.vennPage(\'vn36\', JSON.parse(document.getElementById(\'vn36-data\').textContent));\n});\n'
         '</script>\n\n'
         '**In one line:** in a Venn diagram a prime shades **the outside**, AND shades **the overlap** of two '
         'shadings, and OR shades **all of both**. So the outside of (A or B) is the overlap of the two outsides '
         '(first law), and the outside of (A and B) is all of the two outsides together (second law).\n\n'
         '**Two traps to try.** Press the third and fourth pairs: (A + B)\' and A\' + B\' are **different** '
         'pictures, and so are (A·B)\' and A\'·B\'. Opening the bracket without changing the sign is the most '
         'common De Morgan mistake.' + NOTE)
    write('see-it-de-morgan-venn.md', t)


# ================================================================ 3.1
SENT20_31 = [
    ('"The store opens at 10 a.m."', True, 'it is either true or false (it can be checked)'),
    ('"Please close the app."', False, 'a request is neither true nor false'),
    ('"5 + 3 = 9."', True, 'it is false (0); a false statement is still a logical statement'),
    ('"Is the Wi-Fi on?"', False, 'a question has no truth value; its answer would be a statement'),
    ('"The battery is above 20%."', True, 'at any moment it is true or false: a phone checks exactly this'),
    ('"Wow, what a goal!"', False, 'an exclamation is neither true nor false'),
    ('"Every even number is divisible by 2."', True, 'it is true (1)'),
    ('"Download the update now."', False, 'an order is neither true nor false'),
    ('"The password has at least 8 characters."', True, 'it is true or false for any password: a login page '
     'checks it'),
    ('"Let\'s meet after school."', False, 'a suggestion is neither true nor false'),
    ('"10 is greater than 20."', True, 'it is false (0)'),
    ('"Who scored the most runs?"', False, 'a question has no truth value'),
    ('"The order has been delivered."', True, 'the app shows it as true or false'),
    ('"Have a nice day!"', False, 'a wish is neither true nor false'),
    ('"x > 5", where x is the marks a student typed', True, 'once x has a value, it is true or false: this is '
     'what an if in Python checks (Chapter 9)'),
    ('"Mumbai is in Gujarat."', True, 'it is false (0)'),
    ('"Don\'t share your OTP."', False, 'a warning, an order, is neither true nor false'),
    ('"The light is on."', True, 'it is true or false: the light is a Boolean value'),
    ('"Blue is the best colour."', False, 'an opinion: people disagree, and it cannot be checked as true or '
     'false'),
    ('"The cart is empty."', True, 'it is true or false at any moment')]


def s31():
    yes = sum(1 for _, y, _ in SENT20_31 if y)
    ok(len(SENT20_31) == 20 and yes == 11, 'twenty sentences: %d' % yes)
    t = head('3.1', 'Boolean values, gates and truth tables',
             'The book explains the two Boolean values, logical statements, inputs, outputs and gates, and why a '
             'truth table has 2ⁿ rows.',
             'links the switches page, counts in 0s and 1s up to 1111, and gives twenty sentences to sort into '
             'logical statements and the rest, each with its reason.')
    t += table([('see-it-switches-and-rows.md', 'Add switches one at a time and see every row of the truth table '
                 'appear; count from 0000 to 1111'),
                (COLAB, 'Make truth tables in Python, and test your own expressions')])
    t += ('\n## Counting in 0s and 1s up to 1111\n\nThe rows of every truth table are written in **counting order**. '
          'With four inputs there are 2⁴ = 16 rows, from 0000 to 1111: the numbers 0 to 15 written in binary (you '
          'will meet binary properly in Chapter 4). Read down the columns: the right-hand column changes every row, '
          'the next every 2 rows, the next every 4, the left-hand one every 8.\n\n'
          '| Row | A | B | C | D | Read as a number |\n|:-:|:-:|:-:|:-:|:-:|:-:|\n')
    for k, c in enumerate(itertools.product((0, 1), repeat=4)):
        ok(int(''.join(map(str, c)), 2) == k)
        t += f'| {k + 1} | ' + ' | '.join(map(str, c)) + f' | {k} |\n'
    t += ('\n**Why counting order?** It is the only easy way to be sure that every combination is there once: '
          'start at all 0s and add 1 each row, until every input is 1.\n\n'
          '## Twenty sentences: logical statement or not?\n\nA **logical statement** is a sentence that is either '
          '**true or false**. Only a logical statement can be a Boolean value. Decide for each, then open the '
          'answer.\n\n')
    for k, (s, y, why) in enumerate(SENT20_31, 1):
        t += f'**{k}. {s}**\n\n' + answer(f'**{"Yes" if y else "No"}**: {why}.')
    t += ('**In one line:** a **Boolean value** is one of only two values, 1 (true, on, yes) or 0 (false, off, no); '
          'a **truth table** lists the output for every combination of inputs: 2ⁿ rows for n inputs.\n')
    write('more-3-1-boolean-values-and-truth-tables.md', t)


# ================================================================ 3.2
def s32():
    t = head('3.2', 'the basic gates: NOT, AND, OR',
             'The book explains the NOT, AND and OR gates: symbol, rule, expression and truth table, each with a '
             'real-life example.',
             'links the gate player, shows the three gates with more inputs and as Venn diagrams, links De '
             'Morgan\'s laws as Venn diagrams, and shows the book\'s three pictures in full colour.')
    t += table([('see-it-gate-player.md', 'Press the inputs of a NOT, an AND or an OR gate (and the other gates) '
                 'and watch the output and the row of the truth table light up'),
                ('see-it-de-morgan-venn.md', 'De Morgan\'s laws of section 3.6 in Venn diagrams, step by step; shade '
                 'any expression yourself')])
    t += ('\n## The gates with more inputs\n\nNOT always has **one** input. AND and OR can have three, four or more, '
          'and the rule stays the same: **AND** gives 1 only when **every** input is 1, **OR** gives 0 only when '
          '**every** input is 0.\n\n')
    t += truth(['A·B·C', 'A + B + C'], names=['AND: A·B·C', 'OR: A + B + C'])
    ok(sum(col('A·B·C', 'ABC')) == 1 and col('A + B + C', 'ABC').count(0) == 1)
    ok(sum(col('A·B·C·D', 'ABCD')) == 1 and col('A + B + C + D', 'ABCD').count(0) == 1)
    t += ('\nWith four inputs there are 2⁴ = 16 rows: AND gives 1 in only one of them (1111), OR gives 0 in only one '
          '(0000).\n\n' + img('c03-gates-4in.png', 'AND and OR with four inputs', '420') +
          '*Reading the figure:* the symbols are the same as for two inputs, with more input lines. NAND, XOR and '
          'XNOR with four inputs are on the page [Gates with four inputs](beyond-four-input-gates.md).\n\n'
          '## The three gates as Venn diagrams\n\nYou have met Venn diagrams in Mathematics. Let circle A be '
          '"everything where A is 1". Then each gate is a shaded region:\n\n' +
          img('c03-fig-venn.png', 'NOT, AND and OR as Venn diagrams') +
          '*Reading the figure:* **A\'** is everything **outside** the circle; **A · B** is only the overlap (both); '
          '**A + B** is everything inside either circle (at least one). The Venn diagram and the truth table say the '
          'same thing: the overlap is the last row of the AND table, and the whole shaded area is every row of the '
          'OR table that gives 1.\n\n'
          '## The book\'s pictures in full colour\n\n' +
          img('colour-an-not.jpg', 'The emergency light: a NOT gate') +
          '*The emergency light:* it comes on when the mains power is **off**, and goes off when the power is on: '
          'NOT.\n\n' + img('colour-an-and.jpg', 'The bank locker with two keys: an AND gate') +
          '*The bank locker:* it opens only when **both** keys turn: AND.\n\n' +
          img('colour-an-or.jpg', 'The doorbell with two buttons: an OR gate') +
          '*The doorbell with two buttons:* **either** button rings it: OR.\n\n'
          '**In one line:** **NOT** gives the opposite of its one input; **AND** gives 1 only when **all** inputs '
          'are 1; **OR** gives 1 when **at least one** input is 1.\n')
    write('more-3-2-not-and-or.md', t)


# ================================================================ 3.3
def s33():
    t = head('3.3', 'NAND, NOR and the universal gates',
             'The book explains NAND and NOR, and why they are called universal gates.',
             'builds NOT, AND and OR from NAND gates only and then from NOR gates only, each tested row by row; '
             'draws a NAND gate made of four transistors; and explains why AND and OR alone can never make a NOT.')
    t += table([('questions/11-nand-nor-only.md', 'Twenty questions on circuits of NAND gates only and NOR gates '
                 'only, with answers'),
                ('see-it-gate-player.md', 'Press the inputs of NAND and NOR and watch the output')])
    for kind, builds, gname in (('nand', NAND_BUILDS, 'NAND'), ('nor', NOR_BUILDS, 'NOR')):
        t += f'\n## NOT, AND and OR from {gname} gates only\n\n'
        for gate, ex, _, how in builds:
            target = {'NOT': "A'", 'AND': 'A·B', 'OR': 'A + B'}[gate]
            ok(bl.equal(bl.parse(ex), bl.parse(target)), ex)
            t += f'### {gate} from {gname} gates\n\n{how}\n\n'
            t += img(f'c03-{kind}-{gate.lower()}.png', f'{gate} built from {gname} gates only', '380')
            t += (f'**Tested row by row:** the {gname} circuit {ex} and the {gate} gate {target} give the same '
                  'output in every row.\n\n')
            t += truth([ex, target], letters=['A'] if gate == 'NOT' else ['A', 'B'],
                       names=[f'{gname} circuit: {ex}', f'{gate}: {target}']) + '\n'
        t += (f'**Count the gates:** NOT needs one {gname} gate, {"AND" if kind == "nand" else "OR"} needs two, '
              f'{"OR" if kind == "nand" else "AND"} needs three.\n')
    t += ('\n## A NAND gate made of four transistors\n\nInside a chip, a gate is built from **transistors**: tiny '
          'switches that are opened and closed not by a finger but by a voltage (1 or 0) on their third wire, the '
          '**gate** wire. A NAND gate needs only four of them, which is one reason chips are built from NAND gates.\n\n'
          + img('c03-cmos-nand.png', 'A NAND gate made of four transistors', '420') +
          '*Reading the figure:* the top two transistors (with a small circle) conduct when their input is **0**, and '
          'they stand **side by side** (in parallel) between the supply and the output: either one can pull Y up to '
          '1. The bottom two conduct when their input is **1**, and they stand **one after the other** (in series) '
          'between the output and 0 V: only both together can pull Y down to 0.\n\n'
          '| A | B | Top pair: which conduct? | Bottom pair: a full path to 0 V? | Y |\n|:-:|:-:|---|---|:-:|\n')
    for a, b in itertools.product((0, 1), repeat=2):
        top = [n for n, v in (('A', a), ('B', b)) if v == 0]
        y = 0 if (a and b) else 1
        ok(y == 1 - (a & b))
        t += (f'| {a} | {b} | {" and ".join(top) if top else "none"} | {"yes: both conduct" if a and b else "no"} '
              f'| {y} |\n')
    t += ('\nY is 0 only when A and B are both 1: the NAND rule, (A·B)\'.\n\n'
          '## Why AND and OR alone can never make a NOT\n\nA NOT must turn a 1 into a 0. Feed an AND gate or an OR '
          'gate only 1s and the output is always 1 (1·1 = 1, 1 + 1 = 1); feed them only 0s and the output is always '
          '0. So a circuit of AND and OR gates, however large, gives 1 when every input is 1: it can never give the '
          'opposite of its input. NAND and NOR have the "turn it round" built in, the bubble, and so they can make '
          'NOT, and from NOT, AND and OR, everything else.\n\n')
    for e in ['A·B', 'A + B', 'A·B + C', '(A + B)·C', 'A·(B + C·A)']:
        e_ = bl.parse(e)
        ok(bl.ev(e_, {v: 1 for v in bl.names(e_)}) == 1 and bl.ev(e_, {v: 0 for v in bl.names(e_)}) == 0, e)
    t += ('**In one line:** **NAND** is AND turned round and **NOR** is OR turned round; each is a **universal '
          'gate**, because NOT, AND and OR, and so every circuit, can be built from it alone.\n')
    write('more-3-3-nand-nor-universal.md', t)


# ================================================================ 3.4
NAME20 = [('AND', 2), ('XOR', 2), ('NOR', 2), ('OR', 2), ('NAND', 2), ('XNOR', 2), ('NOT', 1), ('AND', 3),
          ('OR', 3), ('XOR', 3), ('NAND', 3), ('NOR', 3), ('XNOR', 3), ('XOR', 2), ('NAND', 2), ('OR', 2),
          ('AND', 3), ('NOR', 2), ('XOR', 3), ('XNOR', 2)]
GEXPR = {'NOT': lambda n: "A'", 'AND': lambda n: '·'.join('ABC'[:n]), 'OR': lambda n: ' + '.join('ABC'[:n]),
         'NAND': lambda n: '(' + '·'.join('ABC'[:n]) + ")'", 'NOR': lambda n: '(' + ' + '.join('ABC'[:n]) + ")'",
         'XOR': lambda n: ' ⊕ '.join('ABC'[:n]), 'XNOR': lambda n: '(' + ' ⊕ '.join('ABC'[:n]) + ")'"}
WHY = {'AND': 'only one 1, in the last row (every input 1)', 'OR': 'only one 0, in the first row (every input 0)',
       'NAND': 'only one 0, in the last row: AND turned round', 'NOR': 'only one 1, in the first row: OR turned round',
       'XOR': '1 where an odd number of inputs are 1', 'XNOR': '1 where an even number of inputs are 1',
       'NOT': 'one input, and the output is its opposite'}


def s34():
    t = head('3.4', 'XOR, XNOR and all the gates together',
             'The book explains XOR and XNOR, puts all the gates on one page, shows them as switch circuits, and '
             'shows how to tell a gate from its output column.',
             'links the staircase switches, XOR and XNOR with four inputs, and all sixteen gates of two inputs; '
             'gives twenty output columns to name; and tells where the name "switching algebra" comes from.')
    t += table([('see-it-staircase-switches.md', 'Flip the two staircase switches and watch the light; add a middle '
                 'switch for a 3-input XOR'),
                ('beyond-xnor.md', 'XNOR in depth: the "same answer" detector, and where it is used'),
                ('beyond-four-input-gates.md', 'XOR and XNOR (and the other gates) with four inputs'),
                ('challenge-16-functions.md', 'All sixteen ways a gate with two inputs could behave'),
                ('see-it-gate-player.md', 'Press the inputs of every gate')])
    t += ('\n## Name the gate: twenty output columns\n\nEach column is the output of one gate, read **top to bottom** '
          'in counting order (00, 01, 10, 11 for two inputs; 000 … 111 for three). Name the gate. The quick test: '
          'count the 1s and see **where** they are.\n\n')
    seen = set()
    for k, (g, n) in enumerate(NAME20, 1):
        c = col(GEXPR[g](n), 'ABC'[:n])
        key = (g, n)
        ok(GEXPR[g](n) and len(c) == 2 ** n)
        # the column must belong to this gate only (no other gate with the same number of inputs gives it)
        others = [h for h in GEXPR if h != g and (h == 'NOT') == (n == 1) and col(GEXPR[h](n), 'ABC'[:n]) == c]
        ok(not others, f'{g} {n}: {others}')
        seen.add(key)
        t += f'**{k}.** {n} input{"s" if n > 1 else ""}: output column **{" ".join(map(str, c))}**\n\n'
        t += answer(f'**{g}**, Y = {GEXPR[g](n)}: {WHY[g]}.')
    ok(len(NAME20) == 20)
    t += ('## Where "switching algebra" comes from\n\nIn 1938 Claude Shannon, a student in the USA, showed that '
          'George Boole\'s algebra describes circuits of switches exactly: switches in series behave as AND, '
          'switches in parallel as OR. That is why Boolean algebra is also called **switching algebra**, and why '
          'every computer is built from it.\n\n'
          '## The staircase light in full colour\n\n' +
          img('colour-an-xor.jpg', 'The staircase light: an XOR gate') +
          '*The staircase light:* flip either switch and the light changes; it is on when the two switches are in '
          'different positions: XOR.\n\n'
          '**In one line:** **XOR** gives 1 when its inputs **differ** (with more inputs: an **odd** number of 1s); '
          '**XNOR** is XOR turned round: 1 when the inputs are the **same**.\n')
    write('more-3-4-xor-xnor-all-gates.md', t)


# ================================================================ 3.5
def s35():
    t = head('3.5', 'truth tables for any expression',
             'The book makes the truth table of an expression column by column, inside out, and shows gates with '
             'three inputs.',
             'links the truth-table maker (it also checks your own tables), gates with four inputs, the 3-input XOR '
             'as switches, and how an expression is read straight off a truth table.')
    t += table([('see-it-truth-table-maker.md', 'Type any expression and see its truth table built column by column; '
                 'check a table you made yourself'),
                ('see-it-staircase-switches.md', 'The 3-input XOR as three switches on one light: press *Add a '
                 'middle switch*'),
                ('beyond-four-input-gates.md', 'Every gate with four inputs, its 16-row table, and how it is built '
                 'from 2-input gates'),
                ('beyond-sop-pos-kmap.md', 'Beyond the syllabus: from a truth table back to an expression (sum of '
                 'products, product of sums, Karnaugh maps)'),
                ('questions/09-truth-tables.md', 'Thirty truth tables to make, each answer computed'),
                (COLAB, 'Make truth tables in Python')])
    ex = "A·B' + C"
    t += ('\n## One more, step by step\n\nThe truth table of **Y = A·B\' + C**: three letters, so 2³ = 8 rows; the '
          'columns in the order of B-N-A-O: first B\' (NOT), then A·B\' (AND), then the whole expression (OR).\n\n'
          + truth(["B'", "A·B'", ex], letters=['A', 'B', 'C']) +
          '\nCheck it on the truth-table maker: type `A·B\' + C` and work out one column at a time.\n\n')
    ok(col(ex, 'ABC') == [0, 1, 0, 1, 1, 1, 0, 1])
    t += ('**In one line:** to make the truth table of an expression, write every row of the inputs in counting '
          'order, then one column for each part, **inside out** (brackets, NOT, AND, OR), ending with the output.\n')
    write('more-3-5-truth-tables.md', t)


# ================================================================ 3.6
COMP10 = ["P·Q + R", "(X + Y')·Z", "A'·(B + C')", "A·B' + C·D", "(P + Q)·(R + S')", "X'·Y'·Z",
          "(A + B·C)'", "P' + Q·R'", "A·(B + C)·D'", "(X·Y)' + Z'"]


def s36():
    used = set(re.findall(r'complement of F = (.+?)\.\*\*',
                          (CH / 'questions' / '08-complements.md').read_text(encoding='utf-8')))
    t = head('3.6', 'De Morgan\'s laws',
             'The book states De Morgan\'s two laws, proves them with truth tables, and finds the complement of an '
             'expression.',
             'proves the laws for three letters with eight-row tables, gives ten more complements to try, checks '
             'the laws algebraically, links the laws in Venn diagrams, and shows "bubble pushing".')
    t += table([('see-it-de-morgan-venn.md', 'De Morgan\'s laws in Venn diagrams, step by step: A and A\', B and B\', '
                 'then both sides of each law shaded on the same picture; shade any expression yourself'),
                ('questions/08-complements.md', 'Forty complements, every step shown')])
    t += ('\n## The laws for three letters\n\nDe Morgan\'s laws hold for any number of letters: open the bracket, '
          '**change the sign**, and **prime every letter**.\n\n**(A + B + C)\' = A\'·B\'·C\'**\n\n')
    t += truth(['A + B + C', "(A + B + C)'", "A'·B'·C'"], letters=['A', 'B', 'C'])
    t += '\n**(A·B·C)\' = A\' + B\' + C\'**\n\n'
    t += truth(['A·B·C', "(A·B·C)'", "A' + B' + C'"], letters=['A', 'B', 'C'])
    ok(bl.equal(bl.parse("(A + B + C)'"), bl.parse("A'·B'·C'")) and bl.equal(bl.parse("(A·B·C)'"),
                                                                              bl.parse("A' + B' + C'")))
    t += ('\nIn each table the last two columns are the same in all eight rows: the law is proved.\n\n'
          '## Ten more complements\n\nFind the complement F\' of each. Open every prime over a bracket, one level at a '
          'time, then check one row.\n\n')
    for k, s in enumerate(COMP10, 1):
        e = bl.parse(s)
        ok(bl.show(e) not in used, 'complement repeats questions/08: ' + s)
        st = bl.complement_steps(e)
        ok(all(bl.equal(bl.parse(x), Not(e)) for x in st), s)
        t += f'**{k}.** F = {bl.show(e)}\n\n'
        t += answer('F\' = ' + '<br>= '.join(st) + '.')
    ok(len(COMP10) == 10)
    t += ('## The laws checked algebraically\n\nThe printed book (section 3.7) proves the two laws for two letters '
          'with the complement law: an expression and its complement must give **X + X\' = 1** and **X·X\' = 0**, '
          'and only the complement does both. The same check works for three letters.\n\n'
          '**First law:** X = A + B + C and the claimed complement A\'·B\'·C\'.\n\n'
          '- OR them: (A + B + C) + A\'·B\'·C\' = (A + B + C + A\')·(A + B + C + B\')·(A + B + C + C\') '
          '*(distributive, second form)* = 1·1·1 = **1** *(complement, null)*.\n'
          '- AND them: (A + B + C)·A\'·B\'·C\' = A·A\'·B\'·C\' + B·A\'·B\'·C\' + C·A\'·B\'·C\' *(distributive)* = '
          '0 + 0 + 0 = **0** *(complement, null)*.\n\n'
          'Both hold, so A\'·B\'·C\' is the complement of A + B + C.\n\n')
    x, c = bl.parse('A + B + C'), bl.parse("A'·B'·C'")
    ok(all(v == 1 for _, v in bl.rows(Or(x, c))) and all(v == 0 for _, v in bl.rows(And(x, c))))
    for s in ["(A + B + C + A')·(A + B + C + B')·(A + B + C + C')"]:
        ok(bl.equal(bl.parse(s), Or(x, c)))
    t += ('## De Morgan\'s laws with gate symbols: "bubble pushing"\n\n' +
          img('c03-fig-bubble.png', 'NAND = OR with NOT on its inputs; NOR = AND with NOT on its inputs') +
          '*Reading the figure:* push the bubble from the output to the inputs and the shape changes: AND becomes '
          'OR, OR becomes AND. This is De Morgan\'s laws drawn as gates: (A·B)\' = A\' + B\' and (A + B)\' = '
          'A\'·B\'. Engineers use it to redraw circuits with fewer gates.\n\n'
          '**In one line:** **(A + B)\' = A\'·B\'** and **(A·B)\' = A\' + B\'**: open the bracket, change the '
          'sign, prime each letter.\n')
    write('more-3-6-de-morgan.md', t)


# ================================================================ 3.7
LAWS = [  # (name, OR form, AND form)
    ('Identity', 'A + 0 = A', 'A·1 = A'), ('Null', 'A + 1 = 1', 'A·0 = 0'),
    ('Idempotent', 'A + A = A', 'A·A = A'), ('Complement', "A + A' = 1", "A·A' = 0"),
    ('Involution', "(A')' = A", None), ('Commutative', 'A + B = B + A', 'A·B = B·A'),
    ('Associative', 'A + (B + C) = (A + B) + C', 'A·(B·C) = (A·B)·C'),
    ('Distributive', 'A·(B + C) = A·B + A·C', 'A + B·C = (A + B)·(A + C)'),
    ('Absorption', 'A + A·B = A', 'A·(A + B) = A'), ('De Morgan', "(A + B)' = A'·B'", "(A·B)' = A' + B'"),
    ('Redundant literal', "A + A'·B = A + B", "A·(A' + B) = A·B"),
    ('Consensus', "A·B + A'·C + B·C = A·B + A'·C", "(A + B)·(A' + C)·(B + C) = (A + B)·(A' + C)")]
PROOFS = {  # algebraic proofs of the laws not proved in print (each line checked)
    'Absorption': [("A + A·B", [("A·1 + A·B", 'identity'), ("A·(1 + B)", 'distributive'), ("A·1", 'null'),
                                ("A", 'identity')]),
                   ("A·(A + B)", [("A·A + A·B", 'distributive'), ("A + A·B", 'idempotent'),
                                  ("A", 'absorption, first form')])],
    'Redundant literal': [("A + A'·B", [("(A + A')·(A + B)", 'distributive, second form'), ("1·(A + B)", 'complement'),
                                        ("A + B", 'identity')]),
                          ("A·(A' + B)", [("A·A' + A·B", 'distributive'), ("0 + A·B", 'complement'),
                                          ("A·B", 'identity')])],
    'Consensus': [("A·B + A'·C + B·C", [("A·B + A'·C + B·C·(A + A')", 'complement, identity'),
                                        ("A·B + A'·C + A·B·C + A'·B·C", 'distributive'),
                                        ("A·B·(1 + C) + A'·C·(1 + B)", 'distributive'),
                                        ("A·B + A'·C", 'null, identity')])],
    'Idempotent': [("A + A", [("(A + A)·1", 'identity'), ("(A + A)·(A + A')", 'complement'),
                              ("A + A·A'", 'distributive, second form'), ("A + 0", 'complement'),
                              ("A", 'identity')])],
}
POSTULATES = ['A Boolean variable is either 0 or 1: if A ≠ 0 then A = 1, and if A ≠ 1 then A = 0.',
              'OR: 0 + 0 = 0; 0 + 1 = 1; 1 + 0 = 1; 1 + 1 = 1.', 'AND: 0·0 = 0; 0·1 = 0; 1·0 = 0; 1·1 = 1.',
              'NOT: 0\' = 1; 1\' = 0.']
NAME40 = [  # (the line, the law, the form) chosen by hand so that each shows one law; every line checked
    ("P + 0 = P", 'identity', 'OR form'), ("Q·1 = Q", 'identity', 'AND form'),
    ("(A + B)·1 = A + B", 'identity', 'AND form, with X = A + B'), ("X + 1 = 1", 'null', 'OR form'),
    ("C·D·0 = 0", 'null', 'AND form'), ("1 + A·B = 1", 'null', 'OR form, with the 1 written first'),
    ("B + B = B", 'idempotent', 'OR form'), ("C·C = C", 'idempotent', 'AND form'),
    ("(P + Q)·(P + Q) = P + Q", 'idempotent', 'AND form, with X = P + Q'), ("X + X' = 1", 'complement', 'OR form'),
    ("Y·Y' = 0", 'complement', 'AND form'), ("A·B + (A·B)' = 1", 'complement', 'OR form, with X = A·B'),
    ("(A + B)·(A + B)' = 0", 'complement', 'AND form, with X = A + B'), ("(C')' = C", 'involution', ''),
    ("((A + B)')' = A + B", 'involution', 'with X = A + B'), ("P + Q = Q + P", 'commutative', 'OR form'),
    ("A·B = B·A", 'commutative', 'AND form'), ("C·D + E = E + C·D", 'commutative', 'OR form'),
    ("A + (B + C) = (A + B) + C", 'associative', 'OR form'), ("P·(Q·R) = (P·Q)·R", 'associative', 'AND form'),
    ("X + (Y·Z + W) = (X + Y·Z) + W", 'associative', 'OR form'),
    ("A·(B + C) = A·B + A·C", 'distributive', 'first form'),
    ("P + Q·R = (P + Q)·(P + R)", 'distributive', 'second form'),
    ("X·(Y + Z') = X·Y + X·Z'", 'distributive', 'first form'),
    ("(A + B)·(A + C) = A + B·C", 'distributive', 'second form, read from right to left'),
    ("P·Q + P·R = P·(Q + R)", 'distributive', 'first form, read from right to left: taking P out'),
    ("B·(C + D) = B·C + B·D", 'distributive', 'first form'), ("A + A·B = A", 'absorption', 'OR form'),
    ("X·(X + Y) = X", 'absorption', 'AND form'), ("P + P·Q·R = P", 'absorption', 'OR form, with Y = Q·R'),
    ("C·D + C·D·E = C·D", 'absorption', 'OR form, with X = C·D'), ("(A·B)' = A' + B'", 'De Morgan', 'second law'),
    ("(X + Y)' = X'·Y'", 'De Morgan', 'first law'), ("(P·Q·R)' = P' + Q' + R'", 'De Morgan', 'second law, '
     'three letters'), ("(A + B + C)' = A'·B'·C'", 'De Morgan', 'first law, three letters'),
    ("(P + Q)' = P'·Q'", 'De Morgan', 'first law'), ("A + A'·B = A + B", 'redundant literal', 'OR form'),
    ("X·(X' + Y) = X·Y", 'redundant literal', 'AND form'),
    ("P·Q + P'·R + Q·R = P·Q + P'·R", 'consensus', 'OR form'),
    ("(A + B) + 0 = A + B", 'identity', 'OR form, with X = A + B')]
SIMP20 = [
    ("P·Q + P·Q'", [("P·(Q + Q')", 'distributive'), ("P·1", 'complement'), ("P", 'identity')]),
    ("(A + B)·(A + B')", [("A + B·B'", 'distributive, second form'), ("A + 0", 'complement'), ("A", 'identity')]),
    ("A·(A' + B)", [("A·A' + A·B", 'distributive'), ("0 + A·B", 'complement'), ("A·B", 'identity')]),
    ("A + A'·B", [("(A + A')·(A + B)", 'distributive, second form'), ("1·(A + B)", 'complement'),
                  ("A + B", 'identity')]),
    ("A·B + A·B·C", [("A·B·(1 + C)", 'distributive'), ("A·B·1", 'null'), ("A·B", 'identity')]),
    ("(A + B)' + B", [("A'·B' + B", 'De Morgan'), ("(A' + B)·(B' + B)", 'distributive, second form'),
                      ("(A' + B)·1", 'complement'), ("A' + B", 'identity')]),
    ("(A·B)'·A", [("(A' + B')·A", 'De Morgan'), ("A'·A + B'·A", 'distributive'), ("0 + A·B'", 'complement, '
                                                                                   'commutative'),
                  ("A·B'", 'identity')]),
    ("A·B + A'·C + B·C", [("A·B + A'·C + B·C·(A + A')", 'complement, identity'),
                          ("A·B + A'·C + A·B·C + A'·B·C", 'distributive'),
                          ("A·B·(1 + C) + A'·C·(1 + B)", 'distributive'), ("A·B + A'·C", 'null, identity')]),
    ("X·(X + Y) + Y·(Y + Z)", [("X + Y·(Y + Z)", 'absorption'), ("X + Y", 'absorption')]),
    ("(A + A')·(B + C)", [("1·(B + C)", 'complement'), ("B + C", 'identity')]),
    ("A·B·C + A·B'·C", [("A·C·(B + B')", 'distributive'), ("A·C·1", 'complement'), ("A·C", 'identity')]),
    ("(A' + B')'", [("(A')'·(B')'", 'De Morgan'), ("A·B", 'involution')]),
    ("((A + B)'·C')'", [("((A + B)')' + (C')'", 'De Morgan'), ("A + B + C", 'involution')]),
    ("A'·B' + A'·B + A·B", [("A'·(B' + B) + A·B", 'distributive'), ("A'·1 + A·B", 'complement'),
                            ("A' + A·B", 'identity'), ("(A' + A)·(A' + B)", 'distributive, second form'),
                            ("1·(A' + B)", 'complement'), ("A' + B", 'identity')]),
    ("A·(A + B)·(A + B + C)", [("A·(A + B + C)", 'absorption'), ("A", 'absorption')]),
    ("(A + 1)·(B + 0) + C·C'", [("1·B + 0", 'null, identity, complement'), ("B", 'identity')]),
    ("A·B' + A'·B'", [("(A + A')·B'", 'distributive'), ("1·B'", 'complement'), ("B'", 'identity')]),
    ("(A + B)·(A' + B)", [("B + A·A'", 'commutative, distributive (second form)'), ("B + 0", 'complement'),
                          ("B", 'identity')]),
    ("A·B + (A·B)'", [("1", 'complement: X + X\' = 1 with X = A·B; a tautology')]),
    ("(A' + B)' + (A + B')'", [("(A')'·B' + A'·(B')'", 'De Morgan'), ("A·B' + A'·B", 'involution'),
                              ("A ⊕ B", 'this is XOR: 1 when A and B differ')])]


def s37():
    t = head('3.7', 'the other Boolean laws',
             'The book gives the Boolean laws with what their names mean, proves the distributive and De Morgan\'s '
             'laws algebraically, and simplifies expressions.',
             'gives the postulates, two more laws (redundant literal and consensus), every law proved with its '
             'truth table and many algebraically, a "name the law" drill with forty expressions, and twenty '
             'expressions to simplify with every step and its law.')
    t += table([('sometimes-asked-duality-tautology.md', 'Duals, tautologies and fallacies, with practice'),
                ('beyond-sop-pos-kmap.md', 'Beyond the syllabus: how engineers simplify with Karnaugh maps'),
                ('see-it-truth-table-maker.md', 'Check any law yourself: type each side and compare the columns')])
    t += '\n## Where the laws come from: the postulates\n\nFour **postulates**, rules accepted without proof, from ' \
         'which every law is proved:\n\n' + ''.join(f'{k}. {p}\n' for k, p in enumerate(POSTULATES, 1))
    t += ('\n## Two more laws\n\nThese two are not in the printed table. They are rarely asked, but they shorten '
          'many expressions.\n\n| Law | OR form | AND form | Why it works |\n|---|:-:|:-:|---|\n'
          '| **Redundant literal** | A + A\'·B = A + B | A·(A\' + B) = A·B | If A is 1, the OR is 1 anyway; if A is 0, '
          'A\' is 1, so A\'·B is just B: the A\' is not needed |\n'
          '| **Consensus** | A·B + A\'·C + B·C = A·B + A\'·C | (A + B)·(A\' + C)·(B + C) = (A + B)·(A\' + C) | When '
          'B·C is 1, either A is 1 (then A·B is 1) or A is 0 (then A\'·C is 1): B·C adds nothing new |\n\n')
    t += '## Every law proved with its truth table\n\nEach row of a table tries one combination; the two sides of a ' \
         'law give the same column in every row.\n\n'
    for name, f1, f2 in LAWS:
        t += f'### {name}\n\n'
        for f in [x for x in (f1, f2) if x]:
            l, r = f.split(' = ')
            ok(bl.equal(bl.parse(l), bl.parse(r)), f)
            letters = sorted(bl.names(bl.parse(l)) | bl.names(bl.parse(r)))
            t += f'**{f}**\n\n' + truth([l, r], letters=letters, names=[l, r]) + '\n'
        for start, steps in PROOFS.get(name, []):
            t += f'**Algebraically:** {chain(start, steps)}\n\n'
    t += ('## Name the law: forty expressions\n\nEach line is true for every row. Name the law it shows (the letters '
          'may stand for whole expressions).\n\n')
    ok(len(NAME40) == 40 and len({s for s, _, _ in NAME40}) == 40, 'forty different lines')
    for k, (s, law, form) in enumerate(NAME40, 1):
        l, r = s.split(' = ')
        ok(bl.equal(bl.parse(l), bl.parse(r)), s)
        t += f'**{k}.** {s}\n\n' + answer(f'The **{law}** law' + (f' ({form}).' if form else '.'))
    t += '## Twenty expressions to simplify\n\nSimplify each, naming the law at every step. Then check your answer ' \
         'with a truth table (or the truth-table maker).\n\n'
    for k, (start, steps) in enumerate(SIMP20, 1):
        t += f'**{k}.** {start}\n\n' + answer(chain(start, steps))
    ok(len(SIMP20) == 20)
    t += ('**In one line:** a **Boolean law** is true for **every** combination of inputs; prove one with a truth '
          'table (every row) or algebraically (laws already known, one step at a time, each named).\n')
    write('more-3-7-boolean-laws.md', t)


# ================================================================ 3.8
def s38():
    t = head('3.8', 'logic circuits',
             'The book draws circuits from expressions, reads circuits back as expressions, builds a circuit from '
             'NAND gates only, and turns sentences into circuits.',
             'gives the eight-row checks of the printed worked examples, the water-pump case study, twenty '
             'sentences turned into circuits, and, beyond the syllabus, how a computer adds two bits.')
    t += table([('questions/10-circuits.md', 'Thirty circuits to draw and read, every answer checked row by row'),
                ('questions/11-nand-nor-only.md', 'Circuits of NAND gates only and NOR gates only'),
                ('more-3-3-nand-nor-universal.md', 'NOT, AND and OR built from NAND or NOR gates only'),
                ('challenge-two-bits-three-results.md', 'Challenge: two bits for three results')])
    l, r = "(A·B + C')'", "(A' + B')·C"
    ok(bl.equal(bl.parse(l), bl.parse(r)))
    t += ('\n## Worked example 3, checked row by row\n\nThe book reads the circuit as Y = (A·B + C\')\' and simplifies '
          'it to (A\' + B\')·C. Both forms, row by row:\n\n' + truth([l, r], letters=['A', 'B', 'C']) +
          '\nThe last two columns match in all eight rows.\n\n')
    for title, ex, out, letters, pic, words in (
            ('Worked example 13: the lift', 'D·B + K', 'M', ['D', 'B', 'K'], 'c03-case-lift-v12.png',
             'The lift moves (M = 1) when the door is closed (D) and a button is pressed (B), or the emergency key '
             'is turned (K).'),
            ('Worked example 14: the phone', "(F + P)·L'", 'U', ['F', 'P', 'L'], 'c03-case-phone-v12.png',
             'The phone unlocks (U = 1) when the face matches (F) or the PIN is right (P), and it is not in lockdown '
             '(L).')):
        e = bl.parse(ex)
        t += f'## {title}, all eight rows\n\n{words}\n\n' + img(pic, f'{out} = {ex}', '300')
        t += truth([ex], letters=letters, names=[f'{out} = {ex}'])
        t += f'\nOutput column: {", ".join(map(str, col(ex, letters)))}.\n\n'
    ok(col('D·B + K', 'DBK') == [0, 1, 0, 1, 0, 1, 1, 1])
    ok(col("(F + P)·L'", 'FPL') == [0, 0, 1, 0, 1, 0, 1, 0])
    ok(not bl.equal(bl.parse("(F + P)·L'"), bl.parse("F + P·L'")), 'the brackets matter')
    t += ('*Why the brackets in U = (F + P)·L\'?* Without them, F + P·L\' would unlock a matching face even in '
          'lockdown (row F = 1, P = 0, L = 1 gives 1).\n\n')
    pump = "T'·W + S"
    ok(col(pump, 'TWS') == [0, 1, 1, 1, 0, 1, 0, 1] and bl.ev(bl.parse(pump), {'T': 1, 'W': 1, 'S': 0}) == 0)
    t += ('## Case study: the school\'s water pump\n\n**A school\'s water pump P runs when the tank is not full and the '
          'power is on, or when the caretaker presses the test switch.** Let T = 1 mean "the tank is full", W = 1 '
          '"the power is on", and S = 1 "the test switch is pressed". (i) Write the Boolean expression for P. '
          '(ii) How many rows has its truth table? (iii) Give the output column, for T, W, S = 000 to 111. '
          '(iv) Draw the circuit. (v) Does the pump run when the tank is full, the power is on and the switch is not '
          'pressed? [5 marks]\n\n' +
          answer('(i) **P = T\'·W + S**: "not full" is T\', "and" is ·, "or" is +. (ii) 2³ = **8** rows. '
                 '(iii) **0, 1, 1, 1, 0, 1, 0, 1**. (iv) A NOT for T\', an AND for T\'·W, an OR with S (the '
                 'circuit below). (v) **No**: T = 1, W = 1, S = 0 gives P = 0·1 + 0 = 0. *How to answer:* say what '
                 '1 means for each letter before writing the expression.') +
          img('c03-ec-pump-v12.png', 'The pump: P = T\'·W + S', '320') +
          truth([pump], letters=['T', 'W', 'S'], names=['P = ' + pump]) +
          '\n## Twenty sentences turned into circuits\n\nFor each sentence: say what 1 means for each letter, write '
          'the expression, then draw the circuit. Open the answer to see all three.\n\n')
    ok(len(SENT20) == 20)
    for k, (s, letters, out, outw, ex) in enumerate(SENT20, 1):
        e = bl.parse(ex)
        ok(set(letters) == bl.names(e) and out not in letters, s)
        ok(bl.show(e) == ex, 'shown as written: ' + ex)
        means = '; '.join(f'{v} = 1: {w}' for v, w in letters.items())
        t += f'**{k}.** {s}\n\n'
        t += answer(f'{means}; {out} = 1: {outw}.<br>**{out} = {ex}**\n\n'
                    f'![{out} = {ex}]({IMG}c03-sent-{k:02d}.png){{ width="300" }}')
        ok((REPO / 'book' / 'assets' / 'images' / 'ch03' / f'c03-sent-{k:02d}.png').exists())
    # spot checks of the meanings, by hand-picked rows
    ok(bl.ev(bl.parse("E·B'"), {'E': 1, 'B': 0}) == 1 and bl.ev(bl.parse("(T + F)'"), {'T': 0, 'F': 0}) == 1)
    ok(bl.ev(bl.parse("(D·E)'"), {'D': 1, 'E': 1}) == 0)
    t += ('## Beyond the syllabus: how a computer adds two bits\n\nAdding two bits A and B gives a **sum** bit S and a '
          '**carry** bit C, just as 7 + 5 in decimal gives 2 and a carry of 1. Look at the four rows: the sum is 1 '
          'when exactly one input is 1 (XOR), and the carry is 1 only when both are 1 (AND). So one XOR gate and one '
          'AND gate, the **half adder**, add two bits; chains of such circuits add whole numbers inside the CPU '
          '(Chapter 1).\n\n')
    t += truth(['A ⊕ B', 'A·B'], letters=['A', 'B'], names=['S = A ⊕ B', 'C = A·B']) + '\n'
    for a, b in itertools.product((0, 1), repeat=2):
        ok(a + b == 2 * (a & b) + (a ^ b))
    t += ('Read each row as a sum: 1 + 1 = 10 in binary (carry 1, sum 0).\n\n' +
          img('c03-half-adder.png', 'The half adder: S = A ⊕ B and C = A·B', '420') +
          '**In one line:** a **logic circuit** is gates joined by wires; draw it from an expression **inside out** '
          '(brackets, NOT, AND, OR), and read it back **from the inputs to the output**.\n')
    write('more-3-8-logic-circuits.md', t)


# ================================================================ revise, traps, index
TRAPS = [("A NAND gate gives 0 only when all inputs are 1", True, "It is AND turned round"),
         ("A NOR gate gives 1 when any input is 1", False, "NOR gives 1 only when all inputs are 0"),
         ("A + A' = 0", False, "A + A' = 1 (complement law); A·A' = 0"),
         ("(A')' = A", True, "Involution: the opposite of the opposite is the original"),
         ("A + B·C = (A + B)·(A + C)", True, "Distributive law, second form"),
         ("XOR is a universal gate", False, "Only NAND and NOR are universal"),
         ("A 3-input XOR gives 0 for 1, 1, 1", False, "Three 1s is an odd number, so XOR gives 1"),
         ("(A + B)' = A' + B'", False, "The sign must change too: (A + B)' = A'·B'"),
         ("1 + 1 = 1 in Boolean algebra", True, "+ is OR: one 1 is enough"),
         ("A truth table with 3 inputs has 6 rows", False, "Rows double with each input: 2³ = 8")]


def revise():
    checks = {0: col("(A·B)'", 'AB') == [1, 1, 1, 0], 1: col("(A + B)'", 'AB') == [1, 0, 0, 0],
              2: col("A + A'", 'A') == [1, 1], 3: bl.equal(bl.parse("(A')'"), bl.parse('A')),
              4: bl.equal(bl.parse('A + B·C'), bl.parse('(A + B)·(A + C)')), 6: col('A ⊕ B ⊕ C', 'ABC')[-1] == 1,
              7: not bl.equal(bl.parse("(A + B)'"), bl.parse("A' + B'")), 8: bl.ev(bl.parse('1 + 1'), {}) == 1}
    ok(all(checks.values()), 'traps')
    t = ('# Revise online: flashcards, glossary, the whole map, cover and recall\n\n*Chapter 3 · Revise. Use these '
         'the day before a test, and again a week later.*\n\n')
    t += table([('flashcards.md', 'Every term of the chapter on a card: say the meaning aloud, then turn it over'),
                ('glossary.md', 'Every term of the chapter, in alphabetical order, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map, section by section, with the key fact of every '
                 'concept'),
                ('revise-exam-bytes.md', 'The 17 exam tips printed in the chapter, in one place'),
                ('questions/index.md', 'About 290 questions with answers, by type')])
    t += ('\n## Cover and recall: the one-page revision card\n\nCover the right-hand column, say the answer aloud, '
          'then uncover it.\n\n| Ask yourself | Answer |\n|---|---|\n'
          '| How many rows for n inputs? | 2ⁿ (2, 4, 8, 16 for 1 to 4 inputs) |\n'
          '| AND gives 1 when … | every input is 1 |\n| OR gives 0 when … | every input is 0 |\n'
          '| NAND gives 0 when … | every input is 1 (AND turned round) |\n'
          '| NOR gives 1 when … | every input is 0 (OR turned round) |\n'
          '| XOR gives 1 when … | the inputs differ (an odd number of 1s) |\n'
          '| XNOR gives 1 when … | the inputs are the same (an even number of 1s) |\n'
          '| The universal gates | NAND and NOR |\n| The order of working | Brackets, NOT, AND, OR (B-N-A-O) |\n'
          '| De Morgan, first law | (A + B)\' = A\'·B\' |\n| De Morgan, second law | (A·B)\' = A\' + B\' |\n'
          '| Complement law | A + A\' = 1, A·A\' = 0 |\n| Absorption | A + A·B = A, A·(A + B) = A |\n'
          '| Dual | swap + and ·, and 0 and 1 |\n| Tautology, fallacy | 1 in every row; 0 in every row |\n\n'
          '## Traps: true or false?\n\nThe statements examiners use to catch you. Decide, then open the answer.\n\n')
    for k, (s, tf, why) in enumerate(TRAPS, 1):
        t += f'**{k}.** {s}\n\n' + answer(f'**{"True" if tf else "False"}.** {why}.')
    write('revise-online.md', t)


SEC = [('3.1', 'Boolean values, gates and truth tables', 'more-3-1-boolean-values-and-truth-tables.md',
        ['see-it-switches-and-rows.md']),
       ('3.2', 'NOT, AND, OR', 'more-3-2-not-and-or.md', ['see-it-gate-player.md']),
       ('3.3', 'NAND, NOR and the universal gates', 'more-3-3-nand-nor-universal.md', []),
       ('3.4', 'XOR, XNOR and all the gates together', 'more-3-4-xor-xnor-all-gates.md',
        ['see-it-staircase-switches.md', 'beyond-xnor.md', 'challenge-16-functions.md']),
       ('3.5', 'Truth tables for any expression', 'more-3-5-truth-tables.md',
        ['see-it-truth-table-maker.md', 'beyond-four-input-gates.md', 'beyond-sop-pos-kmap.md']),
       ('3.6', 'De Morgan\'s laws', 'more-3-6-de-morgan.md', ['see-it-de-morgan-venn.md']),
       ('3.7', 'The other Boolean laws', 'more-3-7-boolean-laws.md', ['sometimes-asked-duality-tautology.md']),
       ('3.8', 'Logic circuits', 'more-3-8-logic-circuits.md', ['challenge-two-bits-three-results.md'])]


def tag(name):
    if name.startswith(('beyond-', 'challenge-', 'compare-')):
        return '<span class="syl-tag syl-tag--further">Not in syllabus</span>'
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index(n_q):
    t = ('# Chapter 3: Boolean Logic and Logic Circuits\n\nThe online pages of Chapter 3 of *Computer Science with '
         'Python, CBSE Class XI*, section by section. The code printed in each section opens its "Online for" '
         'page, which links every page of that section. The tag says whether a page is for the exam.\n\n')
    used = set()
    for sec, title, page, pages in SEC:
        t += f'## {sec} {title}\n\n| Online page | Tag |\n|---|---|\n'
        for p in [page] + pages:
            ok((CH / p).exists(), p)
            t += f'| [{TITLE[p] if p != page else "Online for " + sec}]({p}) | {tag(p)} |\n'
            used.add(p)
        t += '\n'
    end = [('questions/index.md', f'Questions with answers, by type ({n_q})'),
           ('revise-online.md', 'Revise online: flashcards, glossary, the whole map, cover and recall, traps'),
           ('flashcards.md', 'Flashcards'), ('glossary.md', 'Glossary'),
           ('revise-chapter-map.md', 'The whole chapter map'),
           ('revise-exam-bytes.md', 'Exam Bytes: the 17 exam tips of the chapter')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    t += f'| [Boolean playground (opens in Google Colab)]({COLAB}) | {tag("x")} |\n'
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    write('index.md', t)


if __name__ == '__main__':
    see_switches(); see_gates(); see_staircase(); see_maker(); see_venn()
    read_titles()
    s31(); s32(); s33(); s34(); s35(); s36(); s37(); read_titles(); s38()
    revise()
    read_titles()
    qi = (CH / 'questions' / 'index.md').read_text(encoding='utf-8')
    n_q = int(re.search(r'\*\*(\d+) questions\*\*', qi).group(1))
    ok(270 <= n_q <= 310, 'about 290 questions online: %d' % n_q)
    index(n_q)
    print(N_OK, 'checks, 0 wrong;', n_q, 'questions online')
