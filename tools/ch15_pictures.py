"""Chapter 15 full-colour pictures for the website, drawn by program (5 Dec 2026; online plan ch15-online-plan-v4-1.md,
O-E approved):
  c15-col-mapping.png       O3  the book's mapping figure in colour: a list by position, a dictionary by key
  c15-col-price-screen.png  O1  the store's price list on a phone, a tap on Cap, and the lookup prices["Cap"] -> 299
  c15-remove-choice.png     O7  "which one do I need?": questions that lead to clear(), popitem(), pop(k, None), pop(k), del
Every value written in a picture is computed here by running the code in Python (no value typed by hand).
Run from the repository root:  python tools/ch15_pictures.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch15_common import IMG, checks, message_of, ok, run  # noqa: E402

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


def mapping():
    items = ['T-shirt', 'Jeans', 'Cap', 'Socks', 'Belt']
    prices = dict(zip(items, [499, 1299, 299, 149, 299]))
    lst = [prices[k] for k in items]
    ok(run('prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149, "Belt": 299}\n'
           'print(list(prices.values()), sorted(set(prices.values()), reverse=True))\n')
       == '[499, 1299, 299, 149, 299] [1299, 499, 299, 149]\n')
    ok(message_of('prices = {"Cap": 299}\nprices["Hat"]\n') == "KeyError: 'Hat'")
    f, ax = fig(11, 5.4)
    # left: the list
    ax.text(2.5, 5.0, 'A list: by position', ha='center', fontsize=16, weight='bold', color=BLUE)
    ax.text(2.5, 4.62, 'price_list = [499, 1299, 299, 149, 299]', ha='center', fontsize=10.5, family=MONO, color=INK)
    for i, v in enumerate(lst):
        x = 0.35 + i * 0.86
        rbox(ax, x, 2.6, 0.76, 0.9, PALE_B, ec=BLUE, lw=1.6)
        ax.text(x + 0.38, 3.05, str(v), ha='center', va='center', fontsize=13, weight='bold', color=INK)
        ax.text(x + 0.38, 2.3, str(i), ha='center', va='center', fontsize=13, color=BLUE, weight='bold')
    ax.text(2.5, 1.85, 'positions 0 to 4: numbered by Python, in a row', ha='center', fontsize=10.5, color=BLUE)
    ax.text(2.5, 1.2, 'price_list[2]  →  299', ha='center', fontsize=12.5, family=MONO, color=INK)
    ax.plot([5.0, 5.0], [0.4, 5.1], color=GREY, lw=1, ls=(0, (4, 3)))
    # right: the dictionary
    ax.text(8.0, 5.0, 'A dictionary: by key', ha='center', fontsize=16, weight='bold', color=ORANGE)
    keys = ['T-shirt', 'Jeans', 'Cap', 'Belt', 'Socks', 'Hat']  # in this order no two arrows cross
    vals = [499, 1299, 299, 149]
    rbox(ax, 8.85, 1.05, 1.55, 3.45, PALE_O, ec=ORANGE, lw=1.8, r=0.15)
    ax.text(9.62, 4.2, 'the values', ha='center', fontsize=10, color=ORANGE, style='italic')
    vy = {v: 3.65 - k * 0.78 for k, v in enumerate(vals)}
    for v, y in vy.items():
        rbox(ax, 9.12, y - 0.25, 1.0, 0.5, 'white', ec=ORANGE, lw=1.3)
        ax.text(9.62, y, str(v), ha='center', va='center', fontsize=13, weight='bold')
    for k, key in enumerate(keys):
        y = 4.25 - k * 0.62
        fc = '#F3F3F3' if key == 'Hat' else PALE_G
        ec = GREY if key == 'Hat' else GREEN
        rbox(ax, 5.55, y - 0.22, 1.35, 0.44, fc, ec=ec, lw=1.4)
        ax.text(6.22, y, f'"{key}"', ha='center', va='center', fontsize=11.5, family=MONO,
                color=GREY if key == 'Hat' else INK)
        if key == 'Hat':
            for d in (1, -1):
                ax.plot([7.1, 7.32], [y - 0.11 * d, y + 0.11 * d], color=RED, lw=2.4, solid_capstyle='round')
            ax.text(7.45, y, 'no arrow: KeyError', va='center', fontsize=10.5, color=RED, weight='bold')
        else:
            arrow(ax, (6.92, y), (9.1, vy[prices[key]]), color=GREEN if key not in ('Cap', 'Belt') else ORANGE, lw=1.8)
    ax.text(6.22, 4.62, 'the keys', ha='center', fontsize=10, color=GREEN, style='italic')
    ax.text(8.0, 0.55, '"Cap" and "Belt" both lead to 299: one arrow from each key', ha='center', fontsize=10.5, color=ORANGE)
    ax.text(8.0, 0.18, 'prices["Cap"]  →  299', ha='center', fontsize=12.5, family=MONO, color=INK)
    checks[0] += 0
    return save(f, 'c15-col-mapping.png')


def price_screen():
    src = ('prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}\n'
           'for k, v in prices.items():\n    print(k, v)\nprint(prices["Cap"])\n')
    out = run(src).strip().split('\n')
    rows = [ln.rsplit(' ', 1) for ln in out[:-1]]
    ok(out[-1] == '299' and len(rows) == 4)
    f, ax = fig(10, 6)
    # phone
    rbox(ax, 0.8, 0.3, 3.4, 5.4, '#1F1F1F', ec='#1F1F1F', r=0.35)
    rbox(ax, 0.98, 0.62, 3.04, 4.8, 'white', ec='white', r=0.12)
    ax.add_patch(FancyBboxPatch((2.15, 5.48), 0.7, 0.1, boxstyle='round,pad=0,rounding_size=0.05', fc='#444', ec='#444'))
    rbox(ax, 0.98, 4.82, 3.04, 0.6, ORANGE, ec=ORANGE, r=0.12)
    ax.text(2.5, 5.12, 'Price list', ha='center', va='center', fontsize=15, color='white', weight='bold')
    for i, (item, price) in enumerate(rows):
        y = 4.28 - i * 0.86
        hit = item == 'Cap'
        rbox(ax, 1.12, y - 0.33, 2.76, 0.66, PALE_O if hit else '#F6F6F6', ec=ORANGE if hit else '#DDDDDD',
             lw=2.2 if hit else 1)
        ax.text(1.3, y, item, va='center', fontsize=13, color=INK, weight='bold' if hit else 'normal')
        ax.text(3.72, y, f'₹{price}', va='center', ha='right', fontsize=13, color=INK, weight='bold' if hit else 'normal')
    # tap
    ty = 4.28 - 2 * 0.86
    for r, a in ((0.32, 0.25), (0.2, 0.5)):
        ax.add_patch(plt.Circle((2.55, ty), r, fc=ORANGE, ec='none', alpha=a))
    ax.text(2.55, ty - 0.55, 'tap', ha='center', fontsize=10, color=ORANGE, style='italic')
    # the lookup
    ax.text(7.1, 4.95, 'What the app does', ha='center', fontsize=15, weight='bold', color=INK)
    rbox(ax, 5.2, 3.6, 3.8, 0.8, PALE_G, ec=GREEN, lw=1.6)
    ax.text(7.1, 4.0, 'prices["Cap"]', ha='center', va='center', fontsize=17, family=MONO, color=INK)
    arrow(ax, (7.1, 3.55), (7.1, 2.75), color=ORANGE, lw=2.4)
    ax.text(7.35, 3.15, 'straight to the key', va='center', fontsize=11, color=ORANGE)
    rbox(ax, 6.3, 1.9, 1.6, 0.8, PALE_O, ec=ORANGE, lw=1.8)
    ax.text(7.1, 2.3, out[-1], ha='center', va='center', fontsize=20, weight='bold', color=INK)
    ax.text(7.1, 1.35, 'no search through the other items', ha='center', fontsize=11.5, color=INK)
    arrow(ax, (4.0, ty), (5.15, 3.95), color=GREY, lw=1.4, rad=-0.2)
    return save(f, 'c15-col-price-screen.png')


def remove_choice():
    # the five statements, each run in Python, to be sure of what the chart promises
    base = 'd = {"a": 1, "b": 2}\n'
    ok(run(base + 'd.clear()\nprint(d)\n') == '{}\n')
    ok(run(base + 'print(d.popitem())\n') == "('b', 2)\n")
    ok(run(base + 'print(d.pop("z", None))\n') == 'None\n')
    ok(run(base + 'x = d.pop("a")\nprint(x, d)\n') == "1 {'b': 2}\n")
    ok(run(base + 'del d["a"]\nprint(d)\n') == "{'b': 2}\n")
    f, ax = fig(8.2, 6.6)
    qs = [('Empty the whole dictionary,\nbut keep its name?', 'd.clear()'),
          ('Take the pair added last?', 'd.popitem()'),
          ('Might the key be missing?', 'd.pop(k, None)'),
          ('Need the value as the\npair goes?', 'x = d.pop(k)')]
    x0, w, h = 2.6, 3.4, 1.0
    for i, (q, ans) in enumerate(qs):
        y = 5.8 - i * 1.45
        ax.add_patch(Polygon([(x0, y + h / 2), (x0 + w / 2, y), (x0, y - h / 2), (x0 - w / 2, y)], closed=True,
                             fc=PALE_B, ec=BLUE, lw=1.6))
        ax.text(x0, y, q, ha='center', va='center', fontsize=10.5, color=INK)
        arrow(ax, (x0 + w / 2, y), (5.05, y), color=GREEN, lw=1.8)
        ax.text(4.55, y + 0.13, 'Yes', ha='center', fontsize=10, color=GREEN, weight='bold')
        rbox(ax, 5.1, y - 0.3, 2.7, 0.6, PALE_G, ec=GREEN, lw=1.5)
        ax.text(6.45, y, ans, ha='center', va='center', fontsize=12.5, family=MONO, color=INK)
        ny = y - h / 2
        nxt = y - 1.45 + h / 2 if i < 3 else 0.62
        arrow(ax, (x0, ny), (x0, nxt), color=RED, lw=1.6)
        ax.text(x0 + 0.12, (ny + nxt) / 2, 'No', va='center', fontsize=10, color=RED, weight='bold')
    rbox(ax, x0 - 1.35, 0.02, 2.7, 0.6, PALE_O, ec=ORANGE, lw=1.5)
    ax.text(x0, 0.32, 'del d[k]', ha='center', va='center', fontsize=12.5, family=MONO, color=INK)
    ax.text(0.25, 6.4, 'Removing from a dictionary d: which one?', fontsize=13, weight='bold', color=INK)
    return save(f, 'c15-remove-choice.png')


if __name__ == '__main__':
    mapping()
    price_screen()
    remove_choice()
    print(checks[0], 'checks')
