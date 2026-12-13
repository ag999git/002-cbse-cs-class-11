"""Flowcharts of the printed questions Q22 and Q24-Q34 of Chapter 5 v8 (13 Dec 2026; plan ch05-online-plan-v8-1.md,
O-C, rule 6.33). Each algorithm is written once for 50-tools/flow_layout.py (drawing, pseudocode, Python), run on
many inputs and compared with a SEPARATE reference function written here, so a wrong box cannot pass. The walk-
through inputs are the numbers of the printed answers, and every printed result is asserted here."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent.parent / '50-tools'))
from flow_layout import make  # noqa: E402

Q = []   # (number, slug, title, question, algo, walk-through inputs, printed result, note)


def add(num, slug, title, question, steps, ref, cases, walks, printed, note='', types=None):
    tests = [(list(c), ref(*c)) for c in cases]
    algo = make(f'c05-ex-q{num}-{slug}', title, steps, tests, types)
    for w, p in zip(walks, printed):
        out, _ = algo.run(list(w))
        assert out == p, (num, w, out, p)
        assert algo.run_python(list(w)) == p, (num, w)
    Q.append((num, slug, title, question, algo, walks, printed, note))



def actions_of(algo, stream):
    """The actions (process boxes 'act = ...') a run passes through, in order."""
    _, trace = algo.run(list(stream))
    out = []
    for r in trace:
        nd = algo.node(r['step'])
        if nd.kind == 'process' and nd.do.startswith("act = '"):
            out.append(nd.do[7:-1])
    return out


def add_actions(num, slug, title, question, steps, ref, cases, walks, printed, note=''):
    """For an algorithm whose results are actions (rectangles), not printed values: checked by the actions it passes."""
    algo = make(f'c05-ex-q{num}-{slug}', title, steps, [], None)
    for c in cases:
        assert actions_of(algo, c) == ref(*c), (num, c, actions_of(algo, c))
    for w, p in zip(walks, printed):
        assert actions_of(algo, w) == p, (num, w)
    algo.tests = [(list(c), []) for c in cases]
    Q.append((num, slug, title, question, algo, walks, printed, note))


def num(v):
    return str(int(v)) if float(v) == int(v) else str(v)


# Q22 ------------------------------------------------------------ divide, with the check for 0
add(22, 'divide', 'Divide the first number by the second',
    'Write pseudocode that reads two numbers, divides the first by the second and displays the quotient.',
    [('in', ['a', 'b']),
     ('if', 'b == 0', [('out', "'Cannot divide by 0'", {'text': 'Print "Cannot\ndivide by 0"'})],
      [('do', 'q = a / b'), ('out', 'q')])],
    lambda a, b: ['Cannot divide by 0'] if b == 0 else [str(a / b)],
    [(17, 4), (9, 3), (5, 0), (0, 7), (-8, 2)], [(17, 4), (5, 0)], [['4.25'], ['Cannot divide by 0']],
    'The IF comes first because division by 0 has no answer: 0 is the boundary value of the divisor.')

# Q24 ------------------------------------------------------------ bill with 5% GST
add(24, 'bill-gst', 'The bill, and the bill with 5% GST',
    'Write pseudocode that reads the price and the quantity of an item, and prints the bill and the bill with 5% GST '
    'added.',
    [('in', ['price', 'quantity']), ('do', 'bill = price * quantity'), ('do', 'gst_bill = bill + bill * 5 / 100'),
     ('out', 'bill'), ('out', 'gst_bill')],
    lambda p, q: [str(p * q), str(p * q + p * q * 5 / 100)],
    [(120, 3), (100, 1), (250, 4), (99, 2)], [(120, 3)], [['360', '378.0']],
    'Python writes the bill with GST as 378.0, because dividing by 100 gives a decimal number; on paper it is ₹378.')

# Q25 ------------------------------------------------------------ aggregate and percentage
add(25, 'aggregate', 'The aggregate and the percentage of three subjects',
    'Write pseudocode that reads the marks (out of 100) in Computer Science, Mathematics and Physics, and works out the '
    'aggregate and the percentage.',
    [('in', ['cs', 'maths', 'physics']), ('do', 'aggregate = cs + maths + physics'),
     ('do', 'percentage = aggregate / 300 * 100'), ('out', 'aggregate'), ('out', 'percentage')],
    lambda a, b, c: [str(a + b + c), str((a + b + c) / 300 * 100)],
    [(84, 75, 90), (100, 100, 100), (33, 33, 33), (0, 50, 100)], [(84, 75, 90)], [['249', '83.0']],
    'Out of 300, because there are three subjects of 100 marks each.')

# Q26 ------------------------------------------------------------ child, teenager, adult


def ref_age(a):
    return ['Child' if a < 13 else 'Teenager' if a < 20 else 'Adult']


add(26, 'age', 'Child, Teenager or Adult',
    'Write pseudocode that prints "Child" for an age below 13, "Teenager" for 13 to 19 and "Adult" for 20 or more.',
    [('in', ['age']),
     ('if', 'age < 13', [('out', "'Child'", {'text': 'Print "Child"'})],
      [('if', 'age < 20', [('out', "'Teenager'", {'text': 'Print "Teenager"'})],
        [('out', "'Adult'", {'text': 'Print "Adult"'})])])],
    ref_age, [(a,) for a in range(0, 40)], [(12,), (13,), (20,)], [['Child'], ['Teenager'], ['Adult']],
    'The second question is only "age < 20?": the flowchart reaches it only when the age is not below 13.')

# Q27 ------------------------------------------------------------ accept 1 to 100, whole numbers only


def ref_accept(n):
    return ['ACCEPT' if n == int(n) and 1 <= n <= 100 else 'REJECT']


add(27, 'accept', 'Accept only whole numbers from 1 to 100 (the improved algorithm)',
    'An algorithm should accept only whole numbers from 1 to 100: INPUT n; IF (0 ≤ n) AND (n ≤ 100) THEN ACCEPT ELSE '
    'REJECT. Improve it.',
    [('in', ['n']),
     ('if', 'n == int(n) and 1 <= n and n <= 100', [('out', "'ACCEPT'", {'text': 'Print "ACCEPT"'})],
      [('out', "'REJECT'", {'text': 'Print "REJECT"'})], {'text': 'n whole AND\n1 ≤ n AND\nn ≤ 100?'})],
    ref_accept, [(0,), (1,), (100,), (101,), (5.5,), (50,), (-3,), (99.9,)],
    [(0,), (1,), (100,), (101,), (5.5,)], [['REJECT'], ['ACCEPT'], ['ACCEPT'], ['REJECT'], ['REJECT']],
    'The old algorithm accepted 0 and 5.5. The boundary values 0, 1, 100 and 101, and one fraction, show the fault.',
    types={'n': 'float'})

# Q28 ------------------------------------------------------------ colours


def ref_colour(n):
    if 5 <= n < 15:
        return ['GREEN']
    if 15 <= n < 25:
        return ['BLUE']
    if 25 <= n < 35:
        return ['ORANGE']
    return ['ALL COLOURS ARE BEAUTIFUL']


add(28, 'colours', 'GREEN, BLUE, ORANGE or ALL COLOURS ARE BEAUTIFUL',
    'Write an algorithm that reads a number and writes GREEN if it is from 5 up to 15 (15 not included), BLUE from 15 up '
    'to 25, ORANGE from 25 up to 35, and otherwise ALL COLOURS ARE BEAUTIFUL.',
    [('in', ['n']),
     ('if', '5 <= n and n < 15', [('out', "'GREEN'", {'text': 'Print GREEN'})],
      [('if', '15 <= n and n < 25', [('out', "'BLUE'", {'text': 'Print BLUE'})],
        [('if', '25 <= n and n < 35', [('out', "'ORANGE'", {'text': 'Print ORANGE'})],
          [('out', "'ALL COLOURS ARE BEAUTIFUL'", {'text': 'Print "ALL COLOURS\nARE BEAUTIFUL"'})],
          {'text': '25 ≤ n AND\nn < 35?'})], {'text': '15 ≤ n AND\nn < 25?'})], {'text': '5 ≤ n AND\nn < 15?'})],
    ref_colour, [(n,) for n in range(0, 45)], [(10,), (15,), (25,), (35,)],
    [['GREEN'], ['BLUE'], ['ORANGE'], ['ALL COLOURS ARE BEAUTIFUL']],
    '15 is BLUE, not GREEN, and 35 belongs to no colour range: every number falls in exactly one range.')

# Q29 ------------------------------------------------------------ largest and smallest of four
add(29, 'four-numbers', 'The largest and the smallest of four numbers',
    'Write an algorithm that reads four numbers and prints the largest and the smallest of them.',
    [('in', ['a', 'b', 'c', 'd']), ('do', 'large = a; small = a'),
     ('if', 'b > large', [('do', 'large = b')]), ('if', 'b < small', [('do', 'small = b')]),
     ('if', 'c > large', [('do', 'large = c')]), ('if', 'c < small', [('do', 'small = c')]),
     ('if', 'd > large', [('do', 'large = d')]), ('if', 'd < small', [('do', 'small = d')]),
     ('out', 'large'), ('out', 'small')],
    lambda a, b, c, d: [str(max(a, b, c, d)), str(min(a, b, c, d))],
    [(7, 3, 9, 3), (1, 2, 3, 4), (4, 3, 2, 1), (5, 5, 5, 5), (-1, -9, 0, 8), (2, 8, 8, 2)], [(7, 3, 9, 3)],
    [['9', '3']], 'The first number starts as both the largest and the smallest seen so far.')

# Q30 ------------------------------------------------------------ single digit, double digit, big (corrected)


def ref_digits(n):
    return ['Single Digit' if n < 10 else 'Double Digit' if n < 100 else 'Big']


def old_digits(n):
    return 'Single Digit' if n < 9 else 'Double Digit' if n < 99 else 'Big'


SIX = [5, 9, 47, 99, 100, 200]
assert [old_digits(n) == ref_digits(n)[0] for n in SIX] == [True, False, True, False, True, True]
add(30, 'digits', 'Single Digit, Double Digit or Big (the corrected algorithm)',
    'An algorithm should call a number "Single Digit", "Double Digit" or "Big": INPUT n; IF n < 9 THEN "Single Digit"; '
    'ELSE IF n < 99 THEN "Double Digit"; ELSE "Big". Verify it for 5, 9, 47, 99, 100 and 200, and correct it.',
    [('in', ['n']),
     ('if', 'n < 10', [('out', "'Single Digit'", {'text': 'Print\n"Single Digit"'})],
      [('if', 'n < 100', [('out', "'Double Digit'", {'text': 'Print\n"Double Digit"'})],
        [('out', "'Big'", {'text': 'Print "Big"'})])])],
    ref_digits, [(n,) for n in range(0, 250)], [(n,) for n in SIX], [ref_digits(n) for n in SIX],
    'The old tests "n < 9" and "n < 99" were wrong for 9 and 99; "n < 10" and "n < 100" are right for all six.')

# Q31 ------------------------------------------------------------ collect Rs 200


def ref_gifts(*g):
    total, out = 0, []
    for x in g:
        if total >= 200:
            break
        total += x
    return [str(total)]


GIFTS = (50, 20, 10, 50, 50, 20)
add(31, 'gifts', 'Collect ₹200 from your family',
    'You need ₹200 and collect it from your parents, uncles, aunts and grandparents, each of whom gives ₹10, ₹20 or '
    '₹50, until the total reaches ₹200. Write the algorithm.',
    [('do', 'total = 0'),
     ('while', 'total < 200', [('in', ['gift']), ('do', 'total = total + gift')]),
     ('out', 'total')],
    ref_gifts, [GIFTS, (50, 50, 50, 50), (20,) * 10, (50, 50, 50, 20, 50), (10,) * 20],
    [GIFTS], [['200']],
    'The loop asks "total < 200?", the same as stopping at "total ≥ 200". A last gift may take the total past 200 '
    '(180 + 50 = 230), so the test must not be "total = 200".')
_t, _seen = 0, []
for _g in GIFTS:
    _t += _g
    _seen.append(_t)
assert _seen == [50, 70, 80, 130, 180, 200]

# Q32 ------------------------------------------------------------ the light bulb (NCERT Example 4.2)
# Actions are rectangles (process boxes 'act = ...'), as the printed answer says; a run is checked by the actions it
# passes through, in order.


def ref_bulb(on, *rest):
    rest = list(rest)
    if on == 'No':
        out = ['Switch it on']
        if rest.pop(0) == 'Yes':
            return out
    else:
        out = []
    return out + (['Replace the bulb'] if rest.pop(0) == 'Yes' else ['Call an electrician'])


add_actions(32, 'bulb', 'The light bulb that does not glow',
    'A light bulb does not glow. If it is not switched on, switch it on; if it still does not glow, or was on already, '
    'check whether it is burnt out; replace a burnt-out bulb, otherwise call an electrician.',
    [('in', ['on'], 'str', {'text': 'Look: is the bulb\nswitched on?\n(Yes / No)'}),
     ('if', "on == 'Yes'", [('do', "now = 'No'", {'text': 'It still does not\nglow: now = No', 'pseudo': 'SET now = No'})],
      [('do', "act = 'Switch it on'", {'text': 'Switch it on', 'pseudo': 'SWITCH IT ON'}),
       ('in', ['now'], 'str', {'text': 'Look: does it\nglow now?\n(Yes / No)'})], {'text': 'Is the bulb\nswitched on?'}),
     ('if', "now == 'No'",
      [('in', ['burnt'], 'str', {'text': 'Look: is it burnt\nout? (Yes / No)'}),
       ('if', "burnt == 'Yes'", [('do', "act = 'Replace the bulb'", {'text': 'Replace the bulb', 'pseudo': 'REPLACE THE BULB'})],
        [('do', "act = 'Call an electrician'", {'text': 'Call an electrician', 'pseudo': 'CALL AN ELECTRICIAN'})],
        {'text': 'Is it\nburnt out?'})], [], {'text': 'Is it still\ndark?'})],
    ref_bulb, [('No', 'Yes'), ('No', 'No', 'Yes'), ('No', 'No', 'No'), ('Yes', 'Yes'), ('Yes', 'No')],
    [('No', 'Yes'), ('Yes', 'Yes'), ('No', 'No', 'No')],
    [['Switch it on'], ['Replace the bulb'], ['Switch it on', 'Call an electrician']],
    'The printed answer has three questions (switched on? glowing now? burnt out?). A flowchart drawn as blocks needs '
    'one more box: when the switch was already on, the bulb still does not glow, so both roads meet at "Is it still '
    'dark?". The "Look" boxes are where you look at the bulb: the input of this algorithm. Actions are rectangles; the '
    'questions are diamonds.')

# Q33 ------------------------------------------------------------ the water bill


def ref_water(u):
    if u <= 100:
        c = u * 5
    elif u <= 250:
        c = 100 * 5 + (u - 100) * 10
    else:
        c = 100 * 5 + 150 * 10 + (u - 250) * 20
    return [str(c + 75)]


add(33, 'water-bill', 'The monthly water bill',
    'Write an algorithm for the monthly water bill: the first 100 units at ₹5 a unit, the next 150 units at ₹10 a unit, '
    'and every unit above 250 at ₹20 a unit, plus a meter charge of ₹75.',
    [('in', ['units']),
     ('if', 'units <= 100', [('do', 'charge = units * 5')],
      [('if', 'units <= 250', [('do', 'charge = 100 * 5 + (units - 100) * 10',
                                {'text': 'charge = 500 +\n(units − 100) × 10'})],
        [('do', 'charge = 100 * 5 + 150 * 10 + (units - 250) * 20',
          {'text': 'charge = 2000 +\n(units − 250) × 20'})])]),
     ('do', 'bill = charge + 75'), ('out', 'bill')],
    ref_water, [(u,) for u in (0, 1, 80, 100, 101, 200, 250, 251, 300, 1000)], [(80,), (200,), (300,)],
    [['475'], ['1575'], ['3075']],
    '500 = 100 × 5 (the whole first slab) and 2000 = 100 × 5 + 150 × 10 (the first two slabs). Check the boundary '
    'values: 100 units give 575 and 250 units give 2,075.')
assert ref_water(100) == ['575'] and ref_water(250) == ['2075']

# Q34 ------------------------------------------------------------ going to school


def ref_school(holiday, *rest):
    if holiday == 'Yes':
        return ['Wake up', 'Stay at home']
    rain, bus = rest
    out = ['Wake up', 'Get ready, take the lunch box']
    if rain == 'Yes':
        out.append('Take an umbrella')
    out.append('Take the bus' if bus == 'Yes' else 'Ask a parent to drop you')
    return out + ['Reach school']


def A(text, box=None):
    return ('do', f"act = '{text}'", {'text': box or text, 'pseudo': text.upper()})


add_actions(34, 'school', 'Going to school, with the choices of a real morning',
    'An algorithm for going to school: wake up; get ready; take the lunch box; take the bus; get off the bus; reach '
    'school. Improve it to include other options.',
    [A('Wake up'),
     ('in', ['holiday'], 'str', {'text': 'Look: is it a\nholiday? (Yes / No)'}),
     ('if', "holiday == 'Yes'", [A('Stay at home')],
      [A('Get ready, take the lunch box', 'Get ready, take\nthe lunch box'),
       ('in', ['rain'], 'str', {'text': 'Look: is it\nraining? (Yes / No)'}),
       ('if', "rain == 'Yes'", [A('Take an umbrella')], [], {'text': 'Is it\nraining?'}),
       ('in', ['bus'], 'str', {'text': 'Look: is the bus\nat the stop?'}),
       ('if', "bus == 'Yes'", [A('Take the bus')], [A('Ask a parent to drop you', 'Ask a parent\nto drop you')],
        {'text': 'Is the bus\nat the stop?'}),
       A('Reach school')], {'text': 'Is it a\nholiday?'})],
    ref_school, [('Yes',), ('No', 'Yes', 'Yes'), ('No', 'No', 'No'), ('No', 'Yes', 'No'), ('No', 'No', 'Yes')],
    [('No', 'Yes', 'No'), ('Yes',)],
    [['Wake up', 'Get ready, take the lunch box', 'Take an umbrella', 'Ask a parent to drop you', 'Reach school'],
     ['Wake up', 'Stay at home']],
    'The first algorithm was only a sequence. The improved one has three choices (selection): a holiday, rain, and a '
    'missed bus. The "Look" boxes are the inputs: what you see that morning; the actions are rectangles.')

assert [q[0] for q in Q] == [22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34]

if __name__ == '__main__':
    for n, slug, title, question, algo, walks, printed, note in Q:
        print(n, algo.name, len(algo.nodes), 'boxes;', len(algo.tests), 'tests passed')
