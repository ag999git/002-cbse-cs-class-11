"""Chapter 16 full-colour pictures for the website, drawn by program (5 Dec 2026; online plan ch16-online-plan-v8-1.md,
O-E approved):
  c16-col-lucky-draw.png      O1   the store app's lucky-draw screen: orders 1001 to 1600, the winning order drawn by
                                   randint() (the printed run, seed 16), the code beside it
  c16-col-position-strip.png  O10  sizes.py: the six sizes with their positions, the values low and high can take,
                                   the two sizes that can never be printed, and the run S#M#L# (low 1, high 3)
Every value written in a picture is computed here by running the code in Python (no value typed by hand).
Run from the repository root:  python tools/ch16_pictures.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch16_common import IMG, checks, ok, run  # noqa: E402

FONT = 'Segoe UI'
MONO = 'Consolas'
INK = '#222222'
ORANGE = '#E8730C'
BLUE = '#2F6DB5'
GREEN = '#2E8B57'
RED = '#C62828'
PALE_O = '#FDE6CF'
PALE_B = '#DCE8F7'
PALE_G = '#DDF0E4'
GREY = '#9AA0A6'
PALE_GREY = '#EEEEEE'
plt.rcParams['font.family'] = FONT


def fig(w, h):
    f = plt.figure(figsize=(w, h))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return f, ax


def rbox(ax, x, y, w, h, fc, ec=INK, lw=1.2, r=0.08):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw))


def arrow(ax, a, b, color=INK, lw=1.6, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=14, color=color, lw=lw,
                                 connectionstyle=f'arc3,rad={rad}', shrinkA=2, shrinkB=2))


def save(f, name):
    p = IMG / name
    f.savefig(p, dpi=200, facecolor='white')
    plt.close(f)
    print('drew', name)
    return p


DRAW = ('import random\nwinner = random.randint(1001, 1600)\nprint("Lucky order:", winner)\n')


def lucky_draw():
    out = run(DRAW)
    winner = int(out.split(':')[1])
    ok(out == 'Lucky order: 1371\n', out)            # the printed run of draw.py (seed 16)
    f, ax = fig(8.0, 5.4)
    # the phone
    rbox(ax, 0.5, 0.25, 3.0, 4.9, '#1E1E1E', ec='#1E1E1E', r=0.32)
    rbox(ax, 0.65, 0.5, 2.7, 4.4, 'white', ec='white', r=0.12)
    rbox(ax, 0.65, 4.25, 2.7, 0.65, ORANGE, ec=ORANGE, r=0.12)
    ax.text(2.0, 4.57, "Today's lucky draw", ha='center', va='center', color='white', fontsize=13, weight='bold')
    ax.text(2.0, 3.95, 'Orders 1001 to 1600', ha='center', va='center', color=INK, fontsize=11)
    # a strip of order numbers with the winner marked
    nums = [winner - 2, winner - 1, winner, winner + 1, winner + 2]
    for i, n in enumerate(nums):
        x = 0.78 + i * 0.5
        win = n == winner
        rbox(ax, x, 3.25, 0.44, 0.42, ORANGE if win else PALE_GREY, ec=ORANGE if win else GREY, lw=1.0, r=0.05)
        ax.text(x + 0.22, 3.46, str(n), ha='center', va='center', fontsize=7.5, color='white' if win else INK,
                weight='bold' if win else 'normal')
    ax.text(0.78, 3.1, '…', fontsize=10, color=GREY, va='top')
    ax.text(3.22, 3.1, '…', fontsize=10, color=GREY, va='top', ha='right')
    rbox(ax, 0.9, 1.75, 2.2, 1.05, PALE_O, ec=ORANGE, lw=1.6, r=0.1)
    ax.text(2.0, 2.5, 'Winning order', ha='center', va='center', fontsize=10.5, color=INK)
    ax.text(2.0, 2.07, str(winner), ha='center', va='center', fontsize=22, weight='bold', color=ORANGE)
    ax.text(2.0, 1.3, 'wins a voucher!', ha='center', va='center', fontsize=10.5, color=GREEN, weight='bold')
    rbox(ax, 1.2, 0.68, 1.6, 0.38, BLUE, ec=BLUE, r=0.08)
    ax.text(2.0, 0.87, 'Draw again', ha='center', va='center', fontsize=10, color='white')
    # the code beside it
    rbox(ax, 4.15, 2.55, 3.6, 1.7, '#F7F7F7', ec=GREY, lw=1.0, r=0.06)
    for i, ln in enumerate(DRAW.rstrip().split('\n')):
        ax.text(4.3, 3.95 - i * 0.42, ln, fontsize=9.6, family=MONO, color=INK, va='center')
    arrow(ax, (4.15, 3.53), (3.12, 2.3), color=ORANGE, lw=2.0, rad=0.2)
    ax.text(4.2, 2.1, 'randint(1001, 1600) can give\nany order from 1001 to 1600,\nboth ends included: 600 orders,\n'
            'each with the same chance.', fontsize=10, color=INK, va='top')
    ax.text(4.2, 0.72, f'This run: {winner} (made with a seed,\nas in the book; yours will differ).', fontsize=9,
            color='#555555', va='top', style='italic')
    save(f, 'c16-col-lucky-draw.png')


SIZES = 'sizes = ["XS", "S", "M", "L", "XL", "XXL"]'


def position_strip():
    sizes = eval(run(SIZES + '\nprint(repr(sizes))').strip())  # the list itself, made by Python
    ok(len(sizes) == 6)
    run_out = run(SIZES + '\nlow, high = 1, 3\nfor i in range(low, high + 1):\n    print(sizes[i], end="#")\n')
    ok(run_out == 'S#M#L#')
    f, ax = fig(8.6, 4.4)
    x0, w, gap = 0.75, 1.1, 0.15
    y = 2.0
    for i, s in enumerate(sizes):
        x = x0 + i * (w + gap)
        never = i in (0, 5)
        run_pos = i in (1, 2, 3)
        fc = PALE_GREY if never else (PALE_O if run_pos else 'white')
        ec = GREY if never else (ORANGE if run_pos else INK)
        rbox(ax, x, y, w, 0.75, fc, ec=ec, lw=2.0 if run_pos else 1.2, r=0.06)
        ax.text(x + w / 2, y + 0.38, f'"{s}"', ha='center', va='center', fontsize=13, family=MONO,
                color=GREY if never else INK, weight='bold')
        ax.text(x + w / 2, y - 0.25, str(i), ha='center', va='center', fontsize=12, color=INK)
        if never:
            ax.text(x + w / 2, y - 0.62, 'never printed', ha='center', va='center', fontsize=9, color=RED)

    def bracket(i1, i2, yy, colour, label):
        xa = x0 + i1 * (w + gap) + 0.1
        xb = x0 + i2 * (w + gap) + w - 0.1
        ax.plot([xa, xa, xb, xb], [yy - 0.12, yy, yy, yy - 0.12], color=colour, lw=2.4)
        ax.text((xa + xb) / 2, yy + 0.08, label, ha='center', va='bottom', fontsize=11, color=colour, weight='bold')
    bracket(1, 3, 3.15, BLUE, 'low = randint(1, 3): position 1, 2 or 3')
    bracket(2, 4, 3.85, GREEN, 'high = randint(2, 4): position 2, 3 or 4')
    ax.text(0.2, y - 0.25, 'position', ha='left', va='center', fontsize=9, color='#555555')
    ax.text(4.3, 0.75, 'One run: low = 1, high = 3  →  range(1, 4)  →  prints  S#M#L#', ha='center', va='center',
            fontsize=11.5, color=ORANGE, weight='bold')
    ax.text(4.3, 0.3, 'Every output starts at sizes[low] and ends at sizes[high], with neighbours in order between.',
            ha='center', va='center', fontsize=10, color=INK)
    save(f, 'c16-col-position-strip.png')


if __name__ == '__main__':
    lucky_draw()
    position_strip()
    print(checks[0], 'checks')
