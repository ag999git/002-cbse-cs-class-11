"""Chapter 14, the website update for book v8 (online plan ch14-online-plan-v6-1.md, O-B, 20 Dec 2026):
  - W1 (a list inside a tuple, 14.4) and W2 (the swap in two steps, 14.6) in colour, as the "Online for 14.4" and
    "Online for 14.6" paragraphs promise ("with the figure above in colour"): the printed drawings of the chapter's
    tools/figures_new_v5_2.py, drawn again with the same values and a colour palette: tuples in blue boxes, lists in
    green boxes, the item that changes in yellow, packing in orange, unpacking in blue;
  - W3 (names and items counted, 14.6) and W4 (descending order, 14.5): the printed line drawings, copied for the
    section pages.
Every value and message is asserted by the printed figures' own code (it runs Python on each one).
Run from the repository root:  py -3.12 tools/ch14_v8_figures.py"""
import importlib.util
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch14'
CHAP = ROOT.parents[1] / '01-all-chapters-of-cbse-11' / 'ch14-tuples'
spec = importlib.util.spec_from_file_location('fig14', CHAP / 'tools' / 'figures_new_v5_2.py')
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)
from matplotlib.patches import Rectangle  # noqa: E402

TUPLE, LIST, CHANGED = '#DDEBF7', '#E2F0D9', '#FFD966'


def boxes(ax, items, x0, y, bw, bh, size=10, dark=(), brackets='()', blank=()):
    """FIG.boxes in colour: a tuple's boxes blue, a list's green, the changed item yellow."""
    fill = LIST if brackets == '[]' else TUPLE
    cx = []
    for i, v in enumerate(items):
        ax.add_patch(Rectangle((x0 + i * bw, y), bw, bh, facecolor=CHANGED if i in dark else fill, edgecolor=FIG.INK,
                               lw=0.8))
        if i not in blank:
            FIG.txt(ax, x0 + i * bw + bw / 2, y + bh / 2, str(v), size, family=FIG.MONO, ha='center', va='center',
                    color=FIG.INK, fontweight='bold')
        cx.append(x0 + i * bw + bw / 2)
    if brackets:
        FIG.txt(ax, x0 - 0.04, y + bh / 2, brackets[0], 15, ha='right', va='center', color=FIG.GREY)
        FIG.txt(ax, x0 + len(items) * bw + 0.04, y + bh / 2, brackets[1], 15, ha='left', va='center', color=FIG.GREY)
    return cx


def colour(fn, printed, web):
    FIG.IMG = IMG
    FIG.boxes = boxes
    FIG.OR2 = CHANGED              # the swap's unpacked values (step 2) are the new values: yellow
    fn()
    (IMG / printed).replace(IMG / web)
    (IMG / printed.replace('.png', '-grey.png')).unlink(missing_ok=True)
    print('  ->', web)


if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    colour(FIG.list_inside, 'c14-list-inside-v5-2.png', 'c14-col-list-inside.png')
    colour(FIG.swap, 'c14-swap-v5-2.png', 'c14-col-swap.png')
    for name in ('c14-unpack-count-v5-2.png', 'c14-descending-v5-2.png'):
        shutil.copy(CHAP / 'images' / name, IMG / name)
        print('copied', name)
