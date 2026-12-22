"""Chapter 19 online pictures (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O-E approved).
Copied from the chapter (the printed figures are already drawn in colour: blue, green, orange), at their 300 dpi size:
  c19-col-ways-in.png        Figure 19.1, five ways malware gets in
  c19-col-phishing-sms.png   Figure 19.2, the fake "order on hold" SMS and its five warning signs
  c19-col-backup.png         Figure 19.3, the backup in two panels (Monday, Thursday)
  c19-ransomware.png         Figure 19.4 (book v7, 22 Dec), one ransomware attack in four steps (the printed line
                             drawing, copied by hand from images/c19-ransomware-v6-2.png; plan v7-1, O-B)
  c19-col-eavesdrop.png      Figure 19.5 (19.4 before v7), the eavesdropper's view over http and https
  c19-col-proxy.png          Figure 19.6 (19.5 before v7), the proxy with Chapter 17's packets
  c19-col-factors.png        Figure 19.7 (19.6 before v7), know, have, are
  c19-col-report.png         Figure 19.8 (19.7 before v7), reporting a cyber crime
  c19-col-mem-malware.png    the malware strip (spreads, crawls, hides, shouts, watches)
Drawn here, online only:
  c19-col-proxy-vpn.png      the proxy figure with a third lane for a VPN (packets 1 and 4 scrambled; whose log keeps
                             which address; what the cafe's Wi-Fi sees) (F3)
  c19-col-bystander.png      the bystander's flowchart (E4), with the four steps of 19.4 numbered as in print
The helpers (txt, box, arrow) are those of the chapter's tools/figures_v1.py (importing it redraws its figures,
unchanged). Every text at 8.5 pt or more.
Run from the repository root:  python tools/ch19_pictures.py"""
import importlib.util
import shutil
import sys
from pathlib import Path

from matplotlib.patches import Circle, Polygon, Rectangle
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch19_common import CH, IMG, ok  # noqa: E402

PAIRS = [('c19-ways-in-v1.png', 'c19-col-ways-in.png'), ('c19-phishing-sms-v1.png', 'c19-col-phishing-sms.png'),
         ('c19-backup-v2.png', 'c19-col-backup.png'), ('c19-eavesdrop-v1.png', 'c19-col-eavesdrop.png'),
         ('c19-proxy-v3.png', 'c19-col-proxy.png'), ('c19-factors-v1.png', 'c19-col-factors.png'),
         ('c19-report-v1.png', 'c19-col-report.png'), ('c19-mem-malware-v2.png', 'c19-col-mem-malware.png')]
for src, dst in PAIRS:
    s = CH / 'images' / src
    ok(s.exists(), f'missing {s}')
    shutil.copy(s, IMG / dst)
    im = Image.open(IMG / dst)
    ok(im.width >= 900 and im.mode in ('RGB', 'RGBA'), f'{dst}: {im.size} {im.mode}')
    print('copied', dst, im.size)

spec = importlib.util.spec_from_file_location('f1', CH / 'tools' / 'figures_v1.py')
f1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f1)
f1.IMG = IMG
INK, OR, OR3, GREY, GRN, GR3 = f1.INK, f1.OR, f1.OR3, f1.GREY, f1.GRN, f1.GR3
BLUE, PUR, PU3 = '#1F4E79', '#6A1B9A', '#EFE3F6'
txt, canvas, box, arrow = f1.txt, f1.canvas, f1.box, f1.arrow
SMALLEST = f1.SMALLEST
SMALLEST.clear()

IP = {'A': ('198.51.100.23', BLUE), 'B': ('192.0.2.50', GRN), 'C': ('203.0.113.25', OR), 'V': ('192.0.2.80', PUR)}
RH, LW, VW = 0.19, 0.36, 0.92


def save(fig, name):
    fig.savefig(IMG / name, dpi=300, facecolor='white')
    import matplotlib.pyplot as plt
    plt.close(fig)
    print('drew', name)


def packet(ax, x, yc, src, dst, data, locked=False):
    top = yc + 1.5 * RH
    rows = [('From', IP[src][0], IP[src][1], 'Consolas', 'bold'), ('To', IP[dst][0], IP[dst][1], 'Consolas', 'bold'),
            ('Data', data, PUR if locked else INK, 'Calibri', 'bold' if locked else 'normal')]
    for k, (lab, val, col, fam, wt) in enumerate(rows):
        y = top - (k + 1) * RH
        face = PU3 if (locked and lab == 'Data') else 'white'
        ax.add_patch(Rectangle((x, y), LW, RH, facecolor='#F2F2F2', edgecolor=INK, lw=0.8, zorder=4))
        ax.add_patch(Rectangle((x + LW, y), VW, RH, facecolor=face, edgecolor=INK, lw=0.8, zorder=4))
        txt(ax, x + LW / 2, y + RH / 2, lab, 8.5, ha='center', va='center', color=GREY, zorder=5)
        txt(ax, x + LW + VW / 2, y + RH / 2, val, 8.5, ha='center', va='center', color=col, family=fam, weight=wt,
            zorder=5)


def node(ax, x, y, w, h, letter, name, color, face):
    box(ax, x, y, w, h, face, color, lw=1.2)
    txt(ax, x + w / 2, y + h / 2 + 0.1, f'{letter}  {name}', 9.5, ha='center', va='center', weight='bold', color=color)
    txt(ax, x + w / 2, y + h / 2 - 0.12, IP[letter][0], 8.5, ha='center', va='center', color=INK, family='Consolas')


def dot(ax, x, y, n):
    ax.add_patch(Circle((x, y), 0.095, facecolor=OR, edgecolor=OR, zorder=6))
    txt(ax, x, y - 0.005, str(n), 8.5, color='white', ha='center', va='center', weight='bold', zorder=7)


def note(ax, xc, y, text, edge, w):
    box(ax, xc - w / 2, y, w, 0.22, 'white', edge, lw=0.8, r=0.03)
    txt(ax, xc, y + 0.11, text, 8.5, ha='center', va='center', color=INK)


def middle_lane(ax, b, M, mname, mcol, mface, locked):
    """A -> M -> C and back, packets 1-4; packets 1 and 4 scrambled if locked (the VPN lane)."""
    NW, NH, up, down = 1.0, 1.0, 0.84, 0.16
    PW = LW + VW
    node(ax, 0.02, b, NW, NH, 'A', 'your phone', BLUE, '#DEEAF6')
    node(ax, 2.8, b, NW, NH, M, mname, mcol, mface)
    node(ax, 5.58, b, NW, NH, 'C', 'the website', OR, OR3)
    G = 1.78
    x1, x2 = 1.02 + G - 0.12 - PW, 3.8 + G - 0.12 - PW
    arrow(ax, (1.02, b + up), (2.8, b + up))
    packet(ax, x1, b + up, 'A', M, 'scrambled' if locked else 'get weather', locked)
    dot(ax, x1 - 0.17, b + up, 1)
    arrow(ax, (3.8, b + up), (5.58, b + up))
    packet(ax, x2, b + up, M, 'C', 'weather')
    dot(ax, x2 - 0.17, b + up, 2)
    arrow(ax, (5.58, b + down), (3.8, b + down))
    packet(ax, 3.8 + 0.12, b + down, 'C', M, '28 °C')
    dot(ax, 3.8 + 0.12 + PW + 0.17, b + down, 3)
    arrow(ax, (2.8, b + down), (1.02, b + down))
    packet(ax, 1.02 + 0.12, b + down, M, 'A', 'scrambled' if locked else '28 °C', locked)
    dot(ax, 1.02 + 0.12 + PW + 0.17, b + down, 4)
    note(ax, 6.0, b + NH + 0.16, f"C's log keeps: {M}'s IP", OR, 1.15)
    note(ax, 3.3, b + NH + 0.16, f"{M}'s log keeps: A's IP, and what A asked", mcol, 2.2)


def proxy_vpn(name):
    W, Hh = 6.6, 5.75
    fig, ax = canvas(W, Hh)
    PW = LW + VW
    NW, NH, up, down = 1.0, 1.0, 0.84, 0.16
    txt(ax, 0.02, Hh - 0.12, 'Every packet, as in Chapter 17: From (source IP) · To (destination IP) · Data', 9,
        ha='left', va='center', color=INK, style='italic')
    b = 4.1
    txt(ax, 0.02, b + NH + 0.27, 'Without a proxy', 10, ha='left', va='center', weight='bold', color=INK)
    node(ax, 0.02, b, NW, NH, 'A', 'your phone', BLUE, '#DEEAF6')
    node(ax, 5.58, b, NW, NH, 'C', 'the website', OR, OR3)
    arrow(ax, (1.02, b + up), (5.58, b + up))
    packet(ax, 1.55, b + up, 'A', 'C', 'weather in Noida')
    arrow(ax, (5.58, b + down), (1.02, b + down))
    packet(ax, 5.58 - 0.41 - PW, b + down, 'C', 'A', '28 °C, clear')
    note(ax, 6.0, b + NH + 0.16, "C's log keeps: A's IP", OR, 1.15)
    ax.plot([0.02, 6.58], [b - 0.25, b - 0.25], color=GREY, lw=0.6, ls=(0, (4, 3)))
    b = 2.2
    txt(ax, 0.02, b + NH + 0.27, 'With a proxy', 10, ha='left', va='center', weight='bold', color=INK)
    middle_lane(ax, b, 'B', 'the proxy', GRN, GR3, False)
    ax.plot([0.02, 6.58], [b - 0.25, b - 0.25], color=GREY, lw=0.6, ls=(0, (4, 3)))
    b = 0.55
    txt(ax, 0.02, b + NH + 0.27, 'With a VPN', 10, ha='left', va='center', weight='bold', color=INK)
    middle_lane(ax, b, 'V', 'the VPN', PUR, PU3, True)
    txt(ax, 3.3, 0.2, "The café's Wi-Fi and your internet provider see only packets 1 and 4: scrambled data between A and V.",
        8.5, ha='center', va='center', color=PUR, style='italic')
    save(fig, name)


def bystander(name):
    """You see a classmate being mocked in a group: the four steps of 19.4, numbered as in print, with the danger
    question first (threats or private photos go to an adult and the police at once, 19.6)."""
    W, Hh = 6.4, 5.3
    fig, ax = canvas(W, Hh)
    cx = 2.3

    def step(y, n, text, face='#DEEAF6', edge=BLUE, w=3.6, h=0.55):
        box(ax, cx - w / 2, y - h / 2, w, h, face, edge, lw=1.2)
        txt(ax, cx, y, text, 9.5, ha='center', va='center', color=INK)
        if n:
            ax.add_patch(Circle((cx - w / 2 + 0.02, y + h / 2 - 0.02), 0.13, facecolor=OR, edgecolor=OR, zorder=5))
            txt(ax, cx - w / 2 + 0.02, y + h / 2 - 0.025, str(n), 9, color='white', ha='center', va='center',
                weight='bold', zorder=6)
    step(5.0, None, 'You see a classmate mocked or threatened\nin a group or a comment thread', OR3, OR, h=0.6)
    ax.add_patch(Polygon([(cx, 4.45), (cx + 1.5, 3.95), (cx, 3.45), (cx - 1.5, 3.95)], facecolor='white', edgecolor=INK,
                         lw=1.2))
    txt(ax, cx, 3.95, 'Threats, private photos\nor a fake profile?', 9.5, ha='center', va='center', color=INK)
    arrow(ax, (cx, 4.7), (cx, 4.45))
    step(2.9, 1, 'Do not join in: do not like,\nlaugh at or forward it')
    step(2.15, 2, 'Save the evidence: screenshots\nwith the sender, date and time')
    step(1.4, 3, 'Support the person privately:\n"I saw it, it is not your fault"')
    step(0.65, 4, 'Tell a trusted adult,\nor report it on the platform')
    arrow(ax, (cx, 3.45), (cx, 3.18))
    txt(ax, cx + 0.08, 3.3, 'No', 9.5, color=INK, va='center')
    for y in (2.62, 1.87, 1.12):
        arrow(ax, (cx, y), (cx, y - 0.2))
    box(ax, 4.55, 3.55, 1.8, 0.8, '#FDE7E9', '#B00020', lw=1.2)
    txt(ax, 5.45, 3.95, 'Save the evidence, tell\nan adult at once, and\nreport to the police (19.6)', 9,
        ha='center', va='center', color=INK)
    arrow(ax, (cx + 1.5, 3.95), (4.55, 3.95))
    txt(ax, 3.95, 4.05, 'Yes', 9.5, color=INK)
    save(fig, name)


proxy_vpn('c19-col-proxy-vpn.png')
bystander('c19-col-bystander.png')
ok(min(SMALLEST) >= 8.5, min(SMALLEST))
print('smallest text', min(SMALLEST), 'pt')
