"""Chapter 13: the full-colour drawings of the online pages (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O-E
approved; rule 6.37: full colour online). Drawings by program, not AI pictures: they carry exact text.
  c13-col-cart.png     O1 Riya's cart (section 13.1) on a phone: each button labelled with the list operation it
                       carries out, in the order pressed, and the list or value Python gives
  c13-col-memory.png   O6 how a list is kept in memory: two names tied to one list, a copy, each position an arrow to
                       its value (no id numbers)
Every value written in a picture is computed here by running the code in Python (no value typed by hand).
Drawn at twice the size and reduced, for sharp text. Run from the repository root:  python tools/ch13_pictures.py"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_pictures import (BLUE, F, GREEN, GREY, INK, MONO, MONOB, ORANGE, ORANGE_T, R, S, T, UI, UIB,  # noqa: E402
                           arrow)

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch13'


def save(im, name):
    w, h = im.size
    im = im.resize((w // S, h // S), Image.LANCZOS)
    im.save(IMG / name, optimize=True)
    print('drew', name, im.size)


def cart():
    # the operations, in the order the buttons are pressed; each value is what Python gives at that moment
    steps = [('Items in cart', 'len(cart)'), ('Cart total', 'sum(prices)'), ('Add to cart: Belt', 'cart.append("Belt")'),
             ('Add to top: Socks', 'cart.insert(0, "Socks")'), ('Remove: Jeans', 'cart.remove("Jeans")'),
             ('Sort A–Z', 'cart.sort()')]
    g = {'cart': ['T-shirt', 'Jeans', 'Cap'], 'prices': [499, 1299, 299]}
    shown = []
    for _, code in steps:
        r = eval(code, g)
        shown.append(repr(r) if r is not None else 'cart is now ' + repr(g['cart']))
    assert shown[0] == '3' and shown[1] == '2097'
    assert shown[-1] == "cart is now ['Belt', 'Cap', 'Socks', 'T-shirt']"
    W, H = 1360, 800
    im = Image.new('RGB', (W * S, H * S), '#F6F8FB')
    d = ImageDraw.Draw(im)
    T(d, 40, 26, "Riya's cart: every button of the app is a list operation", F(UIB, 26), INK)
    px, py0, pw, ph = 40, 80, 380, 690
    R(d, px, py0, px + pw, py0 + ph, fill='#1B1B1F', radius=44)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + ph - 40, fill='#FFFFFF', radius=18)
    R(d, px + pw / 2 - 50, py0 + 14, px + pw / 2 + 50, py0 + 26, fill='#3A3A40', radius=6)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + 96, fill=ORANGE, radius=18)
    R(d, px + 16, py0 + 70, px + pw - 16, py0 + 96, fill=ORANGE)
    T(d, px + 36, py0 + 56, 'My cart', F(UIB, 22), '#FFFFFF')
    y = py0 + 112
    for item, price in zip(['T-shirt', 'Jeans', 'Cap'], [499, 1299, 299]):
        R(d, px + 36, y, px + pw - 36, y + 50, fill='#F2F4F7', outline='#B9C0CB', radius=8)
        T(d, px + 50, y + 25, item, F(UIB, 19), INK, 'lm')
        T(d, px + pw - 50, y + 25, 'Rs ' + str(price), F(UI, 18), '#555555', 'rm')
        y += 60
    T(d, px + 36, y + 4, 'cart = ' + repr(['T-shirt', 'Jeans', 'Cap']), F(MONO, 14), BLUE)
    T(d, px + 36, y + 24, 'prices = ' + repr([499, 1299, 299]), F(MONO, 14), BLUE)
    y += 60
    ys = []
    for k, (lab, _) in enumerate(steps):
        R(d, px + 36, y, px + pw - 36, y + 44, fill=ORANGE if k >= 2 else '#FFFFFF', outline=ORANGE, radius=10)
        T(d, px + pw / 2, y + 22, f'{k + 1}  {lab}', F(UIB, 18), '#FFFFFF' if k >= 2 else ORANGE, 'mm')
        ys.append(y + 22)
        y += 54
    lx = 520
    for (lab, code), v, yy in zip(steps, shown, ys):
        arrow(d, px + pw - 30, yy, lx - 8, yy, ORANGE, 2)
        R(d, lx, yy - 25, W - 30, yy + 25, fill='#FFFFFF', outline='#D5DBE3', radius=10)
        R(d, lx, yy - 25, lx + 8, yy + 25, fill=ORANGE)
        T(d, lx + 22, yy - 12, code, F(MONOB, 17), BLUE, 'lm')
        T(d, lx + 22, yy + 12, '→ ' + v, F(MONOB, 17), GREEN, 'lm')
    T(d, lx, ys[0] - 62, 'Buttons 1 and 2 only tell (the list is unchanged);', F(UI, 17), '#555555')
    T(d, lx, ys[0] - 42, 'buttons 3 to 6 change the list in place and give back None.', F(UI, 17), '#555555')
    save(im, 'c13-col-cart.png')


def memory():
    g = {}
    exec('cart = ["T-shirt", 499]\nwish = cart\ncopy = cart[:]', g)
    assert g['wish'] is g['cart'] and g['copy'] is not g['cart'] and g['copy'][0] is g['cart'][0]
    W, H = 1240, 600
    im = Image.new('RGB', (W * S, H * S), '#F6F8FB')
    d = ImageDraw.Draw(im)
    T(d, 40, 24, 'cart = ["T-shirt", 499];  wish = cart;  copy = cart[:]', F(MONOB, 22), INK)

    def tag(x, y, text, col):
        w = d.textlength(text, font=F(MONOB, 22)) / S + 40
        d.polygon([(x * S, (y + 22) * S), ((x + 18) * S, y * S), ((x + w) * S, y * S), ((x + w) * S, (y + 44) * S),
                   ((x + 18) * S, (y + 44) * S)], fill=col)
        d.ellipse([(x + 12) * S, (y + 17) * S, (x + 22) * S, (y + 27) * S], fill='#FFFFFF')
        T(d, x + 28, y + 22, text, F(MONOB, 22), '#FFFFFF', 'lm')
        return x + w

    def a_list(x, y, label, below=False):
        T(d, x, y + 108 if below else y - 26, label, F(UIB, 18), INK)
        for k in range(2):
            R(d, x + k * 110, y, x + (k + 1) * 110, y + 70, fill=ORANGE_T, outline=ORANGE, width=2)
            T(d, x + k * 110 + 55, y + 82, f'position {k}', F(UI, 15), '#555555', 'mt')
            d.ellipse([(x + k * 110 + 49) * S, (y + 29) * S, (x + k * 110 + 61) * S, (y + 41) * S], fill=INK)
        return [(x + k * 110 + 55, y + 35) for k in range(2)]

    la = a_list(400, 120, 'the list (one list, two names)')
    lb = a_list(400, 380, 'the copy: a new list', below=True)
    # values
    vx = 880
    R(d, vx, 170, vx + 200, 230, fill='#FFFFFF', outline=BLUE, width=2, radius=8)
    T(d, vx + 100, 200, repr('T-shirt'), F(MONOB, 22), INK, 'mm')
    R(d, vx, 300, vx + 200, 360, fill='#FFFFFF', outline=BLUE, width=2, radius=8)
    T(d, vx + 100, 330, '499', F(MONOB, 22), INK, 'mm')
    T(d, vx + 100, 380, 'the values', F(UIB, 17), BLUE, 'mt')
    for (sx, sy) in (la[0], lb[0]):
        arrow(d, sx, sy, vx - 6, 200, INK, 2)
    for (sx, sy) in (la[1], lb[1]):
        arrow(d, sx, sy, vx - 6, 330, INK, 2)
    # tags
    e1 = tag(60, 110, 'cart', ORANGE)
    arrow(d, e1 + 4, 132, 394, 150, ORANGE, 3)
    e2 = tag(60, 190, 'wish', ORANGE)
    arrow(d, e2 + 4, 212, 394, 170, ORANGE, 3)
    e3 = tag(60, 393, 'copy', GREEN)
    arrow(d, e3 + 4, 415, 394, 415, GREEN, 3)
    T(d, 60, H - 70, 'Each position holds an arrow (a reference) to its value. wish is cart: True.  copy is cart: False.',
      F(UI, 18), INK)
    T(d, 60, H - 44, 'cart[0] = "Cap" would turn the arrow at position 0 of the one list; the copy would still point to '
      "'T-shirt'.", F(UI, 18), INK)
    g2 = {}
    exec('cart = ["T-shirt", 499]\ncopy = cart[:]\ncart[0] = "Cap"', g2)
    assert g2['copy'][0] == 'T-shirt'
    save(im, 'c13-col-memory.png')


if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    cart()
    memory()
