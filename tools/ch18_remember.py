"""Chapter 18 "Remember it" page (7 Dec 2026; ch18-memory-aids-ideas-v4-2.md, "E1 F1, M1 to M9 approved, P1"):
the nine memory aids together, each with its fact, the hook, and a quick check; the three memory pictures of the book
(copied by tools/ch18_pictures.py) and, online only, the "Which violation?" flowchart (M3), drawn here.
Every hook must be in the printed chapter (Chapter 18 v5 or later), word for word.
Writes book/unit-3/018-ch18-intellectual-property-and-open-source/revise-remember-it.md and
       book/assets/images/ch18/c18-col-violation-flow.png
Run from the repository root:  python tools/ch18_remember.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_common import IMG, answer_box, chapter_md, checks, head, ok, pic, write  # noqa: E402

CH = chapter_md()
for hook in ['**Remember it: 60 – 20 – 10.**', '*Credit* cures plagiarism; only *permission* cures infringement.',
             'four Rs: **run**, **read** (study), **rewrite** (change) and **redistribute**',
             '**Remember it: build the six', '**G**PL: **g**ive the source', '**Full forms:** **IPR**',
             '**body** (biometric), **health**, **money**, **papers**, **photos**', 'is allowed.']:
    ok(hook in CH, 'not in the printed chapter: ' + hook)


def flow_picture():
    """Which violation? Software without a licence -> piracy; another's mark -> trademark infringement; then the two
    questions of Figure 18.2: permission (no: copyright infringement) and credit (no: plagiarism)."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
    plt.rcParams['font.family'] = 'Segoe UI'
    W, H = 6.6, 7.0
    f = plt.figure(figsize=(W, H))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    INK, OR, BL, PO, PB, GN, PG = '#222222', '#E8730C', '#2F6DB5', '#FDE6CF', '#DCE8F7', '#2E7D32', '#E3F1E4'

    def box(x, y, w, h, s, n, fc=PB, ec=BL, shape='round', bold=False):
        if shape == 'diamond':
            ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)], fc=fc, ec=ec,
                                 lw=1.4))
        else:
            r = 0.25 if shape == 'pill' else 0.06
            ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                        fc=fc, ec=ec, lw=1.4))
        ax.text(x, y, s, ha='center', va='center', fontsize=9.5, color=INK, linespacing=1.1,
                fontweight='bold' if bold else 'normal')
        dx = -w / 2 if shape == 'diamond' else -w / 2 + 0.02     # a diamond's disc on its left corner
        dy = 0 if shape == 'diamond' else h / 2 - 0.02
        ax.add_patch(plt.Circle((x + dx, y + dy), 0.13, color=OR, zorder=5))
        ax.text(x + dx, y + dy - 0.005, str(n), ha='center', va='center', fontsize=9, color='white',
                fontweight='bold', zorder=6)

    def arr(a, b):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=INK, lw=1.3))

    def lab(x, y, s):
        ax.text(x, y, s, fontsize=9.5, color=INK)
    cx, rx = 2.2, 5.15
    box(cx, 6.65, 1.4, 0.45, 'Start: a case', 1, PO, OR, 'pill')
    box(cx, 5.65, 2.9, 1.05, 'Software used\nwithout a licence?', 2, 'white', INK, 'diamond')
    box(rx, 5.65, 2.3, 0.6, 'Software piracy', 3, PO, OR, bold=True)
    box(cx, 4.25, 2.9, 1.05, 'Another\'s brand name\nor logo, or a near-copy?', 4, 'white', INK, 'diamond')
    box(rx, 4.25, 2.3, 0.6, 'Trademark\ninfringement', 5, PO, OR, bold=True)
    box(cx, 2.85, 2.9, 1.05, 'Did the owner give\npermission (a licence)?', 6, 'white', INK, 'diamond')
    box(rx, 2.85, 2.3, 0.6, 'Copyright\ninfringement', 7, PO, OR, bold=True)
    box(cx, 1.45, 2.9, 1.05, 'Did you give credit\n(name the creator)?', 8, 'white', INK, 'diamond')
    box(rx, 1.45, 2.3, 0.6, 'Plagiarism', 9, PO, OR, bold=True)
    box(cx, 0.35, 2.0, 0.45, 'End', 10, PG, GN, 'pill')
    arr((cx, 6.42), (cx, 6.18))
    arr((cx + 1.45, 5.65), (rx - 1.15, 5.65))
    lab(cx + 1.5, 5.73, 'Yes')
    arr((cx, 5.12), (cx, 4.78))
    lab(cx + 0.08, 4.88, 'No')
    arr((cx + 1.45, 4.25), (rx - 1.15, 4.25))
    lab(cx + 1.5, 4.33, 'Yes')
    arr((cx, 3.72), (cx, 3.38))
    lab(cx + 0.08, 3.48, 'No')
    arr((cx + 1.45, 2.85), (rx - 1.15, 2.85))
    lab(cx + 1.5, 2.93, 'No')
    # Yes (permission) goes down to the credit question; the infringement box rejoins it: a case can be both
    arr((cx, 2.32), (cx, 1.98))
    lab(cx - 0.38, 2.02, 'Yes')
    ax.plot([rx, rx, cx], [2.55, 2.15, 2.15], color=INK, lw=1.3)
    arr((cx + 1.45, 1.45), (rx - 1.15, 1.45))
    lab(cx + 1.5, 1.53, 'No')
    arr((cx, 0.92), (cx, 0.58))
    lab(cx + 0.08, 0.68, 'Yes')
    f.savefig(IMG / 'c18-col-violation-flow.png', dpi=200, facecolor='white')
    plt.close(f)
    ok((IMG / 'c18-col-violation-flow.png').stat().st_size > 10000)


def check(q, a):
    return f'**Quick check.** {q}\n\n' + answer_box(a)


def page():
    md = head('Remember it: Chapter 18', 'Revise',
              'Most of this chapter is understood, not learnt; but a few facts must be reproduced exactly for 1- and '
              '2-mark answers. The book prints a memory aid beside each of them; this page puts the nine together, '
              'each with its fact, its hook and a quick check')
    md += ('**How to use this page.** Read a section, cover it, and say the hook aloud; then rebuild the fact from the '
           'hook. A hook is only a way back to the fact: in the exam, write the fact in full.\n\n')

    md += '## 1. The three rights: 60 – 20 – 10 (section 18.3)\n\n'
    md += pic('c18-col-mem-60-20-10.png', 'Three steps going down: copyright 60 years after the author\'s death, '
              'automatic; patent 20 years from filing, apply; trademark 10 years, renewable, register', 420)
    md += ('In the order of the syllabus (copyright, patent, trademark) the years fall: **60, 20, 10**. The copyright '
           'is counted from the author\'s death (for a work published in the author\'s lifetime); the patent from the '
           'date of filing; the trademark is renewed again and again. And the ways you get them run '
           '**automatic → apply → register**.\n\n')
    md += check('Which right lasts 20 years, and how do you get it?',
                'A **patent**: you must **apply** (file) for it, and it lasts 20 years from the date of filing.')

    md += '## 2. The letter tells you the symbol (section 18.3)\n\n'
    md += ('| Symbol | The letter | Means |\n|---|---|---|\n| © | **C** | **C**opyright |\n'
           '| ® | **R** | **R**egistered trademark |\n| ™ | **T M** | **T**rade **M**ark claimed, not yet registered |\n\n')
    md += check('A new brand prints ™ beside its name. Is the mark registered?',
                'Not necessarily: ™ only says the mark is **claimed** as a trademark; ® says it is **registered**.')

    md += '## 3. Which violation? Credit or permission (section 18.4)\n\n'
    md += ('**The hook:** *credit* cures plagiarism; only *permission* cures infringement. The flowchart below asks the '
           'questions in order; the last two are the two questions of Figure 18.2. A case can reach two orange boxes: '
           'used without permission **and** without credit is both copyright infringement and plagiarism.\n\n')
    md += pic('c18-col-violation-flow.png', 'Flowchart: software used without a licence? then software piracy; '
              'another\'s brand name or logo? then trademark infringement; did the owner give permission? if not, '
              'copyright infringement; did you give credit? if not, plagiarism', 560)
    md += ('Practise it on [Name the violation](see-it-name-the-violation.md): thirty cases, each with its reason.\n\n')
    md += check('Asha uses a song in her video and names the singer, but never asked anyone. Follow the flowchart.',
                'Not software (box 2: No); not a brand (box 4: No); no permission (box 6: No) → **copyright '
                'infringement**; then credit was given (box 8: Yes) → End. Copyright infringement only.')

    md += '## 4. The software grid: two questions (section 18.5)\n\n'
    md += pic('c18-col-mem-software-grid.png', 'A grid: free of cost and code closed: freeware (shareware too, for a '
              'while); free of cost and code open: FOSS; paid and code closed: proprietary; paid and code open: free '
              'software, sold, but the code stays open', 400)
    md += ('Ask **what does it cost?** and **is the code open?** Freeware and FOSS are both free of cost, but they sit '
           'in different columns: that is the common mistake "freeware is open source" seen at a glance. And free '
           'software may be sold: "free" is about the open code and the freedoms, not the price.\n\n')
    md += check('A program costs nothing, but its code is secret. Which box?',
                'Top left: **freeware** (free of cost, code closed). It is not open source.')

    md += '## 5. The four freedoms: four Rs (section 18.5)\n\n'
    md += ('| R | The freedom |\n|---|---|\n| **Run** | run the program for any purpose |\n'
           '| **Read** | study how it works (this needs the source code) |\n| **Rewrite** | change it |\n'
           '| **Redistribute** | share copies, and share your changed versions |\n\n'
           'The four Rs are a hook, not the definition: in the exam, write the four freedoms in full.\n\n')
    md += check('Which of the four Rs needs the source code?',
                '**Read** (study) and **rewrite** (change): you cannot study or change a program without its source '
                'code.')

    md += '## 6. Creative Commons: build the six (section 18.6)\n\n'
    md += pic('c18-col-mem-cc-grid.png', 'A grid of the six Creative Commons licences: rows BY, BY plus SA, BY plus '
              'ND; columns business use allowed, NC no business use; CC BY most open, CC BY-NC-ND most closed', 420)
    md += ('**BY** is in every licence. Add at most one of **SA** and **ND**: they never go together, because ND allows '
           'no changes, so there is nothing to share alike. Then choose **NC** or not. Three rows times two columns: '
           '**six** licences. CC BY is the most open, CC BY-NC-ND the most closed; **CC0** stands outside the grid: '
           'it asks for nothing at all. Try every combination on [Build a Creative Commons '
           'licence](see-it-build-a-cc-licence.md).\n\n')
    ok(3 * 2 == 6)
    md += check('How many of the six licences forbid business use? Name them.',
                '**Three**, the right-hand column: CC BY-NC, CC BY-NC-SA and CC BY-NC-ND.')

    md += '## 7. GPL gives, Apache allows (section 18.6)\n\n'
    md += ('**G**PL: **g**ive the source with every changed copy you share (copyleft keeps it open). **A**pache: '
           '**a**llows your changed version to be closed, if the licence and notices go with it and changes are '
           'marked (a permissive licence).\n\n')
    md += check('A company wants to put a library inside its closed app. Which of the two licences allows it?',
                '**Apache** (it **a**llows a closed version). Under the GPL, a shared changed version must stay open, '
                'with its source code.')

    md += '## 8. Full forms (sections 18.1, 18.5, 18.6)\n\n'
    md += ('| Short | Full form |\n|---|---|\n| IPR | Intellectual property rights |\n'
           '| GPL | (GNU) General Public License |\n| GNU | GNU\'s Not Unix (the name contains itself) |\n'
           '| OSS | Open source software |\n| FOSS | Free and open source software |\n'
           '| FLOSS | Free/libre and open source software (libre: free as in freedom) |\n| CC | Creative Commons |\n\n')
    md += check('Expand FLOSS. What does its L stand for?',
                'Free/libre and open source software; **libre** is the word for freedom, so "free" is not read as '
                '"free of cost".')

    md += '## 9. Sensitive data in five words (section 18.1)\n\n'
    md += ('Count them on one hand: **body** (biometric: a fingerprint, a face scan), **health** (health records), '
           '**money** (bank and card details), **papers** (identity and personal documents), **photos** (private '
           'photos and recordings).\n\n')
    md += check('Is your favourite colour sensitive data?',
                'No: none of the five. It cannot be used to pretend to be you or to steal from you.')
    md += ('---\n\nThe same hooks are among the [flashcards](flashcards.md); the whole chapter is on the '
           '[cheat sheet](revise-cheat-sheet.md) and the [chapter map](revise-chapter-map.md).\n')
    write('revise-remember-it.md', md)


if __name__ == '__main__':
    flow_picture()
    page()
    print(f'Remember it: {checks[0]} checks')
