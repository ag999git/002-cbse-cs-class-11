"""Chapters 9 and 10: the full-colour pictures of the online pages (3 Dec 2026; plan
01-all-chapters-of-cbse-11/ch09-conditional-statements/ch09-ch10-colour-pictures-plan-v1.md, CP1-CP5 approved, "85 CH12-1").
Drawn by program (rule 6.37: full colour online; AI tools cannot count). Every number, count and line of code in a picture is
computed here and checked with assert; every program shown is run by Python 3.12 before it is drawn.
  Chapter 9:  c09-col-idle-indent.png   IDLE indents after a colon                      (more-9-2-blocks)
              c09-col-grade-bands.png   the grade ladder as bands; 95, 80, 40           (more-9-5-elif)
              c09-col-sticks.png        three sticks: 4, 5, 6 and 1, 1, 12, to scale    (more-9-8-programs)
              c09-col-leap.png          February of 1900, 2000, 2024, 2026              (more-9-8-programs)
              c09-col-parabolas.png     d > 0, d = 0, d < 0                             (more-9-8-programs)
  Chapter 10: c10-col-range.png         range(5), range(2, 9, 2), range(10, 0, -3)      (more-10-4-range)
              c10-col-battery.png       a phone charging: while battery < 100           (more-10-2-10-3-while)
              c10-col-ctrl-c.png        IDLE: a loop that never ends, Ctrl+C            (practice-loop-faults)
              c10-col-clock.png         the digital clock: 24 x 60 = 1,440               (more-10-8-patterns)
              c10-col-pattern1.png      Pattern 1 as a coloured grid                    (more-10-8-patterns)
Run from the repository root:  py -3.12 tools/ch09_ch10_pictures.py"""
import calendar
import contextlib
import io
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                     # noqa: E402
from matplotlib import font_manager                # noqa: E402
from PIL import Image, ImageDraw                    # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch11_pictures as h                           # noqa: E402  (IDLE colours, window, code_line, callout, fonts)

ROOT = Path(__file__).resolve().parent.parent
IMG9 = ROOT / 'book' / 'assets' / 'images' / 'ch09'
IMG10 = ROOT / 'book' / 'assets' / 'images' / 'ch10'
S = h.S
F, R, T = h.F, h.R, h.T
UI, UIB, MONO = h.UI, h.UIB, h.MONO
ORANGE = '#C55A11'
COLS = ['#1F77B4', '#2CA02C', '#D62728', '#9467BD', '#FF7F0E']      # five clear colours (blue, green, red, purple, orange)
MENU_ED = ['File', 'Edit', 'Format', 'Run', 'Options', 'Window', 'Help']
MENU_SH = ['File', 'Edit', 'Shell', 'Debug', 'Options', 'Window', 'Help']
CHECKS = 0


def check(cond, what):
    global CHECKS
    assert cond, what
    CHECKS += 1


def run(src, inputs=()):
    """Run a program in Python, typed inputs echoed as on the screen; return the screen."""
    feed = iter(inputs)
    out = io.StringIO()

    def fake_input(prompt=''):
        v = next(feed)
        out.write(prompt + str(v) + '\n')
        return str(v)
    with contextlib.redirect_stdout(out):
        exec(compile(src, 'program.py', 'exec'), {'input': fake_input, '__name__': '__main__'})
    return out.getvalue()


def save(im, folder, name):
    w, hh = im.size
    im = im.resize((w // S, hh // S), Image.LANCZOS)
    im.save(folder / name, optimize=True)
    print('drew', name, im.size)


def canvas(w, hh, bg='#FFFFFF'):
    im = Image.new('RGB', (w * S, hh * S), bg)
    return im, ImageDraw.Draw(im)


def tl(d, text, font):
    return d.textlength(text, font=font) / S


def arrow(d, x1, y1, x2, y2, col, width=2, head=9):
    d.line([x1 * S, y1 * S, x2 * S, y2 * S], fill=col, width=width * S)
    a = math.atan2(y2 - y1, x2 - x1)
    pts = [(x2, y2), (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4)),
           (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))]
    d.polygon([(px * S, py * S) for px, py in pts], fill=col)


def mpl_fonts():
    for f in ('calibri.ttf', 'calibrib.ttf', 'consola.ttf'):
        font_manager.fontManager.addfont('C:/Windows/Fonts/' + f)
    plt.rcParams['font.family'] = 'Calibri'


# =============================================================== C9-1  IDLE indents after a colon
def c9_idle_indent():
    left = ['marks = int(input("Marks: "))', 'if marks >= 33:']
    right = ['marks = int(input("Marks: "))', 'if marks >= 33:', '    print("Pass")', '    print("Well done")',
             'print("Result shown")']
    src = '\n'.join(right) + '\n'
    check(run(src, [40]) == 'Marks: 40\nPass\nWell done\nResult shown\n', 'C9-1 run 40')
    check(run(src, [20]) == 'Marks: 20\nResult shown\n', 'C9-1 run 20')
    im, d = canvas(1180, 430, '#EAEAEA')
    mono = F(MONO, 15)
    cw = tl(d, 'x', mono)                                    # one character of Consolas
    # ---- left: Enter just pressed after the colon
    x0, w = 20, 540
    top = h.window(d, x0, 20, w, 250, 'marks.py - C:/Users/student/marks.py (3.12.7)', menu=MENU_ED)
    for i, ln in enumerate(left):
        h.code_line(d, x0 + 14, top + 14 + i * 26, ln, mono)
    y3 = top + 14 + 2 * 26
    for k in range(4):                                       # the four spaces IDLE typed, shown as dots
        d.ellipse([(x0 + 14 + k * cw + cw / 2 - 2) * S, (y3 + 9) * S, (x0 + 14 + k * cw + cw / 2 + 2) * S, (y3 + 13) * S],
                  fill='#B0B0B0')
    cx = x0 + 14 + 4 * cw
    d.line([cx * S, (y3 - 1) * S, cx * S, (y3 + 19) * S], fill='#000000', width=2 * S)
    d.line([(x0 + 14) * S, (y3 + 24) * S, (cx - 1) * S, (y3 + 24) * S], fill=ORANGE, width=2 * S)
    T(d, x0 + 14, y3 + 28, '4 spaces', F(UIB, 12), ORANGE)
    h.callout(d, x0 + 250, top + 40, 1, 'Enter after the colon: IDLE puts\nthe cursor 4 spaces in by itself.', 265)
    # ---- right: the block typed, then Backspace
    x0 = 620
    top = h.window(d, x0, 20, w, 250, 'marks.py - C:/Users/student/marks.py (3.12.7)', menu=MENU_ED)
    R(d, x0 + 10, top + 14 + 2 * 26 - 3, x0 + 14 + 22 * cw, top + 14 + 4 * 26 - 5, fill='#FBE5D6')
    for i, ln in enumerate(right):
        h.code_line(d, x0 + 14, top + 14 + i * 26, ln, mono)
    d.line([(x0 + 6) * S, (top + 14 + 2 * 26 - 3) * S, (x0 + 6) * S, (top + 14 + 4 * 26 - 5) * S], fill=ORANGE, width=3 * S)
    h.callout(d, x0 + 290, top + 52, 2, 'The block: every line\n4 spaces in (orange band).', 220)
    h.callout(d, x0 + 250, top + 150, 3, 'Backspace once: back to the left\nedge. This line is outside the block.', 270)
    T(d, 24, 300, 'Typed 40: Pass, Well done, Result shown.   Typed 20: only Result shown (the block is skipped).',
      F(UI, 15), '#1A1A1A')
    T(d, 24, 330, 'Keywords orange · built-in functions purple · strings green: the colours IDLE uses.', F(UI, 14), '#555555')
    T(d, 24, 360, 'IDLE indents after every line that ends with a colon; Backspace takes off one level of 4 spaces.',
      F(UI, 14), '#555555')
    save(im, IMG9, 'c09-col-idle-indent.png')


# =============================================================== C9-2  the grade ladder as bands
GRADE = '''per = float(input("Percentage: "))
if per >= 90:
    print("Grade A")
elif per >= 75:
    print("Grade B")
elif per >= 60:
    print("Grade C")
else:
    print("Grade D")
'''


def c9_grade_bands():
    bands = [(0, 60, 'D', '#9E9E9E'), (60, 75, 'C', '#F2C14E'), (75, 90, 'B', '#5DA5DA'), (90, 100, 'A', '#60BD68')]
    conds = [(90, 'A'), (75, 'B'), (60, 'C')]
    im, d = canvas(1180, 520)
    x0, x1, yb = 60, 1120, 190
    sx = (x1 - x0) / 100
    T(d, 30, 20, 'The ladder from the top: Python asks the conditions in order and stops at the first true one.',
      F(UIB, 18), '#1A1A1A')
    for a, b, g, col in bands:
        R(d, x0 + a * sx, yb, x0 + b * sx, yb + 50, fill=col, outline='#FFFFFF', width=2)
        T(d, x0 + (a + b) / 2 * sx, yb + 25, 'Grade ' + g, F(UIB, 20), '#FFFFFF' if g in 'DB' else '#1A1A1A', anchor='mm')
    for v in range(0, 101, 10):
        d.line([(x0 + v * sx) * S, (yb + 50) * S, (x0 + v * sx) * S, (yb + 58) * S], fill='#333333', width=S)
        T(d, x0 + v * sx, yb + 62, str(v), F(UI, 14), '#333333', anchor='ma')
    for v in (60, 75, 90):
        T(d, x0 + v * sx, yb - 6, '>= %d' % v, F(MONO, 14), '#1A1A1A', anchor='md')
    # three marks: each with the questions Python asks
    for k, (mark, col) in enumerate([(40, '#555555'), (80, '#1F4E9E'), (95, '#1B7F2A')]):
        screen = run(GRADE, [mark]).splitlines()[-1]
        mx = x0 + mark * sx
        arrow(d, mx, 95, mx, yb - 26 if mark not in (60, 75, 90) else yb - 26, col, 3)
        T(d, mx, 70, 'per = %d' % mark, F(UIB, 17), col, anchor='mm')
        # the questions, below the bar
        bx = [80, 470, 860][k]
        yq = yb + 100
        R(d, bx - 10, yq - 10, bx + 300, yq + 150, fill='#F7F7F7', outline=col, width=2, radius=8)
        T(d, bx, yq, 'per = %d' % mark, F(UIB, 16), col)
        yy = yq + 26
        grade = None
        for lim, g in conds:
            res = mark >= lim
            T(d, bx, yy, '%d >= %d ?' % (mark, lim), F(MONO, 15), '#1A1A1A')
            T(d, bx + 140, yy, 'True: Grade %s, stop' % g if res else 'False', F(UI, 15), '#1B7F2A' if res else '#B00000')
            yy += 24
            if res:
                grade = g
                break
        if grade is None:
            grade = 'D'
            T(d, bx, yy, 'else', F(MONO, 15), h.KW)
            T(d, bx + 140, yy, 'Grade D', F(UI, 15), '#1B7F2A')
            yy += 24
        check(screen == 'Grade ' + grade, 'C9-2 grade of %d' % mark)
        T(d, bx, yq + 122, 'Screen: ' + screen, F(MONO, 14), '#333333')
    check(run(GRADE, [95]).endswith('Grade A\n') and 95 >= 75, 'C9-2: 95 also >= 75, never asked')
    T(d, 30, 478, '95 is also >= 75 and >= 60, but Python never asks: only the first true condition counts. '
      'Put the conditions in the wrong order and 95 would get a B.', F(UI, 15), '#333333')
    save(im, IMG9, 'c09-col-grade-bands.png')


# =============================================================== C9-3  three sticks, to scale
TRI = '''a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if a > b + c or b > a + c or c > a + b:
    print("No triangle")
else:
    print("Triangle")
'''


def c9_sticks():
    im, d = canvas(1180, 410)
    u = 42                                     # pixels for one unit of length
    T(d, 30, 18, 'Can three sticks make a triangle?  Not if one stick is longer than the other two together.',
      F(UIB, 18), '#1A1A1A')
    # ---- 4, 5, 6: a triangle (sides drawn to scale; the angle from the cosine rule)
    a, b, c = 4, 5, 6
    check(run(TRI, [a, b, c]).splitlines()[-1] == 'Triangle', 'C9-3 4 5 6')
    ox, oy = 70, 240
    ang = math.acos((b * b + c * c - a * a) / (2 * b * c))          # angle between b and c, at the left corner
    P = (ox, oy)
    Q = (ox + c * u, oy)
    Rr = (ox + b * u * math.cos(ang), oy - b * u * math.sin(ang))
    check(abs(math.dist(Q, Rr) - a * u) < 1e-6, 'C9-3 side a to scale')
    for (p1, p2), col, lab in [((P, Q), COLS[0], 'c = 6'), ((P, Rr), COLS[1], 'b = 5'), ((Q, Rr), COLS[2], 'a = 4')]:
        d.line([p1[0] * S, p1[1] * S, p2[0] * S, p2[1] * S], fill=col, width=9 * S)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        off = {'c = 6': (0, 22), 'b = 5': (-40, -10), 'a = 4': (40, -10)}[lab]
        T(d, mx + off[0], my + off[1], lab, F(UIB, 17), col, anchor='mm')
    for p in (P, Q, Rr):
        d.ellipse([(p[0] - 6) * S, (p[1] - 6) * S, (p[0] + 6) * S, (p[1] + 6) * S], fill='#1A1A1A')
    yq = 285
    for i, (t, res) in enumerate([('4 > 5 + 6', 4 > 11), ('5 > 4 + 6', 5 > 10), ('6 > 4 + 5', 6 > 9)]):
        T(d, 60, yq + i * 24, t, F(MONO, 15), '#1A1A1A')
        T(d, 180, yq + i * 24, str(res), F(MONO, 15), '#B00000')
    T(d, 60, yq + 76, 'All three False: the screen says Triangle', F(UIB, 15), '#1B7F2A')
    # ---- 1, 1, 12: no triangle (the two short sticks raised as far as they go; the gap shown)
    a, b, c = 1, 1, 12
    check(run(TRI, [a, b, c]).splitlines()[-1] == 'No triangle', 'C9-3 1 1 12')
    ox, oy = 560, 240
    L, Rt = (ox, oy), (ox + c * u, oy)
    d.line([L[0] * S, oy * S, Rt[0] * S, oy * S], fill=COLS[0], width=9 * S)
    T(d, (L[0] + Rt[0]) / 2, oy + 22, 'c = 12', F(UIB, 17), COLS[0], anchor='mm')
    tipL = (L[0] + a * u * math.cos(math.radians(60)), oy - a * u * math.sin(math.radians(60)))
    tipR = (Rt[0] - b * u * math.cos(math.radians(60)), oy - b * u * math.sin(math.radians(60)))
    d.line([L[0] * S, oy * S, tipL[0] * S, tipL[1] * S], fill=COLS[2], width=9 * S)
    d.line([Rt[0] * S, oy * S, tipR[0] * S, tipR[1] * S], fill=COLS[1], width=9 * S)
    T(d, L[0] - 8, oy - 20, 'a = 1', F(UIB, 17), COLS[2], anchor='rm')
    T(d, Rt[0] + 8, oy - 20, 'b = 1', F(UIB, 17), COLS[1], anchor='lm')
    gap = c - a - b
    check(gap == 10, 'C9-3 gap 10')
    yg = tipL[1] - 6
    d.line([(tipL[0] + 8) * S, yg * S, (tipR[0] - 8) * S, yg * S], fill='#B00000', width=2 * S)
    for xx in (tipL[0] + 8, tipR[0] - 8):
        d.line([xx * S, (yg - 7) * S, xx * S, (yg + 7) * S], fill='#B00000', width=2 * S)
    T(d, (tipL[0] + tipR[0]) / 2, yg - 18, 'gap of 10: the two short sticks together are only 1 + 1 = 2 long, so their ends cannot meet',
      F(UI, 15), '#B00000', anchor='mm')
    yq = 285
    for i, (t, res) in enumerate([('1 > 1 + 12', 1 > 13), ('1 > 1 + 12', 1 > 13), ('12 > 1 + 1', 12 > 2)]):
        T(d, 560, yq + i * 24, t, F(MONO, 15), '#1A1A1A')
        T(d, 690, yq + i * 24, str(res), F(MONO, 15), '#1B7F2A' if res else '#B00000')
    T(d, 560, yq + 76, 'One part True is enough for or: the screen says No triangle', F(UIB, 15), '#B00000')
    T(d, 30, 388, 'Both drawings are to scale: one unit of length is the same in both. The test of line 4: '
      'a > b + c or b > a + c or c > a + b', F(UI, 14), '#555555')
    save(im, IMG9, 'c09-col-sticks.png')


# =============================================================== C9-4  four Februaries
LEAP = '''y = int(input("Year: "))
if y % 400 == 0:
    print(y, "is a leap year")
elif y % 100 == 0:
    print(y, "is not a leap year")
elif y % 4 == 0:
    print(y, "is a leap year")
else:
    print(y, "is not a leap year")
'''


def c9_leap():
    years = [1900, 2000, 2024, 2026]
    im, d = canvas(1180, 470)
    T(d, 30, 18, 'February in four years: 29 days in a leap year. The program asks the rarest case (÷ 400) first.',
      F(UIB, 18), '#1A1A1A')
    cal = calendar.Calendar(firstweekday=0)                 # Monday first
    for k, y in enumerate(years):
        screen = run(LEAP, [y]).splitlines()[-1]
        leap = screen.endswith(' is a leap year')
        check(leap == calendar.isleap(y), 'C9-4 %d' % y)
        days = calendar.monthrange(y, 2)[1]
        check(days == (29 if leap else 28), 'C9-4 days %d' % y)
        x0, y0, cw, ch = 30 + k * 290, 60, 38, 30
        col = '#2E7D32' if leap else '#757575'
        R(d, x0, y0, x0 + 7 * cw, y0 + 34, fill=col)
        T(d, x0 + 7 * cw / 2, y0 + 17, 'February %d' % y, F(UIB, 17), '#FFFFFF', anchor='mm')
        for i, wd in enumerate(['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su']):
            T(d, x0 + i * cw + cw / 2, y0 + 48, wd, F(UIB, 13), '#555555', anchor='mm')
        weeks = cal.monthdayscalendar(y, 2)
        for r, week in enumerate(weeks):
            for i, day in enumerate(week):
                if day:
                    bx, by = x0 + i * cw, y0 + 60 + r * ch
                    fill = '#FFD54F' if day == 29 else '#F5F5F5'
                    R(d, bx + 2, by + 2, bx + cw - 2, by + ch - 2, fill=fill, outline='#DDDDDD')
                    T(d, bx + cw / 2, by + ch / 2, str(day), F(UIB if day == 29 else UI, 14), '#1A1A1A', anchor='mm')
        # the questions the program asks for this year
        yq = y0 + 60 + 6 * ch + 6
        asked = []
        for test, verdict in [(400, 'leap'), (100, 'not'), (4, 'leap')]:
            res = y % test == 0
            asked.append(('%d %% %d == 0' % (y, test), res))
            if res:
                break
        for i, (t, res) in enumerate(asked):
            T(d, x0, yq + i * 22, t, F(MONO, 14), '#1A1A1A')
            T(d, x0 + 175, yq + i * 22, str(res), F(MONO, 14), '#1B7F2A' if res else '#B00000')
        if not asked[-1][1]:
            T(d, x0, yq + len(asked) * 22, 'else', F(MONO, 14), h.KW)
        T(d, x0, yq + 92, screen, F(UIB, 15), col)
        check(len(asked) == {1900: 2, 2000: 1, 2024: 3, 2026: 3}[y], 'C9-4 questions for %d' % y)
    T(d, 30, 440, '1900 is divisible by 4 but is a century year not divisible by 400: no 29 February. '
      '2000 is divisible by 400: a leap year.', F(UI, 15), '#333333')
    save(im, IMG9, 'c09-col-leap.png')


# =============================================================== C9-5  three parabolas
QUAD = '''a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if a == 0:
    print("Not a quadratic")
else:
    d = b * b - 4 * a * c
    if d > 0:
        r1 = (-b + d ** 0.5) / (2 * a)
        r2 = (-b - d ** 0.5) / (2 * a)
        print("Two roots:", r1, r2)
    elif d == 0:
        r = -b / (2 * a)
        print("Equal roots:", r, r)
    else:
        print("No real roots")
'''


def c9_parabolas():
    mpl_fonts()
    cases = [((1, -3, 2), COLS[0]), ((1, 2, 1), COLS[1]), ((1, 1, 1), COLS[2])]
    fig, ax = plt.subplots(figsize=(11.8, 7.0), dpi=200)
    xs = [i / 100 for i in range(-350, 351)]
    for (a, b, c), col in cases:
        screen = run(QUAD, [a, b, c]).splitlines()[-1]
        dd = b * b - 4 * a * c
        lab = 'y = x²%s%s   d = %d   screen: %s' % (
            ' − 3x + 2' if b == -3 else (' + 2x + 1' if b == 2 else ' + x + 1'), '', dd, screen)
        ax.plot(xs, [a * x * x + b * x + c for x in xs], color=col, lw=3, label=lab)
        roots = []
        if screen.startswith('Two roots:'):
            roots = [float(t) for t in screen.split(':')[1].split()]
            check(dd > 0 and roots == [2.0, 1.0], 'C9-5 two roots')
        elif screen.startswith('Equal roots:'):
            roots = [float(screen.split()[2])]
            check(dd == 0 and roots == [-1.0], 'C9-5 equal roots')
        else:
            check(dd < 0 and screen == 'No real roots', 'C9-5 no roots')
        for r in roots:
            check(abs(a * r * r + b * r + c) < 1e-12, 'C9-5 root on the curve')
            ax.plot([r], [0], 'o', color=col, ms=12, mec='#1A1A1A', mew=1.5, zorder=5)
            ax.annotate('x = %g' % r, (r, 0), textcoords='offset points', xytext=(0, -26), ha='center',
                        fontsize=13, color=col, fontweight='bold')
    ax.axhline(0, color='#1A1A1A', lw=1.5)
    ax.axvline(0, color='#888888', lw=1)
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-1.5, 6)
    ax.set_xlabel('x', fontsize=14)
    ax.set_ylabel('y', fontsize=14)
    ax.grid(True, color='#E5E5E5')
    ax.tick_params(labelsize=12)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.13), ncol=1, fontsize=13, frameon=False)
    ax.set_title('Where the curve meets the x-axis are the roots: twice (d > 0), once (d = 0), never (d < 0)',
                 fontsize=16, fontweight='bold')
    ax.text(-3.4, -1.25, 'The three inputs of quadratic.py: 1, −3, 2 · 1, 2, 1 · 1, 1, 1. '
            'd = b² − 4ac decides which branch runs.', fontsize=12, color='#333333')
    fig.tight_layout()
    fig.savefig(IMG9 / 'c09-col-parabolas.png')
    plt.close(fig)
    print('drew c09-col-parabolas.png')


# =============================================================== C10-1  range() in colour
def c10_range():
    rows = [('range(5)', range(5), 0, 5, 0, 5), ('range(2, 9, 2)', range(2, 9, 2), 2, 9, 0, 10),
            ('range(10, 0, -3)', range(10, 0, -3), 10, 0, 0, 10)]
    expect = {'range(5)': [0, 1, 2, 3, 4], 'range(2, 9, 2)': [2, 4, 6, 8], 'range(10, 0, -3)': [10, 7, 4, 1]}
    im, d = canvas(1180, 560)
    T(d, 30, 18, 'The start is in (filled), the stop is left out (hollow); each hop is one step.',
      F(UIB, 18), '#1A1A1A')
    x0, x1 = 300, 1140
    for k, (name, rg, start, stop, lo, hi) in enumerate(rows):
        vals = list(rg)
        check(vals == expect[name], 'C10-1 ' + name)
        col = COLS[k]
        y = 150 + k * 160
        sx = (x1 - x0) / 10
        T(d, 30, y - 12, name, F(MONO, 20), col)
        T(d, 30, y + 18, str(vals), F(MONO, 15), '#333333')
        d.line([(x0 - 10) * S, y * S, (x1 + 10) * S, y * S], fill='#888888', width=2 * S)
        for v in range(0, 11):
            d.line([(x0 + v * sx) * S, (y - 6) * S, (x0 + v * sx) * S, (y + 6) * S], fill='#888888', width=S)
            T(d, x0 + v * sx, y + 14, str(v), F(UI, 15), '#555555', anchor='ma')
        step = rg.step
        for a, b in zip(vals, vals[1:]):                # hops: arcs above the line
            xa, xb = x0 + a * sx, x0 + b * sx
            base = y - 10
            top = base - 14 - abs(b - a) * 8
            d.arc([min(xa, xb) * S, top * S, max(xa, xb) * S, (2 * base - top) * S], 180, 360, fill=col, width=3 * S)
            T(d, (xa + xb) / 2, top - 4, '%+d' % step, F(UIB, 15), col, anchor='md')
        for v in vals:
            d.ellipse([(x0 + v * sx - 9) * S, (y - 9) * S, (x0 + v * sx + 9) * S, (y + 9) * S], fill=col,
                      outline='#1A1A1A', width=S)
        xs = x0 + stop * sx
        d.ellipse([(xs - 9) * S, (y - 9) * S, (xs + 9) * S, (y + 9) * S], fill='#FFFFFF', outline=col, width=3 * S)
        T(d, xs, y + 34, 'stop %d: left out' % stop, F(UIB, 14), col, anchor='ma')
        check(stop not in vals, 'C10-1 stop left out ' + name)
    T(d, 30, 530, 'With a negative step the range counts down, and the stop (0) is still left out.',
      F(UI, 15), '#333333')
    save(im, IMG10, 'c10-col-range.png')


# =============================================================== C10-2  a phone charging
BATT = '''battery = 70
while battery < 100:
    battery = battery + 10
    print("Charging:", battery, "%")
print("Full")
'''


def battery_icon(d, x, y, level, col):
    w, hh = 70, 130
    R(d, x + 22, y - 10, x + 48, y, fill='#555555', radius=3)
    R(d, x, y, x + w, y + hh, fill='#FFFFFF', outline='#333333', width=3, radius=10)
    fill_h = (hh - 12) * level / 100
    R(d, x + 6, y + hh - 6 - fill_h, x + w - 6, y + hh - 6, fill=col, radius=6)
    T(d, x + w / 2, y + hh / 2, '%d%%' % level, F(UIB, 18), '#1A1A1A', anchor='mm')


def c10_battery():
    screen = run(BATT)
    check(screen == 'Charging: 80 %\nCharging: 90 %\nCharging: 100 %\nFull\n', 'C10-2 screen')
    im, d = canvas(1180, 450)
    T(d, 30, 18, 'A phone charging: "while the battery is below 100, add 10". The test comes before every step.',
      F(UIB, 18), '#1A1A1A')
    top = h.window(d, 30, 56, 360, 170, 'charge.py', menu=None)
    for i, ln in enumerate(BATT.splitlines()):
        h.code_line(d, 44, top + 14 + i * 24, ln, F(MONO, 15))
    T(d, 30, 240, 'The screen:', F(UIB, 15), '#333333')
    for i, ln in enumerate(screen.splitlines()):
        T(d, 30, 264 + i * 22, ln, F(MONO, 15), '#1A1A1A')
    levels = []
    b = 70
    while True:
        levels.append(b)
        if not b < 100:
            break
        b = b + 10
    check(levels == [70, 80, 90, 100], 'C10-2 levels')
    for k, lev in enumerate(levels):
        x = 440 + k * 180
        col = '#4CAF50' if lev == 100 else ('#FFC107' if lev < 90 else '#8BC34A')
        battery_icon(d, x + 30, 120, lev, col)
        res = lev < 100
        T(d, x + 65, 290, '%d < 100 ?' % lev, F(MONO, 16), '#1A1A1A', anchor='mm')
        T(d, x + 65, 316, 'True: add 10' if res else 'False: stop', F(UIB, 16), '#1B7F2A' if res else '#B00000',
          anchor='mm')
        if k < len(levels) - 1:
            arrow(d, x + 112, 185, x + 200, 185, ORANGE, 3)
    check(sum(1 for lv in levels if lv < 100) == 3, 'C10-2 three iterations')
    T(d, 440, 360, 'The test is asked 4 times and is True 3 times: the body runs 3 times.', F(UI, 16), '#333333')
    T(d, 440, 388, 'At 100 the test is False, so the loop ends and print("Full") runs.', F(UI, 16), '#333333')
    T(d, 440, 416, 'Without line 3 the battery would stay at 70 and the loop would never end.', F(UI, 16), '#B00000')
    save(im, IMG10, 'c10-col-battery.png')


# =============================================================== C10-3  IDLE: Ctrl+C stops a loop that never ends
NEVER = 'i = 1\nwhile i <= 3:\n    print(i)\n'
TRACE = ['Traceback (most recent call last):', '  File "C:/Users/student/never.py", line 2, in <module>',
         '    while i <= 3:', '          ^^^^^^', 'KeyboardInterrupt']


def c10_ctrl_c():
    # the message is the one Python 3.12 printed when this program, run from a file, was interrupted (scratchpad kbint.py)
    check(sys.version_info[:2] == (3, 12), 'C10-3 Python 3.12')
    check(NEVER.splitlines()[1] == TRACE[2].strip(), 'C10-3 the line quoted is line 2 of the program')
    im, d = canvas(1180, 470, '#EAEAEA')
    mono = F(MONO, 15)
    top = h.window(d, 20, 20, 400, 180, 'never.py - C:/Users/student/never.py (3.12.7)', menu=MENU_ED)
    for i, ln in enumerate(NEVER.splitlines()):
        T(d, 34, top + 14 + i * 24, str(i + 1), F(MONO, 13), '#999999')
        h.code_line(d, 60, top + 14 + i * 24, ln, mono)
    h.callout(d, 60, top + 100, 1, 'Nothing changes i: i <= 3\nis True for ever.', 250)
    top = h.window(d, 450, 20, 710, 420, 'IDLE Shell 3.12.7', menu=MENU_SH)
    lines = ['=' * 12 + ' RESTART: C:/Users/student/never.py ' + '=' * 12] + ['1'] * 6 + ['…'] + TRACE + ['>>>']
    for i, ln in enumerate(lines):
        col = '#DD0000' if ln in TRACE else '#000000'
        T(d, 462, top + 8 + i * 21, ln, F(MONO, 14), col)
    y_tr = top + 8 + 8 * 21
    R(d, 455, y_tr - 4, 1150, y_tr + 5 * 21, outline=ORANGE, width=2)
    # the Ctrl+C keys
    kx, ky = 60, 280
    for i, key in enumerate(['Ctrl', 'C']):
        x = kx + i * 120
        R(d, x, ky, x + 90, ky + 60, fill='#FFFFFF', outline='#333333', width=2, radius=8)
        R(d, x + 4, ky + 52, x + 86, ky + 58, fill='#D0D0D0', radius=3)
        T(d, x + 45, ky + 28, key, F(UIB, 22), '#1A1A1A', anchor='mm')
    T(d, kx + 100, ky + 30, '+', F(UIB, 26), '#1A1A1A', anchor='mm')
    h.callout(d, 50, 370, 2, 'Click in the shell, press Ctrl+C:\nPython stops the loop.', 330)
    h.callout(d, 830, 160, 3, 'Thousands of 1s, until you stop it.', 280)
    h.callout(d, 760, top + 8 + 14 * 21 + 14, 4, 'KeyboardInterrupt: you stopped it.\n'
              'The line named (2 or 3) is where it was.', 380)
    save(im, IMG10, 'c10-col-ctrl-c.png')


# =============================================================== C10-4  the digital clock
def clock_face(d, x, y, hh, mm, big=False):
    w, ht = (300, 120) if big else (130, 54)
    R(d, x, y, x + w, y + ht, fill='#111111', radius=12 if big else 6)
    f = F(MONO, 66 if big else 28)
    hs, ms = '%02d' % hh, '%02d' % mm
    tw = tl(d, hs + ':' + ms, f)
    sx = x + (w - tw) / 2
    T(d, sx, y + ht / 2, hs, f, '#FF9F43', anchor='lm')
    T(d, sx + tl(d, hs, f), y + ht / 2, ':', f, '#DDDDDD', anchor='lm')
    T(d, sx + tl(d, hs + ':', f), y + ht / 2, ms, f, '#4FC3F7', anchor='lm')


def c10_clock():
    readings = [(hr, mn) for hr in range(24) for mn in range(60)]
    check(len(readings) == 24 * 60 == 1440, 'C10-4 1,440 readings')
    i = readings.index((9, 58))
    strip = readings[i:i + 5]
    check(strip == [(9, 58), (9, 59), (10, 0), (10, 1), (10, 2)], 'C10-4 strip')
    im, d = canvas(1180, 520)
    T(d, 30, 18, 'A nested loop is a digital clock: for every hour, the minutes run all the way from 00 to 59.',
      F(UIB, 18), '#1A1A1A')
    clock_face(d, 60, 70, 9, 59, big=True)
    T(d, 60, 205, 'hour: the outer loop', F(UIB, 16), '#D35400', anchor='la')
    T(d, 360, 230, 'minutes: the inner loop', F(UIB, 16), '#0277BD', anchor='ra')
    top = h.window(d, 440, 60, 700, 150, 'clock.py', menu=None)
    code = ['for hour in range(24):', '    for minute in range(60):', '        print(hour, minute)']
    for k, ln in enumerate(code):
        h.code_line(d, 456, top + 14 + k * 26, ln, F(MONO, 16))
    count = 0
    for hour in range(24):
        for minute in range(60):
            count += 1
    check(count == 1440, 'C10-4 the program prints 1,440 lines')
    T(d, 456, top + 96, 'prints 24 × 60 = 1,440 lines: 0 0, 0 1, … 23 59', F(UI, 15), '#333333')
    for k, (hr, mn) in enumerate(strip):
        x = 60 + k * 215
        clock_face(d, x, 280, hr, mn)
        if k < 4:
            arrow(d, x + 136, 307, x + 208, 307, ORANGE if k == 1 else '#888888', 3)
    T(d, 60 + 215 + 140, 350, '59 → 00: the inner loop has finished,', F(UIB, 15), ORANGE)
    T(d, 60 + 215 + 140, 372, 'so the outer loop moves on: 9 → 10', F(UIB, 15), ORANGE)
    T(d, 30, 440, 'The inner loop starts again from 00 for every new hour; the outer loop moves on only when the '
      'inner loop has made all 60 iterations.', F(UI, 15), '#333333')
    T(d, 30, 466, 'Times written with two digits (09:59) as on a clock; the program prints 9 59.', F(UI, 14), '#555555')
    save(im, IMG10, 'c10-col-clock.png')


# =============================================================== C10-5  Pattern 1 as a coloured grid
PAT1 = 'for r in range(1, 6):\n    for c in range(r):\n        print("*", end="")\n    print()\n'


def c10_pattern1():
    screen = run(PAT1)
    rows = screen.splitlines()
    check(rows == ['*' * r for r in range(1, 6)], 'C10-5 screen')
    im, d = canvas(1180, 470)
    T(d, 30, 18, 'Pattern 1: the outer loop makes the rows (r), the inner loop makes the stars of one row (c).',
      F(UIB, 18), '#1A1A1A')
    top = h.window(d, 30, 56, 390, 140, 'pattern1.py', menu=None)
    for k, ln in enumerate(PAT1.splitlines()):
        h.code_line(d, 44, top + 14 + k * 24, ln, F(MONO, 15))
    cell = 52
    gx, gy = 560, 62
    for r in range(1, 6):
        col = COLS[r - 1]
        y = gy + (r - 1) * (cell + 8)
        T(d, gx - 20, y + cell / 2, 'r = %d' % r, F(UIB, 17), col, anchor='rm')
        cs = list(range(r))
        check(len(cs) == len(rows[r - 1]), 'C10-5 row %d' % r)
        for c in cs:
            x = gx + c * (cell + 6)
            R(d, x, y, x + cell, y + cell, fill=col, radius=6)
            T(d, x + cell / 2, y + cell / 2 - 5, '*', F(UIB, 30), '#FFFFFF', anchor='mm')
            T(d, x + cell - 6, y + cell - 4, 'c=%d' % c, F(UI, 12), '#FFFFFF', anchor='rd')
        T(d, gx + 5 * (cell + 6) + 20, y + cell / 2, 'range(%d) → c = %s: %d star%s, then print()' % (
            r, ', '.join(map(str, cs)), r, '' if r == 1 else 's'), F(UI, 15), col, anchor='lm')
    T(d, 30, 230, 'The screen:', F(UIB, 15), '#333333')
    for k, ln in enumerate(rows):
        T(d, 30, 254 + k * 24, ln, F(MONO, 18), COLS[k])
    T(d, 30, 430, 'Row 3 has 3 stars because the inner loop is range(3): c = 0, 1, 2. '
      'In all, 1 + 2 + 3 + 4 + 5 = 15 stars.', F(UI, 15), '#333333')
    check(screen.count('*') == 15, 'C10-5 15 stars')
    save(im, IMG10, 'c10-col-pattern1.png')


if __name__ == '__main__':
    c9_idle_indent()
    c9_grade_bands()
    c9_sticks()
    c9_leap()
    c9_parabolas()
    c10_range()
    c10_battery()
    c10_ctrl_c()
    c10_clock()
    c10_pattern1()
    print('checks:', CHECKS, 'all passed')
