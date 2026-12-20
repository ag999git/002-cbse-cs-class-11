"""Chapter 13, the website update for book v8 (online plan ch13-online-plan-v7-1.md, O-B, 20 Dec 2026):
  - W3 (negative steps) in colour, as the "Online for 13.2" paragraph promises ("with the figure above in colour"):
    the same list and the same three slices as the printed line drawing, each slice in a colour of its own;
  - W1 (pop(), remove(), del) and W2 (sort() and sorted()): the printed line drawings, copied for the 13.7 page.
Every item, position and result is computed by Python and asserted.
Run from the repository root:  py -3.12 tools/ch13_v8_figures.py"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch13'
BOOK = ROOT.parents[1] / '01-all-chapters-of-cbse-11' / 'ch13-lists' / 'images'
for f in ('calibri.ttf', 'calibrib.ttf', 'consola.ttf', 'consolab.ttf'):
    font_manager.fontManager.addfont('C:/Windows/Fonts/' + f)
plt.rcParams['font.family'] = 'Calibri'
MONO = 'Consolas'
INK, BLUE, FILL, BACK = '#262626', '#1F4E79', '#EAF1F8', '#C55A11'
ROWS = ['#C55A11', '#2E8B57', '#7B3FA0']          # one colour for each slice: orange, green, purple


def negstep_colour():
    L = list(range(10, 101, 10))
    N = len(L)
    W, Hh = 6.6, 2.65
    fig = plt.figure(figsize=(W, Hh))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, Hh)
    ax.axis('off')
    bw, bh, x0, y = 0.37, 0.29, 2.6, 1.95
    for i, v in enumerate(L):
        ax.add_patch(Rectangle((x0 + i * bw, y), bw, bh, facecolor=FILL, edgecolor=INK, lw=0.7))
        ax.text(x0 + i * bw + bw / 2, y + bh / 2, str(v), fontsize=11, family=MONO, ha='center', va='center',
                color=INK, fontweight='bold')
        ax.text(x0 + i * bw + bw / 2, y + bh + 0.14, str(i), fontsize=9.5, family=MONO, ha='center', va='center',
                color=BLUE, fontweight='bold')
        ax.text(x0 + i * bw + bw / 2, y - 0.13, str(i - N), fontsize=8.5, family=MONO, ha='center', va='center',
                color=BACK)
    ax.text(x0 - 0.12, y + bh + 0.14, 'Position', fontsize=9, ha='right', va='center', color=BLUE, fontweight='bold')
    ax.text(x0 - 0.12, y + bh / 2, 'L', fontsize=10, family=MONO, ha='right', va='center', color=INK)
    ax.text(x0 - 0.12, y - 0.13, 'Backward', fontsize=9, ha='right', va='center', color=BACK, fontweight='bold')
    rows = [('L[7::-2]', L[7::-2], list(range(7, -1, -2)), None),
            ('L[8:2:-2]', L[8:2:-2], list(range(8, 2, -2)), 2),
            ('L[::-2]', L[::-2], list(range(N - 1, -1, -2)), None)]
    assert [r[1] for r in rows] == [[80, 60, 40, 20], [90, 70, 50], [100, 80, 60, 40, 20]]
    for r, (label, result, taken, stop) in enumerate(rows):
        col = ROWS[r]
        assert [L[i] for i in taken] == result == eval(label, {'L': L})
        yy = y - 0.6 - r * 0.52
        for i in taken:
            ax.add_patch(Rectangle((x0 + i * bw + 0.06, yy - 0.09), bw - 0.12, 0.18, facecolor=col, edgecolor='none'))
        for i, j in zip(taken, taken[1:]):
            ax.add_patch(FancyArrowPatch((x0 + i * bw + bw / 2, yy + 0.1), (x0 + j * bw + bw / 2, yy + 0.1),
                                         connectionstyle='arc3,rad=0.5', arrowstyle='->', mutation_scale=8, color=col, lw=1))
        if stop is not None:                              # the stop position: marked, not taken
            ax.add_patch(Rectangle((x0 + stop * bw + 0.04, yy - 0.12), bw - 0.08, 0.24, facecolor='none',
                                   edgecolor=col, lw=1.2, linestyle=(0, (2, 1.5))))
            ax.text(x0 + stop * bw - 0.02, yy, 'stop', fontsize=8.5, ha='right', va='center', color=col)
        ax.text(0.02, yy + 0.07, label, fontsize=10, family=MONO, va='center', color=col, fontweight='bold')
        ax.text(0.02, yy - 0.13, '→ ' + str(result), fontsize=9, family=MONO, va='center', color=col, fontweight='bold')
    p = IMG / 'c13-col-negstep.png'
    fig.savefig(p, dpi=300, facecolor='white')
    plt.close(fig)
    print('drew', p.name)


if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    negstep_colour()
    for name in ('c13-pop-remove-del-v5-2.png', 'c13-sort-sorted-v5-2.png'):
        shutil.copy(BOOK / name, IMG / name)
        print('copied', name)
