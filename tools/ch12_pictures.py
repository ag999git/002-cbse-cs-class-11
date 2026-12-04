"""Chapter 12: the full-colour drawings of the online pages (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O-E
approved; rule 6.37: full colour online, highest quality). Drawings by program, not AI pictures: they carry exact text.
  c12-col-order-form.png   O1 the order form of section 12.9 on a phone: five boxes as typed, each labelled with the
                           methods (or slices) that tidy or check it, and what Python gives
  c12-col-name-moves.png   O5 the name moves, the string stays: `code` moves to the new string, `old` keeps the old one
Every value written in a picture is computed here by running the expression in Python (no value typed by hand).
Drawn at twice the size and reduced, for sharp text. Run from the repository root:  python tools/ch12_pictures.py"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch12'
S = 2
UI = 'C:/Windows/Fonts/calibri.ttf'
UIB = 'C:/Windows/Fonts/calibrib.ttf'
MONO = 'C:/Windows/Fonts/consola.ttf'
MONOB = 'C:/Windows/Fonts/consolab.ttf'
ORANGE, ORANGE_T, BLUE, BLUE_T, GREEN, GREY, INK = '#C55A11', '#FBE5D6', '#1F6FB2', '#DDEBF7', '#2E7D32', '#8A8A8A', '#222222'


def F(path, size):
    return ImageFont.truetype(path, size * S)


def R(d, x1, y1, x2, y2, fill=None, outline=None, width=1, radius=0):
    box = [x1 * S, y1 * S, x2 * S, y2 * S]
    if radius:
        d.rounded_rectangle(box, radius * S, fill=fill, outline=outline, width=width * S)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=width * S)


def T(d, x, y, text, font, fill=INK, anchor='la'):
    d.text((x * S, y * S), text, font=font, fill=fill, anchor=anchor)


def arrow(d, x1, y1, x2, y2, col, width=2, dash=False):
    import math
    if dash:
        n = int(math.hypot(x2 - x1, y2 - y1) // 8)
        for k in range(0, n, 2):
            a, b = k / n, min(1, (k + 1) / n)
            d.line([(x1 + (x2 - x1) * a) * S, (y1 + (y2 - y1) * a) * S, (x1 + (x2 - x1) * b) * S,
                    (y1 + (y2 - y1) * b) * S], fill=col, width=width * S)
    else:
        d.line([x1 * S, y1 * S, x2 * S, y2 * S], fill=col, width=width * S)
    ang = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2), (x2 - 11 * math.cos(ang - 0.4), y2 - 11 * math.sin(ang - 0.4)),
         (x2 - 11 * math.cos(ang + 0.4), y2 - 11 * math.sin(ang + 0.4))]
    d.polygon([(a * S, b * S) for a, b in p], fill=col)


def save(im, name):
    w, h = im.size
    im = im.resize((w // S, h // S), Image.LANCZOS)
    im.save(IMG / name, optimize=True)
    print('drew', name, im.size)


def py(expr):
    """The value as Python shows it (repr), computed now."""
    return repr(eval(expr))


def order_form():
    W, H = 1360, 760
    im = Image.new('RGB', (W * S, H * S), '#F6F8FB')
    d = ImageDraw.Draw(im)
    T(d, 40, 26, 'The order form, as typed, and what the program does with each box', F(UIB, 26), INK)
    # the phone
    px, py0, pw, ph = 40, 80, 380, 650
    R(d, px, py0, px + pw, py0 + ph, fill='#1B1B1F', radius=44)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + ph - 40, fill='#FFFFFF', radius=18)
    R(d, px + pw / 2 - 50, py0 + 14, px + pw / 2 + 50, py0 + 26, fill='#3A3A40', radius=6)
    R(d, px + 16, py0 + 40, px + pw - 16, py0 + 96, fill=ORANGE, radius=18)
    R(d, px + 16, py0 + 70, px + pw - 16, py0 + 96, fill=ORANGE)
    T(d, px + 36, py0 + 56, 'Your order', F(UIB, 22), '#FFFFFF')
    boxes = [('Name', '  riya sharma '), ('Phone', '98765 43210'), ('Coupon', ' save10'),
             ('Product code', 'TSH-BLU-M-0499'), ('Email', 'riya@example.com')]
    ys = []
    y = py0 + 116
    for lab, typed in boxes:
        T(d, px + 36, y, lab, F(UIB, 17), '#555555')
        R(d, px + 36, y + 24, px + pw - 36, y + 64, fill='#F2F4F7', outline='#B9C0CB', radius=8)
        # the typed text, spaces shown as small dots so they can be seen
        x = px + 48
        for ch in typed:
            if ch == ' ':
                d.ellipse([(x + 4) * S, (y + 42) * S, (x + 8) * S, (y + 46) * S], fill=ORANGE)
                x += 11
            else:
                T(d, x, y + 33, ch, F(MONO, 19), INK)
                x += d.textlength(ch, font=F(MONO, 19)) / S
        ys.append(y + 44)
        y += 92
    R(d, px + 36, y - 6, px + pw - 36, y + 38, fill=ORANGE, radius=10)
    T(d, px + pw / 2, y + 16, 'Place order', F(UIB, 19), '#FFFFFF', 'mm')
    T(d, px + 36, py0 + ph - 32, 'orange dots: spaces the customer typed', F(UI, 15), '#BBBBBB')
    # the labels: method chain and the value Python gives
    rows = [
        ('"  riya sharma ".strip().title()', 'tidy: strip() removes the outer spaces, title() adds capitals'),
        ('"98765 43210".replace(" ", "")', 'tidy: then isdigit() and len() == 10 check it'),
        ('" save10".strip().upper()', 'tidy, then check: startswith("SAVE")'),
        ('"TSH-BLU-M-0499"[:3], [4:7], [8], [-4:]', 'read: slices take out item, colour, size, price'),
        ('"riya@example.com".find("@")', 'check: the position of the @'),
    ]
    vals = [py('"  riya sharma ".strip().title()'),
            py('"98765 43210".replace(" ", "")') + '   ' + py('"9876543210".isdigit()') + ', ' + py('len("9876543210")'),
            py('" save10".strip().upper()') + '   ' + py('"SAVE10".startswith("SAVE")'),
            ', '.join(py(f'"TSH-BLU-M-0499"{s}') for s in ('[:3]', '[4:7]', '[8]', '[-4:]')),
            py('"riya@example.com".find("@")')]
    assert vals[0] == "'Riya Sharma'" and vals[2].startswith("'SAVE10'   True") and vals[4] == '4'
    assert vals[3] == "'TSH', 'BLU', 'M', '0499'" and vals[1] == "'9876543210'   True, 10"
    lx = 520
    for (expr, note), v, yy in zip(rows, vals, ys):
        arrow(d, px + pw - 30, yy, lx - 8, yy, ORANGE, 2)
        R(d, lx, yy - 38, W - 30, yy + 38, fill='#FFFFFF', outline='#D5DBE3', radius=10)
        R(d, lx, yy - 38, lx + 8, yy + 38, fill=ORANGE)
        T(d, lx + 22, yy - 30, expr, F(MONOB, 17), BLUE)
        T(d, lx + 22, yy - 6, '→ ' + v, F(MONOB, 17), GREEN)
        T(d, lx + 22, yy + 16, note, F(UI, 16), '#555555')
    save(im, 'c12-col-order-form.png')


def name_moves():
    old_s = 'TSH-BLU-M-0499'
    new_s = 'P' + old_s[1:]
    assert new_s == 'PSH-BLU-M-0499'
    W, H = 1240, 470
    im = Image.new('RGB', (W * S, H * S), '#F6F8FB')
    d = ImageDraw.Draw(im)
    T(d, 40, 24, 'code = "P" + code[1:]   makes a new string; the name moves, the old string is unchanged', F(UIB, 22), INK)

    def string_row(x, y, s, fill, line):
        cw = 36
        for k, ch in enumerate(s):
            R(d, x + k * cw, y, x + (k + 1) * cw, y + 50, fill=fill, outline=line, width=2)
            T(d, x + k * cw + cw / 2, y + 25, ch, F(MONOB, 22), INK, 'mm')
        return x + len(s) * cw

    def tag(x, y, text, col):
        w = d.textlength(text, font=F(MONOB, 22)) / S + 40
        d.polygon([(x * S, (y + 22) * S), ((x + 18) * S, y * S), ((x + w) * S, y * S), ((x + w) * S, (y + 44) * S),
                   ((x + 18) * S, (y + 44) * S)], fill=col)
        d.ellipse([(x + 12) * S, (y + 17) * S, (x + 22) * S, (y + 27) * S], fill='#FFFFFF')
        T(d, x + 28, y + 22, text, F(MONOB, 22), '#FFFFFF', 'lm')
        return x + w

    xs, y1, y2 = 400, 120, 320
    e1 = string_row(xs, y1, old_s, '#EDEDED', GREY)
    e2 = string_row(xs, y2, new_s, ORANGE_T, ORANGE)
    T(d, e1 + 16, y1 + 25, 'the old string: still all there', F(UI, 18), '#555555', 'lm')
    T(d, e2 + 16, y2 + 25, 'the new string', F(UIB, 18), ORANGE, 'lm')
    R(d, xs, y2, xs + 36, y2 + 50, outline=ORANGE, width=4)
    T(d, xs + 18, y2 + 70, 'new', F(UI, 15), ORANGE, 'mm')
    # tags
    tx = 60
    end_old = tag(tx, y1 + 3, 'old', BLUE)
    arrow(d, end_old + 4, y1 + 25, xs - 6, y1 + 25, BLUE, 3)
    end_code = tag(tx, y2 + 3, 'code', ORANGE)
    arrow(d, end_code + 4, y2 + 25, xs - 6, y2 + 25, ORANGE, 3)
    # where code was tied before: a dashed grey arrow up to the old string, crossed out
    arrow(d, end_code - 30, y2 + 1, xs - 30, y1 + 52, GREY, 2, dash=True)
    mx, my = (end_code - 30 + xs - 30) / 2, (y2 + 1 + y1 + 52) / 2
    d.line([(mx - 12) * S, (my - 12) * S, (mx + 12) * S, (my + 12) * S], fill='#C62828', width=4 * S)
    d.line([(mx - 12) * S, (my + 12) * S, (mx + 12) * S, (my - 12) * S], fill='#C62828', width=4 * S)
    T(d, mx + 22, my, 'code was tied here before line 3', F(UI, 17), '#555555', 'lm')
    T(d, 60, H - 40, 'print(old) shows ' + repr(old_s) + ';  print(code) shows ' + repr(new_s), F(MONO, 18), INK)
    save(im, 'c12-col-name-moves.png')


if __name__ == '__main__':
    order_form()
    name_moves()
