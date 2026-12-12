"""Drawings for the Chapter 3 online pages (10 Dec 2026), into book/assets/images/ch03/:
  c03-sent-01.png ... c03-sent-20.png   the twenty sentence circuits of 3.8 (from their expressions, boolean_lib)
  c03-nand-not.png ... c03-nor-and.png  NOT, AND and OR from NAND gates only and from NOR gates only (3.3)
  c03-half-adder.png                    S = A ⊕ B and C = A·B (3.8, beyond the syllabus)
  c03-cmos-nand.png                     a NAND gate made of four transistors (3.3)
and copies of the printed chapter's pictures that moved online in v12 (Venn diagrams, bubble pushing, four inputs,
the case-study circuits, the De Morgan Venn steps).
Run from the repository (schemdraw is installed for Python 3.10):  py -3.10 tools/ch03_pictures.py"""
import shutil
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.logic as logic  # noqa: E402
from schemdraw.parsing import logicparse  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO.parent.parent / '50-tools'))
sys.path.insert(0, str(REPO / 'tools'))
import boolean_lib as bl  # noqa: E402
from ch03_data import SENT20, NAND_BUILDS, NOR_BUILDS  # noqa: E402

OUT = REPO / 'book' / 'assets' / 'images' / 'ch03'
BOOK = REPO.parent.parent / '01-all-chapters-of-cbse-11' / 'ch03-boolean-logic' / 'images'

# the printed chapter's pictures that moved online (v12), copied as they are
for name in ['c03-fig-venn.png', 'c03-fig-bubble.png', 'c03-gates-4in.png', 'c03-case-lift-v12.png',
             'c03-case-phone-v12.png', 'c03-ec-pump-v12.png', 'c03-fig-xor3.png'] + \
        [f'c03-venn-dm-row{k}-v11-1.png' for k in range(1, 6)]:
    shutil.copyfile(BOOK / name, OUT / name)
    print('copied', name)

schemdraw.config(fontsize=14, lw=1.6)

# the twenty sentence circuits
for k, (_, letters, out, _, ex) in enumerate(SENT20, 1):
    e = bl.parse(ex)
    assert bl.names(e) == set(letters), (k, ex)
    bl.draw(e, OUT / f'c03-sent-{k:02d}.png', out_label=out, reveal=True)
print('drew 20 sentence circuits')

# NAND only, NOR only
for kind, builds in (('nand', NAND_BUILDS), ('nor', NOR_BUILDS)):
    for gate, ex, words, _ in builds:
        target = {'NOT': "A'", 'AND': 'A·B', 'OR': 'A + B'}[gate]
        assert bl.equal(bl.parse(ex), bl.parse(target)), (kind, gate)
        d = logicparse(words, outlabel=f'= {target}', gateH=1.6, gateW=2.2)
        d.save(str(OUT / f'c03-{kind}-{gate.lower()}.png'), dpi=300)
        plt.close('all')
print('drew 6 NAND-only and NOR-only builds')

# the half adder: one XOR and one AND, both fed by A and B
with schemdraw.Drawing(show=False) as d:
    d.config(fontsize=14, lw=1.6)
    x = logic.Xor().at((4, 2)).anchor('in1').right()
    d += x
    a = logic.And().at((4, -1)).anchor('in1').right()
    d += a
    d += elm.Line().at(x.out).right(1).label('S = A ⊕ B  (sum)', loc='right')
    d += elm.Line().at(a.out).right(1).label('C = A·B  (carry)', loc='right')
    # input A: to in1 of both gates; input B: to in2 of both
    d += elm.Dot(open=True).at((0, 2)).label('A', loc='left')
    d += elm.Line().at((0, 2)).to(x.in1)
    d += elm.Dot().at((1.2, 2))
    d += elm.Line().at((1.2, 2)).to((1.2, a.in1[1]))
    d += elm.Line().at((1.2, a.in1[1])).to(a.in1)
    d += elm.Dot(open=True).at((0, x.in2[1] - 1.6)).label('B', loc='left')
    d += elm.Line().at((0, x.in2[1] - 1.6)).to((2.2, x.in2[1] - 1.6))
    d += elm.Dot().at((2.2, x.in2[1] - 1.6))
    d += elm.Line().at((2.2, x.in2[1] - 1.6)).to((2.2, x.in2[1]))
    d += elm.Line().at((2.2, x.in2[1])).to(x.in2)
    d += elm.Line().at((2.2, x.in2[1] - 1.6)).to((2.2, a.in2[1]))
    d += elm.Line().at((2.2, a.in2[1])).to(a.in2)
    d.save(str(OUT / 'c03-half-adder.png'), dpi=300)
plt.close('all')
print('drew the half adder')

# a NAND gate of four transistors: two in parallel at the top (to the supply), two in series at the bottom (to 0 V).
# Drawn by hand with matplotlib (schemdraw's transistor symbols did not place reliably): each transistor is a channel
# (the thick bar) and a gate (the thin bar beside it); a small circle on the gate marks the kind that conducts when
# its input is 0.
fig, ax = plt.subplots(figsize=(7.2, 6.4))
ax.set_xlim(-1.2, 10.4); ax.set_ylim(-0.9, 10.2); ax.axis('off'); ax.set_aspect('equal')
LW = 2.2


def line(x0, y0, x1, y1, lw=LW):
    ax.plot([x0, x1], [y0, y1], color='black', lw=lw, solid_capstyle='round')


def dot(x, y):
    ax.add_patch(plt.Circle((x, y), 0.12, color='black'))


def fet(x, ytop, ybot, label, p_type, side):
    """channel at x from ytop-0.4 to ybot+0.4, wires to ytop and ybot; gate on the left (side=-1) or right (+1)"""
    line(x, ytop, x, ytop - 0.45); line(x, ybot, x, ybot + 0.45)
    # the channel bar, a little to the gate side, joined to the wires
    cx = x + 0.45 * side
    line(x, ytop - 0.45, cx, ytop - 0.45); line(x, ybot + 0.45, cx, ybot + 0.45)
    line(cx, ytop - 0.3, cx, ybot + 0.3, lw=4)
    gx = cx + 0.3 * side
    line(gx, ytop - 0.45, gx, ybot + 0.45)
    my = (ytop + ybot) / 2
    end = gx + 1.3 * side
    if p_type:
        ax.add_patch(plt.Circle((gx + 0.22 * side, my), 0.2, fill=False, lw=LW))
        line(gx + 0.42 * side, my, end, my)
    else:
        line(gx, my, end, my)
    ax.text(end + 0.25 * side, my, label, ha='right' if side < 0 else 'left', va='center', fontsize=17)


# the supply rail and the two P transistors in parallel
line(1.5, 9.4, 6.5, 9.4); line(4, 9.4, 4, 9.9)
ax.text(4, 10.05, 'Supply = 1', ha='center', va='bottom', fontsize=14)
fet(1.5, 9.4, 7.0, 'A', True, -1)
fet(6.5, 9.4, 7.0, 'B', True, 1)
line(1.5, 7.0, 6.5, 7.0); dot(4, 7.0); dot(6.5, 7.0)
line(6.5, 7.0, 8.6, 7.0)
ax.text(8.7, 7.0, "Y = (A·B)'", ha='left', va='center', fontsize=17)
# the two N transistors in series down to 0 V
fet(4, 7.0, 4.4, 'A', False, -1)
fet(4, 4.4, 1.8, 'B', False, -1)
line(4, 1.8, 4, 1.3)
for k, w in enumerate((1.0, 0.65, 0.3)):
    line(4 - w / 2, 1.3 - 0.22 * k, 4 + w / 2, 1.3 - 0.22 * k)
ax.text(4, 0.45, '0 V = 0', ha='center', va='top', fontsize=14)
# notes
ax.text(7.4, 10.3, 'Top pair: each\nconducts when\nits input is 0', fontsize=11, ha='left', va='center',
        color='#C55A11')
ax.text(5.0, 3.0, 'Bottom pair: each\nconducts when\nits input is 1', fontsize=11, ha='left', va='center',
        color='#C55A11')
fig.savefig(str(OUT / 'c03-cmos-nand.png'), dpi=220, bbox_inches='tight', facecolor='white')
plt.close('all')
print('drew the four-transistor NAND')
