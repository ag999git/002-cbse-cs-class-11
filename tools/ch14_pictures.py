"""Chapter 14: the full-colour drawing of the online index (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O1, O-E
approved; rule 6.37: full colour online). Drawn by program, not by an AI: its labels must be exact.
  c14-col-order.png   Riya's placed order (section 14.1) on the "Order placed" screen of a shopping app: each field
                      joined to its position in the tuple, order[0] to order[4], with the value Python gives; the bill;
                      a greyed-out "Edit order" button, and the error Python gives for order[4] = 399
Every value written in the picture is computed here by running the code in Python (no value typed by hand). The tick is
drawn as lines (the fonts lack the symbol). Drawn at twice the size and reduced, for sharp text.
Run from the repository root:  python tools/ch14_pictures.py"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_pictures import BLUE, F, GREEN, INK, MONO, MONOB, ORANGE, R, S, T, UI, UIB, arrow  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch14'
GREY = '#B8BEC8'


def save(im, name):
    w, h = im.size
    im = im.resize((w // S, h // S), Image.LANCZOS)
    im.save(IMG / name, optimize=True)
    print('drew', name, im.size)


def error_of(src):
    r = subprocess.run([sys.executable, '-I', '-c', src], capture_output=True, text=True)
    return r.stderr.strip().split('\n')[-1]


def order():
    g = {}
    exec('order = ("ORD-1027", "T-shirt", "M", 2, 499)', g)
    o = g['order']
    vals = [repr(eval(f'order[{i}]', g)) for i in range(5)]
    assert vals == ["'ORD-1027'", "'T-shirt'", "'M'", '2', '499']
    bill = eval('order[3] * order[4]', g)
    assert bill == 998 and eval('len(order)', g) == 5
    err = error_of('order = ("ORD-1027", "T-shirt", "M", 2, 499)\norder[4] = 399')
    assert err == "TypeError: 'tuple' object does not support item assignment", err
    W, H = 1360, 820
    im = Image.new('RGB', (W * S, H * S), '#F6F8FB')
    d = ImageDraw.Draw(im)
    T(d, 40, 26, 'Riya\'s placed order: every field of the screen is one item of the tuple order', F(UIB, 26), INK)
    px, py0, pw, ph = 40, 80, 400, 710
    R(d, px, py0, px + pw, py0 + ph, fill='#1B1B1F', radius=44)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + ph - 40, fill='#FFFFFF', radius=18)
    R(d, px + pw / 2 - 50, py0 + 14, px + pw / 2 + 50, py0 + 26, fill='#3A3A40', radius=6)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + 150, fill=GREEN, radius=18)
    R(d, px + 16, py0 + 110, px + pw - 16, py0 + 150, fill=GREEN)
    cx, cy = px + 64, py0 + 95                       # the tick: a white disc with two strokes
    d.ellipse([(cx - 26) * S, (cy - 26) * S, (cx + 26) * S, (cy + 26) * S], fill='#FFFFFF')
    d.line([((cx - 13) * S, cy * S), ((cx - 3) * S, (cy + 11) * S), ((cx + 14) * S, (cy - 11) * S)], fill=GREEN,
           width=6 * S, joint='curve')
    T(d, px + 106, py0 + 80, 'Order placed', F(UIB, 28), '#FFFFFF', 'lm')
    T(d, px + 106, py0 + 112, 'It cannot be changed now', F(UI, 17), '#FFFFFF', 'lm')
    labels = ['Order number', 'Item', 'Size', 'Quantity', 'Price of one']
    shown = [o[0], o[1], o[2], str(o[3]), 'Rs ' + str(o[4])]
    ys = []
    y = py0 + 172
    for lab, v in zip(labels, shown):
        R(d, px + 36, y, px + pw - 36, y + 58, fill='#F2F4F7', outline='#B9C0CB', radius=8)
        T(d, px + 50, y + 29, lab, F(UI, 18), '#555555', 'lm')
        T(d, px + pw - 50, y + 29, v, F(UIB, 20), INK, 'rm')
        ys.append(y + 29)
        y += 68
    R(d, px + 36, y + 4, px + pw - 36, y + 52, fill='#FFFFFF', outline=ORANGE, width=2, radius=8)
    T(d, px + 50, y + 28, 'Bill', F(UIB, 19), ORANGE, 'lm')
    T(d, px + pw - 50, y + 28, 'Rs ' + str(bill), F(UIB, 20), ORANGE, 'rm')
    bill_y = y + 28
    y += 76
    R(d, px + 36, y, px + pw - 36, y + 50, fill='#E9ECF0', outline=GREY, radius=10)
    T(d, px + pw / 2, y + 25, 'Edit order', F(UIB, 20), GREY, 'mm')
    edit_y = y + 25
    lx = 540
    for i, (yy, v) in enumerate(zip(ys, vals)):
        arrow(d, px + pw - 30, yy, lx - 8, yy, ORANGE, 2)
        R(d, lx, yy - 27, W - 30, yy + 27, fill='#FFFFFF', outline='#D5DBE3', radius=10)
        R(d, lx, yy - 27, lx + 8, yy + 27, fill=ORANGE)
        T(d, lx + 24, yy, f'order[{i}]', F(MONOB, 20), BLUE, 'lm')
        T(d, lx + 190, yy, '→ ' + v, F(MONOB, 20), GREEN, 'lm')
        T(d, W - 50, yy, f'position {i}', F(UI, 16), '#777777', 'rm')
    arrow(d, px + pw - 30, bill_y, lx - 8, bill_y, ORANGE, 2)
    R(d, lx, bill_y - 27, W - 30, bill_y + 27, fill='#FFFFFF', outline='#D5DBE3', radius=10)
    T(d, lx + 24, bill_y, 'order[3] * order[4]', F(MONOB, 20), BLUE, 'lm')
    T(d, lx + 300, bill_y, '→ ' + str(bill), F(MONOB, 20), GREEN, 'lm')
    arrow(d, px + pw - 30, edit_y, lx - 8, edit_y, GREY, 2, dash=True)
    R(d, lx, edit_y - 40, W - 30, edit_y + 40, fill='#FFF5F5', outline='#E0A0A0', radius=10)
    T(d, lx + 24, edit_y - 16, 'order[4] = 399', F(MONOB, 20), BLUE, 'lm')
    T(d, lx + 24, edit_y + 16, err, F(MONO, 17), '#B00020', 'lm')
    T(d, lx, ys[0] - 70, 'order = ("ORD-1027", "T-shirt", "M", 2, 499)', F(MONOB, 20), INK)
    T(d, lx, ys[0] - 44, 'A tuple of five fields: read with a position, never changed.', F(UI, 17), '#555555')
    save(im, 'c14-col-order.png')


if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    order()
