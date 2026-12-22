"""Chapter 20 full-colour pictures for the website (8 Dec 2026; online plan ch20-online-plan-v3-1.md, O-D approved).
  c20-col-harm.png        Figure 20.1 (why e-waste must not go in the dustbin) in colour: the book's own drawing code
                          (chapter tools/figures_v2.py, harm), run with a colour palette; Soil, Water, Air each its colour
  c20-col-rs.png          Figure 20.2 (the four Rs as questions) in colour, the same way (rs)
  c20-col-divide.png      the digital divide figure of v1 (chapter tools/figures_v1.py, divide), already in colour
  c20-col-posture.png     the AI posture picture with its callouts (approved sample), full colour; from book v5 (22 Dec,
                          plan ch20-online-plan-v5-1.md O-B) with NCERT's measurements as labels, as the printed Figure 20.3
  c20-col-mem-v3/v4/v5/v6 the memory pictures in full colour (V6 made by chapter tools/memory_v6_colour_v3_1.py)
  c20-app-1 ... -8.png    eight screens of the store's app for "Is this app easy for everyone?", drawn here by program
No company or brand names; every word on a picture is drawn by program.
Run from the repository root:  python tools/ch20_pictures.py"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch20_common import CH, IMG, ok  # noqa: E402

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

CIMG = CH / 'images'


# ------------------------------------------------------------------ the book's figures, run with a colour palette
def book_figure(script, func, out, palette, disc_colours=None):
    src = (CH / 'tools' / script).read_text(encoding='utf-8')
    src = src[:src.rindex('\n\n\n') + 1]          # everything but the calls at the end
    ns = {'__file__': str(CH / 'tools' / script), '__name__': 'figure'}
    exec(compile(src, script, 'exec'), ns)
    ns.update(palette)
    ns['IMG'] = IMG
    old_disc = ns['disc']

    def disc(ax, x, y, n, r=0.11, color=None):
        c = (disc_colours or {}).get(str(n), ns['OR'])
        old_disc(ax, x, y, n, r=r, color=c)

    def save(fig, name):
        fig.savefig(IMG / out, dpi=300, facecolor='white')
        ns['plt'].close(fig)
        print('drew', out)
    ns['disc'] = disc
    ns['save'] = save
    ns[func]()
    ok((IMG / out).exists())


COLOURS = {'OR': '#1565C0', 'OR3': '#E3F2FD', 'RED': '#C62828', 'RD3': '#FFEBEE', 'LG': '#FFF8E1'}
book_figure('figures_v2.py', 'harm', 'c20-col-harm.png', COLOURS,
            {'S': '#795548', 'W': '#0277BD', 'A': '#607D8B'})
book_figure('figures_v2.py', 'rs', 'c20-col-rs.png', {**COLOURS, 'OR': '#2E7D32', 'OR3': '#E8F5E9'},
            {'1': '#1565C0', '2': '#2E7D32', '3': '#EF6C00', '4': '#6A1B9A'})
for src, dst in [('c20-divide-v1.png', 'c20-col-divide.png'), ('c20-posture-colour-v4-2.png', 'c20-col-posture.png'),
                 ('c20-mem-v3-colour-v1-2.png', 'c20-col-mem-v3.png'), ('c20-mem-v4-colour-v1-2.png', 'c20-col-mem-v4.png'),
                 ('c20-mem-v5-colour-v1-2.png', 'c20-col-mem-v5.png'), ('c20-mem-v6-colour-v3-1.png', 'c20-col-mem-v6.png')]:
    ok((CIMG / src).exists(), f'missing {src}')
    shutil.copyfile(CIMG / src, IMG / dst)
    print('copied', dst)

# ------------------------------------------------------------------ eight app screens
S = 2                      # drawn at twice the size, for sharp text
W, Hh = 300 * S, 540 * S
INK, MUTED, BRAND, LIGHT = (33, 33, 33), (110, 110, 110), (0, 105, 92), (236, 246, 245)


def f(pt, bold=False):
    return ImageFont.truetype('segoeuib.ttf' if bold else 'segoeui.ttf', pt * S)


def phone(title):
    img = Image.new('RGB', (W + 40 * S, Hh + 60 * S), 'white')
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([4 * S, 4 * S, W + 36 * S, Hh + 56 * S], radius=34 * S, fill=(40, 40, 40))
    d.rounded_rectangle([20 * S, 30 * S, W + 20 * S, Hh + 30 * S], radius=8 * S, fill='white')
    d.rectangle([20 * S, 30 * S, W + 20 * S, 80 * S], fill=BRAND)
    d.text((36 * S, 55 * S), title, font=f(15, True), fill='white', anchor='lm')
    return img, d, 20 * S, 90 * S        # the image, its drawer, the screen's left and first free y


def shirt(d, x, y, s=1.0, col=(144, 202, 249)):
    k = s * S
    pts = [(x + 20 * k, y), (x + 40 * k, y + 8 * k), (x + 60 * k, y), (x + 80 * k, y + 14 * k), (x + 70 * k, y + 30 * k),
           (x + 62 * k, y + 26 * k), (x + 62 * k, y + 80 * k), (x + 18 * k, y + 80 * k), (x + 18 * k, y + 26 * k),
           (x + 10 * k, y + 30 * k), (x, y + 14 * k)]
    d.polygon(pts, fill=col, outline=INK)


def product(d, L, y):
    d.rounded_rectangle([L + 16 * S, y, L + W - 16 * S, y + 110 * S], radius=8 * S, fill=LIGHT)
    shirt(d, L + 28 * S, y + 15 * S)
    d.text((L + 130 * S, y + 30 * S), 'Linen shirt', font=f(14, True), fill=INK, anchor='lm')
    d.text((L + 130 * S, y + 58 * S), '₹1,299', font=f(14), fill=INK, anchor='lm')
    return y + 125 * S


def save(img, n):
    img.save(IMG / f'c20-app-{n}.png')
    print('drew', f'c20-app-{n}.png')


# 1 payment with picture buttons (no text behind them)
img, d, L, y = phone('Checkout')
y = product(d, L, y)
d.text((L + 20 * S, y + 10 * S), 'Total to pay: ₹1,299', font=f(14, True), fill=INK)
for cx, col, kind in [(L + 90 * S, (46, 125, 50), 'tick'), (L + 210 * S, (198, 40, 40), 'cross')]:
    d.ellipse([cx - 38 * S, y + 90 * S, cx + 38 * S, y + 166 * S], fill=col)
    if kind == 'tick':
        d.line([(cx - 18 * S, y + 128 * S), (cx - 4 * S, y + 144 * S), (cx + 20 * S, y + 112 * S)], fill='white', width=8 * S)
    else:
        d.line([(cx - 16 * S, y + 112 * S), (cx + 16 * S, y + 144 * S)], fill='white', width=8 * S)
        d.line([(cx - 16 * S, y + 144 * S), (cx + 16 * S, y + 112 * S)], fill='white', width=8 * S)
save(img, 1)

# 2 sizes in stock shown by colour alone
img, d, L, y = phone('Choose a size')
y = product(d, L, y)
d.text((L + 20 * S, y + 6 * S), 'Tap a size:', font=f(14), fill=INK)
for i, (sz, col) in enumerate([('S', (46, 160, 67)), ('M', (220, 50, 47)), ('L', (46, 160, 67)), ('XL', (220, 50, 47))]):
    yy = y + 46 * S + i * 56 * S
    d.rounded_rectangle([L + 20 * S, yy, L + W - 20 * S, yy + 44 * S], radius=8 * S, outline=(200, 200, 200), width=2 * S)
    d.text((L + 40 * S, yy + 22 * S), sz, font=f(15, True), fill=INK, anchor='lm')
    d.ellipse([L + W - 60 * S, yy + 12 * S, L + W - 40 * S, yy + 32 * S], fill=col)
save(img, 2)

# 3 a video with speech and no captions
img, d, L, y = phone('How to choose your size')
d.rectangle([L, y, L + W, y + 200 * S], fill=(30, 30, 30))
d.ellipse([L + 110 * S, y + 40 * S, L + 190 * S, y + 120 * S], fill=(255, 204, 128))
d.rectangle([L + 95 * S, y + 120 * S, L + 205 * S, y + 200 * S], fill=(0, 150, 136))
d.arc([L + 132 * S, y + 85 * S, L + 168 * S, y + 108 * S], 20, 160, fill=INK, width=3 * S)
for r in (18, 30, 42):
    d.arc([L + 200 * S - r * S, y + 60 * S - r * S, L + 200 * S + r * S, y + 60 * S + r * S], -40, 40, fill='white', width=3 * S)
d.rectangle([L, y + 200 * S, L + W, y + 230 * S], fill=(60, 60, 60))
d.polygon([(L + 14 * S, y + 206 * S), (L + 14 * S, y + 224 * S), (L + 30 * S, y + 215 * S)], fill='white')
d.rectangle([L + 44 * S, y + 213 * S, L + 200 * S, y + 217 * S], fill=(200, 200, 200))
d.text((L + 20 * S, y + 250 * S), 'Our stylist explains, in the video,', font=f(13), fill=INK)
d.text((L + 20 * S, y + 274 * S), 'how to measure your chest and', font=f(13), fill=INK)
d.text((L + 20 * S, y + 298 * S), 'which size to order.', font=f(13), fill=INK)
save(img, 3)

# 4 tiny size buttons packed close together
img, d, L, y = phone('Choose a size')
y = product(d, L, y)
d.text((L + 20 * S, y + 6 * S), 'Size:', font=f(14), fill=INK)
for i, sz in enumerate(['S', 'M', 'L', 'XL', 'XXL']):
    x = L + 70 * S + i * 27 * S
    d.rectangle([x, y + 10 * S, x + 25 * S, y + 28 * S], outline=MUTED, width=1 * S)
    d.text((x + 12 * S, y + 19 * S), sz, font=f(8), fill=INK, anchor='mm')
d.rounded_rectangle([L + 20 * S, y + 300 * S, L + W - 20 * S, y + 348 * S], radius=8 * S, fill=BRAND)
d.text((L + W // 2, y + 324 * S), 'Add to bag', font=f(15, True), fill='white', anchor='mm')
save(img, 4)

# 5 payment done right: words on the buttons, large targets
img, d, L, y = phone('Checkout')
y = product(d, L, y)
d.text((L + 20 * S, y + 10 * S), 'Total to pay: ₹1,299', font=f(14, True), fill=INK)
d.rounded_rectangle([L + 20 * S, y + 70 * S, L + W - 20 * S, y + 122 * S], radius=8 * S, fill=(46, 125, 50))
d.text((L + W // 2, y + 96 * S), 'Pay ₹1,299', font=f(16, True), fill='white', anchor='mm')
d.rounded_rectangle([L + 20 * S, y + 140 * S, L + W - 20 * S, y + 192 * S], radius=8 * S, outline=(198, 40, 40), width=3 * S)
d.text((L + W // 2, y + 166 * S), 'Cancel', font=f(16, True), fill=(198, 40, 40), anchor='mm')
save(img, 5)

# 6 the offer is a picture of words, with no description behind it
img, d, L, y = phone('Offers')
d.rectangle([L + 16 * S, y, L + W - 16 * S, y + 180 * S], fill=(255, 193, 7))
d.text((L + W // 2, y + 60 * S), 'SALE', font=f(40, True), fill=(183, 28, 28), anchor='mm')
d.text((L + W // 2, y + 120 * S), 'Buy 2, get 1 free', font=f(18, True), fill=INK, anchor='mm')
d.text((L + W // 2, y + 152 * S), 'until Sunday', font=f(13), fill=INK, anchor='mm')
y = product(d, L, y + 196 * S)
save(img, 6)

# 7 a form whose mistakes are shown only by a red border
img, d, L, y = phone('Delivery address')
for i, (lab, red) in enumerate([('Name', False), ('Phone number', True), ('PIN code', True), ('City', False)]):
    yy = y + 10 * S + i * 74 * S
    d.text((L + 20 * S, yy), lab, font=f(12), fill=MUTED)
    d.rounded_rectangle([L + 20 * S, yy + 22 * S, L + W - 20 * S, yy + 60 * S], radius=6 * S,
                        outline=(220, 50, 47) if red else (190, 190, 190), width=(3 if red else 2) * S)
d.text((L + 20 * S, y + 320 * S), 'Please correct the fields in red.', font=f(13), fill=(220, 50, 47))
d.rounded_rectangle([L + 20 * S, y + 360 * S, L + W - 20 * S, y + 408 * S], radius=8 * S, fill=BRAND)
d.text((L + W // 2, y + 384 * S), 'Continue', font=f(15, True), fill='white', anchor='mm')
save(img, 7)

# 8 a trial-room queue that calls you only by a sound
img, d, L, y = phone('Trial room queue')
d.text((L + W // 2, y + 50 * S), 'You are number 7', font=f(20, True), fill=INK, anchor='mm')
for r in (40, 60, 80):
    d.arc([L + W // 2 - r * S, y + 170 * S - r * S, L + W // 2 + r * S, y + 170 * S + r * S], -50, 50, fill=BRAND, width=4 * S)
    d.arc([L + W // 2 - r * S, y + 170 * S - r * S, L + W // 2 + r * S, y + 170 * S + r * S], 130, 230, fill=BRAND, width=4 * S)
d.ellipse([L + W // 2 - 22 * S, y + 148 * S, L + W // 2 + 22 * S, y + 192 * S], fill=BRAND)
d.text((L + W // 2, y + 290 * S), 'Wait nearby. When it is your turn,', font=f(13), fill=INK, anchor='mm')
d.text((L + W // 2, y + 314 * S), 'the phone will beep.', font=f(13), fill=INK, anchor='mm')
save(img, 8)
print('pictures done')
