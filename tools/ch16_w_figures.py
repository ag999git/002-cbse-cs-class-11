"""Chapter 16, book v12 (21 Dec 2026; online plan ch16-online-plan-v11-1.md, O-B): the new figures of the book online.
  c16-which-module.png       W1, the line drawing of the book (16.1), copied from the chapter folder
  c16-mean-median.png        W4, the line drawing of the book (16.7), copied from the chapter folder
  c16-col-mean-median.png    W4 in full colour, drawn here by program from the same values (asserted): the week's sales
                             as dots on one line, the mean and the median marked; under it the same week with 15
                             replaced by 200: the mean moves, the median stays
No AI picture. Run from the repository root:  py -3.12 -X utf8 tools/ch16_w_figures.py"""
import shutil
import statistics
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

R = Path(__file__).resolve().parents[1]
IMG = R / 'book' / 'assets' / 'images' / 'ch16'
CH = R.parents[1] / '01-all-chapters-of-cbse-11' / 'ch16-python-modules' / 'images'
for f in ('calibri.ttf', 'calibrib.ttf'):
    font_manager.fontManager.addfont('C:/Windows/Fonts/' + f)
plt.rcParams['font.family'] = 'Calibri'
INK, GREY = '#262626', '#595959'
DOT, MEDIAN, MEAN, BAND1, BAND2 = '#1F77B4', '#C55A11', '#2E8B57', '#EAF2FB', '#FDF1E8'


def copy_line_drawings():
    for src, dst in (('c16-which-module-v10-2.png', 'c16-which-module.png'),
                     ('c16-mean-median-v10-2.png', 'c16-mean-median.png')):
        shutil.copyfile(CH / src, IMG / dst)
        print('copied', dst)


def mean_median_colour():
    week = [12, 7, 15, 9, 15, 4, 11]
    big = [12, 7, 200, 9, 15, 4, 11]
    m1, d1 = statistics.mean(week), statistics.median(week)
    m2, d2 = statistics.mean(big), statistics.median(big)
    assert (round(m1, 2), d1, round(m2, 2), d2) == (10.43, 11, 36.86, 11)
    W, Hh = 6.6, 2.35
    fig = plt.figure(figsize=(W, Hh))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, Hh)
    ax.axis('off')
    x0, x1, lo, hi = 0.55, 6.05, 0, 40

    def X(v):
        return x0 + (min(v, hi) - lo) / (hi - lo) * (x1 - x0)

    for row, data, mean, med, y, label, band in [(0, week, m1, d1, 1.5, 'The week', BAND1),
                                                (1, big, m2, d2, 0.45, '15 → 200', BAND2)]:
        ax.add_patch(FancyBboxPatch((0.03, y - 0.3), W - 0.06, 0.98, boxstyle='round,pad=0,rounding_size=0.06',
                                    facecolor=band, edgecolor='none'))
        ax.plot([x0, x1], [y, y], color=INK, lw=1)
        for t in range(0, 41, 5):
            ax.plot([X(t), X(t)], [y - 0.04, y + 0.04], color=INK, lw=0.7)
            ax.text(X(t), y - 0.16, str(t), fontsize=8.5, ha='center', va='center', color=GREY)
        ax.text(0.08, y + 0.2, label, fontsize=9.5, ha='left', va='center', fontweight='bold', color=INK)
        seen = {}
        for v in sorted(data):
            if v > hi:
                continue
            k = seen.get(v, 0)
            seen[v] = k + 1
            ax.plot([X(v)], [y + 0.1 + 0.13 * k], 'o', ms=6, color=DOT)
        if row == 1:
            ax.plot([x1, x1 + 0.22], [y, y], color=INK, lw=1, linestyle=(0, (3, 2)))
            ax.plot([x1 + 0.3], [y + 0.1], 'o', ms=6, color='#D62728')
            ax.text(x1 + 0.3, y + 0.28, '200', fontsize=9, ha='center', va='center', color='#D62728',
                    fontweight='bold')
        ax.plot([X(med)], [y + 0.5], 'v', ms=8, color=MEDIAN)
        ax.text(X(med) + 0.08, y + 0.64, f'median {med}', fontsize=9, ha='left', va='center', color=MEDIAN,
                fontweight='bold')
        ax.plot([X(mean)], [y + 0.5], 'v', ms=8, color=MEAN)
        ax.text(X(mean) - 0.08, y + 0.64, f'mean {round(mean, 2)}', fontsize=9, ha='right' if row == 0 else 'center',
                va='center', color=MEAN, fontweight='bold')
    p = IMG / 'c16-col-mean-median.png'
    fig.savefig(p, dpi=300, facecolor='white')
    plt.close(fig)
    print('drew', p.name)


if __name__ == '__main__':
    copy_line_drawings()
    mean_median_colour()
