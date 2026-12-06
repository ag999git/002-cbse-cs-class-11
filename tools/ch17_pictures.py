"""Chapter 17 full-colour pictures for the website, drawn by program (6 Dec 2026; online plan ch17-online-plan-v4-1.md,
O-E approved: all drawn by program, because their labels must be exact; no AI picture, the chapter has no analogy):
  c17-col-two-lanes.png        O1  the evening on the store's app in two lanes (Figure 17.2 of the book, in colour)
  c17-col-step-1.png … -6.png  O3  Figure 17.1 six times, each step lit and the rest faded
  c17-col-request.png          O3  Figure 17.1 whole, in colour
  c17-col-third-party.png      O8  a third-party cookie: one advertiser on three sites, one cookie, one advertisement
Example addresses only (198.51.100.x, 203.0.113.x, names ending .example), as in the book.
Run from the repository root:  python tools/ch17_pictures.py"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch17_common import IMG, checks, ok  # noqa: E402

FONT, MONO = 'Segoe UI', 'Consolas'
INK, ORANGE, BLUE, GREEN, GREY = '#222222', '#E8730C', '#2F6DB5', '#2E8B57', '#8A9096'
PALE_O, PALE_B, PALE_G, PALE_GREY, PURPLE, PALE_P = '#FDE6CF', '#DCE8F7', '#DDF0E4', '#EEEEEE', '#7B4FA0', '#EDE3F5'
plt.rcParams['font.family'] = FONT
YOU, SRV, NAME = '198.51.100.23', '203.0.113.25', 'www.weather.example'


def fig(w, h):
    f = plt.figure(figsize=(w, h))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return f, ax


def rbox(ax, x, y, w, h, fc, ec=INK, lw=1.2, r=0.06, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z))


def arrow(ax, a, b, color=INK, lw=1.4, rad=0.0, z=2):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=color, lw=lw,
                                 connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0, zorder=z))


def t(ax, x, y, s, size=9, **kw):
    kw.setdefault('va', 'center')
    kw.setdefault('color', INK)
    ax.text(x, y, s, fontsize=size, **kw)


def disc(ax, x, y, n, color=ORANGE):
    ax.add_patch(Circle((x, y), 0.1, facecolor=color, edgecolor='white', lw=1.2, zorder=8))
    t(ax, x, y - 0.005, str(n), 9, ha='center', color='white', fontweight='bold', zorder=9)


def save(f, name):
    p = IMG / name
    f.savefig(p, dpi=200, facecolor='white')
    plt.close(f)
    ok(p.stat().st_size > 10000, name)
    print('drew', name)


# ---------------------------------------------------------------- the evening in two lanes (O1)
def two_lanes():
    W, H = 9.6, 3.6
    f, ax = fig(W, H)
    y0 = 1.85
    t(ax, W / 2, H - 0.2, "One evening on the store's app: two lanes of one footprint", 13, ha='center',
      fontweight='bold')
    ax.plot([1.3, 8.1], [y0, y0], color=INK, lw=2)
    rbox(ax, 0.1, y0 + 0.2, 1.1, 0.9, PALE_B, BLUE)
    t(ax, 0.65, y0 + 0.8, 'Active', 11, ha='center', color=BLUE, fontweight='bold')
    t(ax, 0.65, y0 + 0.5, 'you gave it\non purpose', 9, ha='center', color=BLUE, linespacing=1.1)
    rbox(ax, 0.1, y0 - 1.1, 1.1, 0.9, PALE_O, ORANGE)
    t(ax, 0.65, y0 - 0.4, 'Passive', 11, ha='center', color=ORANGE, fontweight='bold')
    t(ax, 0.65, y0 - 0.72, 'recorded as\nyou went', 9, ha='center', color=ORANGE, linespacing=1.1)
    times = ['8:00 pm', '8:05 pm', '8:15 pm', '8:20 pm', '8:30 pm']
    active = ['search\n"black jeans"', 'add a pair\nto the wishlist', 'order: address\nand OTP', 'a review\nwith a photo',
              'share the offer\nin the class group']
    passive = ['IP address,\nphone model, time', 'pairs viewed,\ntime on each', 'location\nfor delivery',
               "the photo's\nhidden place", 'a cookie, to\nknow you again']
    for k in range(5):
        x = 1.95 + k * 1.32
        ax.plot([x], [y0], marker='o', ms=8, color=INK, zorder=3)
        t(ax, x + 0.07, y0 + 0.13, times[k], 8.5, color=GREY)
        rbox(ax, x - 0.6, y0 + 0.35, 1.2, 0.75, PALE_B, BLUE, z=2)
        t(ax, x, y0 + 0.72, active[k], 9.5, ha='center', linespacing=1.1, zorder=3)
        arrow(ax, (x, y0 + 0.35), (x, y0 + 0.05), color=BLUE)
        rbox(ax, x - 0.6, y0 - 1.1, 1.2, 0.75, PALE_O, ORANGE, z=2)
        t(ax, x, y0 - 0.72, passive[k], 9.5, ha='center', linespacing=1.1, zorder=3)
        arrow(ax, (x, y0 - 0.05), (x, y0 - 0.35), color=ORANGE)
    arrow(ax, (8.1, y0), (8.45, y0), lw=2)
    rbox(ax, 8.45, y0 - 0.6, 1.05, 1.2, 'white', INK, lw=1.6)
    t(ax, 8.975, y0 + 0.3, 'next morning,\nanother site:', 9, ha='center', fontweight='bold', linespacing=1.1)
    rbox(ax, 8.6, y0 - 0.5, 0.75, 0.42, PALE_G, GREEN, z=2)
    t(ax, 8.975, y0 - 0.29, 'advert:\nblack jeans', 8.5, ha='center', linespacing=1.0, zorder=3)
    t(ax, W / 2, 0.25, "Both lanes are kept on your phone and on the servers of the sites you used: together they are "
      'your digital footprint.', 10, ha='center', style='italic')
    save(f, 'c17-col-two-lanes.png')


# ---------------------------------------------------------------- Figure 17.1 in colour; the six steps (O3)
REGIONS = {  # (x0, y0, x1, y1) of each step, in inches of the 9.6 x 4.6 picture
    1: (1.25, 3.85, 6.35, 4.55), 2: (1.25, 2.85, 6.35, 3.8), 3: (1.3, 1.75, 5.8, 2.62), 4: (5.75, 0.25, 6.65, 2.7),
    5: (6.85, 0.22, 9.57, 4.57), 6: (1.35, 0.25, 6.95, 1.2)}


def strip(ax, x, yc, cw, src, dst, data, src_col, dst_col):
    h = 0.5
    for k, (a, b, col, fam) in enumerate([('Source IP', src, src_col, MONO), ('Destination IP', dst, dst_col, MONO),
                                          ('Data', data, INK, FONT)]):
        cx = x + k * cw
        ax.add_patch(Rectangle((cx, yc - h / 2), cw, h, facecolor='white', edgecolor=INK, lw=1.0, zorder=4))
        t(ax, cx + cw / 2, yc + 0.11, a, 8.5, ha='center', color=GREY, zorder=5)
        t(ax, cx + cw / 2, yc - 0.1, b, 9.5, ha='center', color=col, family=fam,
          fontweight='bold' if k < 2 else 'normal', zorder=5)


def request(step=None):
    W, H = 9.6, 4.6
    f, ax = fig(W, H)
    # the phone
    rbox(ax, 0.1, 0.25, 1.1, 4.3, PALE_B, BLUE, lw=1.6)
    t(ax, 0.65, 2.25, 'Your phone', 11, ha='center', color=BLUE, fontweight='bold')
    t(ax, 0.65, 2.0, '(the client)', 9, ha='center')
    # 1 the ISP
    rbox(ax, 4.7, 3.9, 1.3, 0.6, 'white', INK)
    t(ax, 5.35, 4.2, 'ISP', 11, ha='center', fontweight='bold')
    arrow(ax, (1.2, 4.35), (4.7, 4.35))
    t(ax, 1.6, 4.45, 'Give me an IP address.', 9.5)
    arrow(ax, (4.7, 4.05), (1.2, 4.05), color=BLUE)
    t(ax, 1.6, 3.95, 'Here it is:', 9.5)
    t(ax, 2.4, 3.95, YOU, 9.5, color=BLUE, family=MONO, fontweight='bold')
    disc(ax, 1.42, 4.45, 1)
    # 2 the DNS
    rbox(ax, 4.7, 2.9, 1.3, 0.6, 'white', INK)
    t(ax, 5.35, 3.2, 'DNS', 11, ha='center', fontweight='bold')
    arrow(ax, (1.2, 3.3), (4.7, 3.3))
    t(ax, 1.6, 3.62, 'Give the IP address corresponding to', 9.5)
    t(ax, 1.6, 3.43, NAME + '?', 9.5)
    arrow(ax, (4.7, 3.02), (1.2, 3.02), color=ORANGE)
    t(ax, 1.6, 2.92, 'It is', 9.5)
    t(ax, 1.95, 2.92, SRV, 9.5, color=ORANGE, family=MONO, fontweight='bold')
    disc(ax, 1.42, 3.62, 2)
    # 4 the ISP and the internet
    rbox(ax, 5.85, 0.3, 0.75, 2.3, PALE_GREY, GREY, lw=1.0)
    for k, s in enumerate(['your ISP', 'and the', 'internet']):
        t(ax, 6.225, 1.65 - k * 0.2, s, 9, ha='center')
    disc(ax, 6.225, 2.4, 4)
    # the server and 5 its log
    rbox(ax, 6.95, 0.3, 2.55, 2.3, PALE_O, ORANGE, lw=1.6)
    t(ax, 8.225, 1.6, 'The server', 11, ha='center', color=ORANGE, fontweight='bold')
    t(ax, 8.225, 1.35, NAME, 9, ha='center')
    t(ax, 8.225, 1.12, SRV, 9.5, ha='center', color=ORANGE, family=MONO, fontweight='bold')
    rbox(ax, 6.95, 3.15, 2.55, 1.35, 'white', ORANGE, lw=1.4, r=0.03)
    t(ax, 7.08, 4.3, "The server's log", 10, color=ORANGE, fontweight='bold')
    for k, (s, col) in enumerate([('2026-12-06 20:00:04', INK), (YOU, BLUE), ('weather?city=Noida', INK)]):
        t(ax, 7.08, 4.0 - k * 0.25, s, 9.5, color=col, family=MONO, fontweight='bold' if col == BLUE else 'normal')
    arrow(ax, (8.225, 2.6), (8.225, 3.15), color=ORANGE)
    disc(ax, 9.3, 4.3, 5)
    # 3 the request, 6 the reply
    yq, yr = 2.05, 0.75
    arrow(ax, (1.2, yq), (6.95, yq), lw=1.6)
    arrow(ax, (6.95, yr), (1.2, yr), lw=1.6)
    strip(ax, 1.6, yq, 1.35, YOU, SRV, 'weather in Noida', BLUE, ORANGE)
    strip(ax, 1.6, yr, 1.35, SRV, YOU, '28 °C, clear', ORANGE, BLUE)
    t(ax, 1.6, yq + 0.4, 'The request', 10, fontweight='bold')
    t(ax, 1.6, yr + 0.4, 'The reply: the same layout, the addresses swapped', 10, fontweight='bold')
    disc(ax, 1.42, yq + 0.4, 3)
    disc(ax, 1.42, yr + 0.4, 6)
    if step:
        x0, y0, x1, y1 = REGIONS[step]
        veil = dict(facecolor='white', alpha=0.78, edgecolor='none', zorder=20)
        for (a, b, w, h) in [(0, 0, W, y0), (0, y1, W, H - y1), (0, y0, x0, y1 - y0), (x1, y0, W - x1, y1 - y0)]:
            if w > 0 and h > 0:
                ax.add_patch(Rectangle((a, b), w, h, **veil))
        ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0.02,rounding_size=0.08',
                                    fc='none', ec=ORANGE, lw=2.4, zorder=21))
        save(f, f'c17-col-step-{step}.png')
    else:
        save(f, 'c17-col-request.png')


# ---------------------------------------------------------------- a third-party cookie (O8)
def third_party():
    W, H = 9.6, 4.4
    f, ax = fig(W, H)
    t(ax, W / 2, H - 0.22, 'A third-party cookie: one advertiser on three sites', 13, ha='center', fontweight='bold')
    sites = [('store.example', '8:05 pm: you look\nat black jeans'),
             ('news.example', '9:10 pm: you read\nthe cricket score'),
             ('recipes.example', 'next morning: you\nopen a recipe')]
    for k, (dom, when) in enumerate(sites):
        x = 0.25 + k * 2.35
        rbox(ax, x, 1.75, 2.05, 1.95, PALE_B, BLUE, lw=1.4)
        t(ax, x + 1.025, 3.52, dom, 10, ha='center', family=MONO, color=BLUE, fontweight='bold')
        t(ax, x + 1.025, 3.05, when, 9.5, ha='center', linespacing=1.1)
        ad = PALE_G if k == 2 else PALE_P
        rbox(ax, x + 0.3, 1.9, 1.45, 0.72, ad, GREEN if k == 2 else PURPLE, lw=1.2, z=2)
        t(ax, x + 1.025, 2.26, 'advert: black jeans' if k == 2 else 'an advert box\nfrom ads.example', 9,
          ha='center', linespacing=1.05, zorder=3, fontweight='bold' if k == 2 else 'normal')
        ax.plot([x + 1.025, x + 1.025], [1.9, 1.5], color=PURPLE, lw=1.2, zorder=1)
    ax.plot([1.275, 7.0], [1.5, 1.5], color=PURPLE, lw=1.2, zorder=1)
    ax.plot([7.0, 7.0], [1.5, 0.75], color=PURPLE, lw=1.2, zorder=1)
    arrow(ax, (7.0, 0.75), (7.3, 0.75), color=PURPLE, lw=1.2)
    # the advertiser's server
    rbox(ax, 7.3, 0.2, 2.2, 1.1, PALE_P, PURPLE, lw=1.6)
    t(ax, 8.4, 1.1, "ads.example's server", 10, ha='center', color=PURPLE, fontweight='bold')
    t(ax, 8.4, 0.75, 'cookie id 7F3A seen at:\nstore (jeans), news, recipes', 9, ha='center', linespacing=1.1)
    # the browser's cookie jar
    rbox(ax, 7.3, 1.75, 2.2, 1.95, 'white', INK, lw=1.4)
    t(ax, 8.4, 3.5, 'Your browser keeps:', 10, ha='center', fontweight='bold')
    rbox(ax, 7.45, 2.75, 1.9, 0.5, PALE_B, BLUE, lw=1.0, z=2)
    t(ax, 8.4, 3.0, 'store.example: cart', 9, ha='center', family=MONO, zorder=3)
    rbox(ax, 7.45, 2.0, 1.9, 0.6, PALE_P, PURPLE, lw=1.0, z=2)
    t(ax, 8.4, 2.3, 'ads.example: id 7F3A\n(the same on every site)', 8.5, ha='center', family=MONO, zorder=3,
      linespacing=1.05)
    t(ax, 0.25, 0.72, 'Blue: the site you chose to visit (first-party).\nPurple: the advertiser whose box is on all three '
      '(third-party).\nThe same id comes back from every site, so the\nadvertiser can join your visits into one list.',
      9.5, linespacing=1.2)
    save(f, 'c17-col-third-party.png')


two_lanes()
request()
for s in range(1, 7):
    request(s)
third_party()
print('pictures:', checks[0], 'checks')
