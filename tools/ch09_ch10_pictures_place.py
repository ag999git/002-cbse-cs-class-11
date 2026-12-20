"""(20 Dec 2026, book v7: Chapter 10's headings with their printed labels; the phone on the new 10.2 page, with its four
parts.) Put the ten full-colour pictures of tools/ch09_ch10_pictures.py on their section pages (3 Dec 2026; CP1-CP5 approved).
Each insertion is made once: an anchor that must occur exactly once, and a marker that must not be there yet.
Run from the repository root:  py -3.12 tools/ch09_ch10_pictures_place.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
U2 = ROOT / 'book' / 'unit-2'
P9 = U2 / '009-ch09-conditional-statements'
P10 = U2 / '010-ch10-loops'
I9 = '../../assets/images/ch09/'
I10 = '../../assets/images/ch10/'


def pic(folder, name, alt, caption, width=720):
    return '![%s](%s%s){ width="%d" }\n\n*%s*\n\n' % (alt, folder, name, width, caption)


INSERTS = [
    # ---------------------------------------------------------------- Chapter 9
    (P9 / 'more-9-2-blocks.md', '## Explained: Editors and the Tab key\n', 'before',
     '## Who indents the block?\n\n'
     'You do not count the spaces yourself. In IDLE, when a line ends with a colon and you press Enter, the cursor starts '
     'the next line four spaces in. Every line you type after that keeps the same four spaces, so it is inside the block. '
     'To end the block, press Backspace once: the cursor goes back to the left edge, and the next line is outside the '
     'block and runs whatever the condition was.\n\n'
     + pic(I9, 'c09-col-idle-indent.png',
           'IDLE puts the cursor four spaces in after a line ending with a colon; Backspace ends the block',
           'Left: Enter after `if marks >= 33:` and the cursor is already four spaces in. Right: the two indented lines '
           'are the block (orange band); `print("Result shown")`, at the left edge, runs for every input.')),
    (P9 / 'more-9-5-elif.md', '## Explained: Who gets exactly 75?\n', 'before',
     '## Explained: Only the first true condition counts\n\n'
     'The grade program of the book: read a percentage `per`; 90 and above is Grade A, 75 and above Grade B, 60 and above '
     'Grade C, anything lower Grade D. Its ladder asks `per >= 90`, then `per >= 75`, then `per >= 60`, and the `else` '
     'catches the rest. Python asks the questions from the top and **stops at the first one that is True**. The picture '
     'shows the four grades as bands on a bar from 0 to 100, and the questions Python asks for three percentages.\n\n'
     + pic(I9, 'c09-col-grade-bands.png',
           'The grade ladder as coloured bands from 0 to 100; for 40, 80 and 95 the questions Python asks, in order',
           'For 95 Python asks one question; for 80 two; for 40 all three, and the `else` gives Grade D. 95 is also '
           '>= 75, but that question is never asked.')),
    (P9 / 'more-9-8-programs.md', '## Beyond: The quadratic with complex roots\n', 'before',
     '## Three of the book\'s programs in pictures\n\n'
     '### A triangle from three sticks\n\n'
     '*Problem (the book\'s triangle.py):* three sticks have lengths a, b and c. Can they make a triangle? Not if one '
     'stick is longer than the other two put together: their ends cannot meet. The program asks one question joined by '
     '`or`: `a > b + c or b > a + c or c > a + b`. If it is True the screen says "No triangle"; otherwise "Triangle".\n\n'
     + pic(I9, 'c09-col-sticks.png',
           'Sticks of 4, 5 and 6 meet in a triangle; sticks of 1, 1 and 12 cannot meet: a gap of 10 is left',
           'Drawn to scale. For 4, 5, 6 all three parts are False: Triangle. For 1, 1, 12 the third part, 12 > 1 + 1, '
           'is True, and one True part is enough for `or`: No triangle.') +
     '### Leap year\n\n'
     '*Problem (the book\'s leap.py):* a year is a leap year, with a 29 February, when it is divisible by 4, except a '
     'century year (divisible by 100), which must also be divisible by 400. The program asks `y % 400 == 0` first, then '
     '`y % 100 == 0`, then `y % 4 == 0`, and stops at the first True one.\n\n'
     + pic(I9, 'c09-col-leap.png',
           'February of 1900, 2000, 2024 and 2026 drawn as calendars, with the questions the program asks for each year',
           '2000 and 2024 have a 29 February; 1900 and 2026 do not. For 2000 one question decides; for 1900 two; for 2024 '
           'and 2026 three (and for 2026 the `else`).') +
     '### The roots of a quadratic equation\n\n'
     '*Problem (the book\'s quadratic.py):* read a, b and c of ax² + bx + c = 0 and print its roots. The discriminant '
     'd = b² − 4ac decides: two different roots if d > 0, two equal roots if d = 0, no real roots if d < 0 (and "Not a '
     'quadratic" if a is 0). The roots are the values of x where the curve y = ax² + bx + c meets the x-axis, so the '
     'three branches are three pictures.\n\n'
     + pic(I9, 'c09-col-parabolas.png',
           'Three parabolas: one crosses the x-axis at 1 and 2, one touches it at -1, one never meets it',
           'The inputs 1, −3, 2 (d = 1), 1, 2, 1 (d = 0) and 1, 1, 1 (d = −3), with what quadratic.py prints for each.')),
    # ---------------------------------------------------------------- Chapter 10
    (P10 / 'more-10-4-range.md', '## Explained: How the values are made\n', 'before',
     '## See it: The three ranges in colour\n\n'
     'Each range below is drawn on a number line: a filled dot for every value the range gives, an arc for each step, and '
     'a hollow dot for the stop, which is never one of the values.\n\n'
     + pic(I10, 'c10-col-range.png',
           'range(5), range(2, 9, 2) and range(10, 0, -3) on number lines: filled values, hops of one step, the stop hollow',
           '`range(5)` gives 0, 1, 2, 3, 4; `range(2, 9, 2)` gives 2, 4, 6, 8; `range(10, 0, -3)` counts down and gives '
           '10, 7, 4, 1. In all three the stop is left out.')),
    (P10 / 'more-10-2-while.md', 'Each flowchart below is drawn box by box', 'before',
     '## Explained: A `while` loop from daily life: a phone charging\n\n'
     '*Problem:* a phone\'s battery is at 70%. While it is below 100%, the charger adds 10% and the phone shows the new '
     'level; when it reaches 100%, the phone shows "Full".\n\n'
     '```python\nbattery = 70\nwhile battery < 100:\n    battery = battery + 10\n    print("Charging:", battery, "%")\n'
     'print("Full")\n```\n\n'
     '*Output:*\n\n```text\nCharging: 80 %\nCharging: 90 %\nCharging: 100 %\nFull\n```\n\n'
     '*The four parts of its loop* (section 10.2):\n\n| Part | In the program | What it does |\n|---|---|---|\n'
     '| Initialise | `battery = 70` | gives the test something to look at before the loop |\n'
     '| Test | `while battery < 100:` | asked before every iteration: True at 70, 80, 90; False at 100 |\n'
     '| Body | `print("Charging:", battery, "%")` | the work of one iteration |\n'
     '| Update | `battery = battery + 10` | changes what the test looks at, so the test becomes False |\n\n'
     + pic(I10, 'c10-col-battery.png',
           'A battery at 70, 80, 90 and 100 percent; under each, the test battery < 100 and its answer',
           'The test `battery < 100` is asked before every step: True at 70, 80 and 90 (the body runs three times), '
           'False at 100, so the loop ends.')),
    (P10 / 'practice-loop-faults.md', '\n```python\ni = 1\nwhile i <= 3:\n    print(i)\n```\n\nCorrected:', 'after_first',
     '\n\nWhat you see in IDLE when you run it, and how to stop it:\n\n'
     + pic(I10, 'c10-col-ctrl-c.png',
           'IDLE: the shell fills with 1s; Ctrl+C stops the loop and Python shows KeyboardInterrupt',
           'The message is the one Python 3.12 gave when this program was stopped. The line it names (2 or 3) is the '
           'line the loop had reached when you pressed Ctrl+C, so it can differ from run to run.').rstrip('\n')),
    (P10 / 'more-10-8-patterns.md', '## Explained: How to plan any pattern\n', 'before',
     '## Explained: A nested loop is a digital clock\n\n'
     'A digital clock shows hours and minutes. For every single hour, the minutes go all the way from 00 to 59; only then '
     'does the hour move on by one, so a day has 24 × 60 = 1,440 minute readings. A nested loop works the same way: for '
     'every iteration of the outer loop, the inner loop makes all its iterations.\n\n'
     + pic(I10, 'c10-col-clock.png',
           'A digital clock: the hour is the outer loop, the minutes the inner loop; 09:59 is followed by 10:00',
           'The program `for hour in range(24):` / `for minute in range(60):` / `print(hour, minute)` prints 1,440 '
           'lines, from 0 0 to 23 59.')),
    (P10 / 'more-10-8-patterns.md', '\n**Answer.** The inner loop prints the stars of one row; print() ends the row.\n',
     'before',
     '\n' + pic(I10, 'c10-col-pattern1.png',
                'Pattern 1 as a grid: row r in its own colour, with its r stars numbered c = 0 to r - 1',
                'Row r is made by one iteration of the outer loop; its stars by the inner loop `range(r)`, which gives '
                'c = 0 to r − 1, that is r stars.').rstrip('\n') + '\n'),
]


def main():
    done = 0
    for path, anchor, where, text in INSERTS:
        s = path.read_text(encoding='utf-8')
        marker = text.split('](')[1].split(')')[0]          # the picture's path
        if marker in s:
            print('already there:', path.name, marker)
            continue
        assert s.count(anchor) == 1, (path.name, anchor[:50], s.count(anchor))
        if where == 'before':
            s = s.replace(anchor, text + anchor)
        else:
            s = s.replace(anchor, anchor[:anchor.rindex('Corrected:')] + text.lstrip('\n') + '\n\nCorrected:')
        assert not [ch for ch in s if ord(ch) < 32 and ch not in '\n\r\t']
        path.write_text(s, encoding='utf-8')
        done += 1
        print('placed', marker, 'on', path.name)
    print(done, 'placed')


if __name__ == '__main__':
    main()
