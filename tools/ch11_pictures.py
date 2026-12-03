"""Chapter 11: the full-colour drawings of the online pages (3 Dec 2026; rule of 1 Dec: full colour online, highest quality).
They are drawings, not screenshots, in the colours the real screens use:
  c11-col-idle-syntax.png      IDLE's colours (a misspelt keyword stays black) and its SyntaxError box     (O3)
  c11-col-dbg-1.png … -5.png   IDLE's debugger, step by step, on the test-marks program of 11.4            (O7)
  c11-col-vscode-debug.png     the VS Code debugger: breakpoint, paused line, Variables, toolbar, terminal (O13)
IDLE's colours are its default theme ("IDLE Classic"): keywords #FF7700, built-ins #900090, strings #00AA00, comments
#DD0000, the error mark #FF7777, a breakpoint line #FFFF55. Every picture is drawn at twice its size and reduced, for
sharp text. Run from the repository root:  python tools/ch11_pictures.py"""
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch11'
S = 2                                   # drawn at 2x, saved at 1x
UI = 'C:/Windows/Fonts/calibri.ttf'
UIB = 'C:/Windows/Fonts/calibrib.ttf'
MONO = 'C:/Windows/Fonts/consola.ttf'
KW = '#FF7700'
BI = '#900090'
STR = '#00AA00'
COM = '#DD0000'
ERR = '#FF7777'
BRK = '#FFFF55'
KEYWORDS = {'if', 'else', 'elif', 'while', 'for', 'in', 'break', 'continue', 'True', 'False', 'None', 'and', 'or', 'not'}
BUILTINS = {'print', 'input', 'int', 'float', 'str', 'range', 'len', 'type'}


def F(path, size):
    return ImageFont.truetype(path, size * S)


def canvas(w, h, bg='#FFFFFF'):
    im = Image.new('RGB', (w * S, h * S), bg)
    return im, ImageDraw.Draw(im)


def save(im, name):
    w, h = im.size
    im = im.resize((w // S, h // S), Image.LANCZOS)
    im.save(IMG / name, optimize=True)
    print('drew', name, im.size)


def R(d, x1, y1, x2, y2, fill=None, outline=None, width=1, radius=0):
    box = [x1 * S, y1 * S, x2 * S, y2 * S]
    if radius:
        d.rounded_rectangle(box, radius * S, fill=fill, outline=outline, width=width * S)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=width * S)


def T(d, x, y, text, font, fill='#000000', anchor='la'):
    d.text((x * S, y * S), text, font=font, fill=fill, anchor=anchor)


def window(d, x, y, w, h, title, dark=False, menu=None):
    """A desktop window: title bar, optional menu bar; returns the y where the content starts."""
    R(d, x, y, x + w, y + h, fill='#1E1E1E' if dark else '#FFFFFF', outline='#7A7A7A')
    R(d, x, y, x + w, y + 26, fill='#323233' if dark else '#F3F3F3')
    T(d, x + 10, y + 6, title, F(UI, 13), '#CCCCCC' if dark else '#1A1A1A')
    col = '#CCCCCC' if dark else '#333333'
    bx = x + w - 74
    d.line([bx * S, (y + 14) * S, (bx + 10) * S, (y + 14) * S], fill=col, width=S)
    bx += 26
    d.rectangle([bx * S, (y + 8) * S, (bx + 10) * S, (y + 18) * S], outline=col, width=S)
    bx += 26
    d.line([bx * S, (y + 8) * S, (bx + 10) * S, (y + 18) * S], fill=col, width=S)
    d.line([bx * S, (y + 18) * S, (bx + 10) * S, (y + 8) * S], fill=col, width=S)
    top = y + 26
    if menu:
        R(d, x + 1, top, x + w - 1, top + 22, fill='#FFFFFF' if not dark else '#2D2D2D')
        cx = x + 10
        for m in menu:
            T(d, cx, top + 4, m, F(UI, 12), '#1A1A1A' if not dark else '#CCCCCC')
            cx += d.textlength(m, font=F(UI, 12)) / S + 16
        d.line([(x + 1) * S, (top + 22) * S, (x + w - 1) * S, (top + 22) * S], fill='#DDDDDD', width=S)
        top += 22
    return top


def code_line(d, x, y, line, font, default='#000000', misspelt=()):
    """One line of Python in IDLE's colours."""
    pos = x
    for tok in re.findall(r'"[^"]*"?|#.*|\w+|\s+|.', line):
        if tok.startswith('"'):
            col = STR
        elif tok.startswith('#'):
            col = COM
        elif tok in KEYWORDS:
            col = KW
        elif tok in BUILTINS:
            col = BI
        else:
            col = default
        T(d, pos, y, tok, font, col)
        pos += d.textlength(tok, font=font) / S
    return pos


def callout(d, x, y, n, text, w=230):
    """A numbered orange note (the book's accent)."""
    R(d, x, y, x + w, y + 40, fill='#FBE5D6', outline='#C55A11', radius=6)
    d.ellipse([(x - 12) * S, (y + 8) * S, (x + 12) * S, (y + 32) * S], fill='#C55A11')
    T(d, x, y + 20, str(n), F(UIB, 13), '#FFFFFF', anchor='mm')
    lines = text.split('\n')
    for i, ln in enumerate(lines):
        T(d, x + 18, y + 6 + i * 15 + (7 if len(lines) == 1 else 0), ln, F(UI, 12.5), '#1A1A1A')


# ------------------------------------------------------------------ IDLE colours and the SyntaxError box
def idle_syntax():
    im, d = canvas(1180, 400, '#EAEAEA')
    mono = F(MONO, 15)
    top = window(d, 20, 20, 540, 300, 'marks.py - C:/Users/student/marks.py (3.12.7)',
                 menu=['File', 'Edit', 'Format', 'Run', 'Options', 'Window', 'Help'])
    lines = ['# Is a misspelt keyword coloured?', 'marks = int(input("Marks: "))', 'if marks >= 33:', '    print("Pass")',
             'whlie marks > 100:', '    marks = marks - 1']
    for i, ln in enumerate(lines):
        code_line(d, 34, top + 14 + i * 24, ln, mono)
    callout(d, 300, top + 160, 1, 'whlie stays black: it is misspelt.\nif and while turn orange.', 245)
    T(d, 30, 345, 'Keywords orange · built-in functions purple · strings green · comments red', F(UI, 14), '#333333')
    # right: the box after F5
    top = window(d, 600, 20, 560, 300, 'pass.py - C:/Users/student/pass.py (3.12.7)',
                 menu=['File', 'Edit', 'Format', 'Run', 'Options', 'Window', 'Help'])
    lines = ['marks = int(input("Marks: "))', 'if marks >= 33', '    print("Pass")']
    for i, ln in enumerate(lines):
        end = code_line(d, 614, top + 14 + i * 24, ln, mono)
        if i == 1:
            R(d, end, top + 12 + i * 24, end + 10, top + 32 + i * 24, fill=ERR)
    # the message box
    bx, by = 740, 160
    R(d, bx, by, bx + 300, by + 130, fill='#FFFFFF', outline='#7A7A7A')
    R(d, bx, by, bx + 300, by + 26, fill='#F3F3F3')
    T(d, bx + 10, by + 6, 'SyntaxError', F(UI, 13))
    d.ellipse([(bx + 18) * S, (by + 42) * S, (bx + 46) * S, (by + 70) * S], fill='#D83B01')
    d.line([(bx + 26) * S, (by + 50) * S, (bx + 38) * S, (by + 62) * S], fill='#FFFFFF', width=3 * S)
    d.line([(bx + 26) * S, (by + 62) * S, (bx + 38) * S, (by + 50) * S], fill='#FFFFFF', width=3 * S)
    T(d, bx + 60, by + 48, "expected ':'", F(UI, 15))
    R(d, bx + 210, by + 92, bx + 285, by + 118, fill='#E1E1E1', outline='#0078D4', width=1)
    T(d, bx + 247, by + 105, 'OK', F(UI, 13), anchor='mm')
    callout(d, 640, top + 230, 2, 'F5: a box names the error; the place\nis marked in red. Press OK, correct it.', 300)
    save(im, 'c11-col-idle-syntax.png')


# ------------------------------------------------------------------ IDLE's debugger
PROG = ['t1 = input("Test 1: ")', 't2 = input("Test 2: ")', 't3 = input("Test 3: ")', 'print("Total:", t1 + t2 + t3)']


def shell(d, x, y, w, h, lines, menu_open=False):
    top = window(d, x, y, w, h, 'IDLE Shell 3.12.7', menu=['File', 'Edit', 'Shell', 'Debug', 'Options', 'Window', 'Help'])
    mono = F(MONO, 13)
    for i, ln in enumerate(lines):
        col = '#0000FF' if ln.startswith('Python') else ('#C00000' if ln.startswith('[DEBUG') else '#000000')
        if ln.startswith('Test'):
            p, v = ln.split(': ')
            T(d, x + 12, top + 10 + i * 20, p + ': ', mono, '#000000')
            T(d, x + 12 + d.textlength(p + ': ', font=mono) / S, top + 10 + i * 20, v, mono, '#0000FF')
        else:
            T(d, x + 12, top + 10 + i * 20, ln, mono, col)
    if menu_open:                                # the Debug menu, dropped down
        mx = x + 10 + sum(d.textlength(m, font=F(UI, 12)) / S + 16 for m in ['File', 'Edit', 'Shell'])
        R(d, mx - 4, top - 22, mx + d.textlength('Debug', font=F(UI, 12)) / S + 4, top, fill='#CCE8FF')
        T(d, mx, top - 18, 'Debug', F(UI, 12))
        items = ['Go to File/Line', 'Debugger', 'Stack Viewer', 'Auto-open Stack Viewer']
        R(d, mx - 4, top, mx + 190, top + 8 + 24 * len(items), fill='#F9F9F9', outline='#A0A0A0')
        for i, it in enumerate(items):
            if it == 'Debugger':
                R(d, mx - 2, top + 4 + i * 24, mx + 188, top + 26 + i * 24, fill='#91C9F7')
            T(d, mx + 10, top + 8 + i * 24, it, F(UI, 13))


def debug_control(d, x, y, w, h, stack, local, status=''):
    top = window(d, x, y, w, h, 'Debug Control')
    for i, b in enumerate(['Go', 'Step', 'Over', 'Out', 'Quit']):
        R(d, x + 10 + i * 51, top + 10, x + 56 + i * 51, top + 36, fill='#E1E1E1', outline='#ADADAD')
        T(d, x + 33 + i * 51, top + 23, b, F(UI, 13), anchor='mm')
    bx = x + 272
    for b, on in [('Stack', True), ('Source', False), ('Locals', True), ('Globals', False)]:
        R(d, bx, top + 16, bx + 14, top + 30, fill='#FFFFFF', outline='#333333')
        if on:
            d.line([(bx + 3) * S, (top + 23) * S, (bx + 6) * S, (top + 27) * S, (bx + 11) * S, (top + 19) * S],
                   fill='#000000', width=2 * S, joint='curve')
        T(d, bx + 18, top + 14, b, F(UI, 13))
        bx += 18 + d.textlength(b, font=F(UI, 13)) / S + 9
    assert bx <= x + w, 'check boxes do not fit'
    R(d, x + 10, top + 46, x + w - 10, top + 68, fill='#FFFFFF', outline='#ADADAD')
    T(d, x + 16, top + 50, status, F(UI, 12.5), '#333333')
    R(d, x + 10, top + 76, x + w - 10, top + 112, fill='#FFFFFF', outline='#ADADAD')
    if stack:
        R(d, x + 12, top + 82, x + w - 12, top + 104, fill='#3399FF')
        T(d, x + 16, top + 85, stack, F(MONO, 12.5), '#FFFFFF')
    T(d, x + 10, top + 120, 'Locals', F(UIB, 13))
    R(d, x + 10, top + 140, x + w - 10, y + h - 10, fill='#FFFFFF', outline='#ADADAD')
    for i, (k, v, faint) in enumerate(local):
        T(d, x + 18, top + 146 + i * 20, k, F(MONO, 13), '#999999' if faint else '#000000')
        T(d, x + 170, top + 146 + i * 20, v, F(MONO, 13), '#999999' if faint else '#000000')


def editor(d, x, y, w, h, mark_line=None, brk=None, menu_at=None):
    top = window(d, x, y, w, h, 'marks.py - C:/Users/student/marks.py (3.12.7)',
                 menu=['File', 'Edit', 'Format', 'Run', 'Options', 'Window', 'Help'])
    mono = F(MONO, 14)
    for i, ln in enumerate(PROG, 1):
        yy = top + 10 + (i - 1) * 22
        if brk == i:
            R(d, x + 6, yy - 2, x + w - 6, yy + 19, fill=BRK)
        code_line(d, x + 14, yy, ln, mono)
    if menu_at:
        mx, my = x + 260, top + 10 + (menu_at - 1) * 22 + 14
        items = ['Cut', 'Copy', 'Paste', None, 'Set Breakpoint', 'Clear Breakpoint']
        R(d, mx, my, mx + 170, my + 10 + 22 * len(items), fill='#F9F9F9', outline='#A0A0A0')
        for i, it in enumerate(items):
            if it is None:
                d.line([(mx + 8) * S, (my + 16 + i * 22) * S, (mx + 162) * S, (my + 16 + i * 22) * S], fill='#CCCCCC', width=S)
                continue
            if it == 'Set Breakpoint':
                R(d, mx + 2, my + 4 + i * 22, mx + 168, my + 26 + i * 22, fill='#91C9F7')
            T(d, mx + 12, my + 7 + i * 22, it, F(UI, 13))


BANNER = 'Python 3.12.7 (tags/v3.12.7…) on win32'
NAME = [('__name__', "'__main__'", True), ('__file__', "'C:/Users/…/marks.py'", True)]


def stack_line(n):
    return f"> '__main__'.<module>(), line {n}: {PROG[n - 1]}"


def debugger_steps():
    # 1: the menu
    im, d = canvas(1180, 480, '#EAEAEA')
    shell(d, 20, 20, 560, 280, [BANNER, 'Type "help", "copyright", "credits" or "license()" for more information.', '>>> '],
          menu_open=True)
    shell_after = None
    debug_control(d, 620, 20, 540, 440, '', [], '')
    callout(d, 60, 330, 1, 'In the shell: Debug → Debugger', 260)
    callout(d, 660, 400, 2, 'The Debug Control window opens. Tick Locals.', 330)
    save(im, 'c11-col-dbg-1.png')
    # 2: paused before line 1
    im, d = canvas(1180, 480, '#EAEAEA')
    editor(d, 20, 20, 560, 170)
    shell(d, 20, 210, 560, 250, [BANNER, '>>> ', '[DEBUG ON]', '>>> '])
    debug_control(d, 620, 20, 540, 440, stack_line(1), NAME, "> 'marks.py':1: <module>()")
    callout(d, 300, 120, 1, 'F5 in the editor', 170)
    callout(d, 660, 190, 2, 'Paused before line 1: the line that runs next', 340)
    save(im, 'c11-col-dbg-2.png')
    # 3: after line 1
    im, d = canvas(1180, 480, '#EAEAEA')
    editor(d, 20, 20, 560, 170)
    shell(d, 20, 210, 560, 250, [BANNER, '[DEBUG ON]', '>>> ', 'Test 1: 45'])
    debug_control(d, 620, 20, 540, 440, stack_line(2), [('t1', "'45'", False)] + NAME, "> 'marks.py':2: <module>()")
    callout(d, 300, 400, 1, 'Over: line 1 runs; type 45', 230)
    callout(d, 660, 400, 2, "Locals: t1 is '45'", 220)
    save(im, 'c11-col-dbg-3.png')
    # 4: before line 4
    im, d = canvas(1180, 480, '#EAEAEA')
    editor(d, 20, 20, 560, 170)
    shell(d, 20, 210, 560, 250, [BANNER, '[DEBUG ON]', '>>> ', 'Test 1: 45', 'Test 2: 38', 'Test 3: 50'])
    debug_control(d, 620, 20, 540, 440, stack_line(4),
                  [('t1', "'45'", False), ('t2', "'38'", False), ('t3', "'50'", False)] + NAME, "> 'marks.py':4: <module>()")
    callout(d, 660, 400, 1, 'In quotes: strings, not numbers.\n+ will join them: the bug.', 300)
    save(im, 'c11-col-dbg-4.png')
    # 5: a breakpoint
    im, d = canvas(1180, 400, '#EAEAEA')
    editor(d, 20, 20, 700, 360, brk=4, menu_at=4)
    callout(d, 760, 90, 1, 'Right-click line 4:\nSet Breakpoint', 240)
    callout(d, 760, 160, 2, 'The line turns yellow', 240)
    callout(d, 760, 230, 3, 'F5, then Go: the program\nruns and pauses at line 4', 240)
    save(im, 'c11-col-dbg-5.png')


# ------------------------------------------------------------------ VS Code
def chev(d, x, y, opened, col='#CCCCCC'):
    """VS Code's section arrow, drawn (Calibri has no such glyph): down when open, right when closed."""
    if opened:
        pts = [(x, y + 5), (x + 4, y + 9), (x + 8, y + 5)]
    else:
        pts = [(x + 2, y + 3), (x + 6, y + 7), (x + 2, y + 11)]
    d.line([(a * S, b * S) for a, b in pts], fill=col, width=S + 1)


def vscode():
    im, d = canvas(1200, 560, '#EAEAEA')
    x, y, w, h = 20, 20, 1160, 520
    window(d, x, y, w, h, 'marks.py - student - Visual Studio Code', dark=True)
    # activity bar and the Variables panel
    R(d, x + 1, y + 27, x + 46, y + h - 1, fill='#333333')
    for i in range(5):
        R(d, x + 12, y + 45 + i * 46, x + 34, y + 67 + i * 46, outline='#858585', width=1, radius=3)
    R(d, x + 9, y + 45 + 3 * 46 - 3, x + 37, y + 70 + 3 * 46, outline='#FFFFFF', width=1, radius=3)
    R(d, x + 47, y + 27, x + 330, y + h - 1, fill='#252526')
    T(d, x + 60, y + 36, 'RUN AND DEBUG', F(UI, 11.5), '#BBBBBB')
    chev(d, x + 60, y + 62 + 2, True)
    T(d, x + 60 + 13, y + 62, 'VARIABLES', F(UIB, 12), '#CCCCCC')
    chev(d, x + 72, y + 84 + 2, True)
    T(d, x + 72 + 13, y + 84, 'Locals', F(UI, 12.5), '#CCCCCC')
    for i, (k, v) in enumerate([('t1', "'45'"), ('t2', "'38'"), ('t3', "'50'")]):
        T(d, x + 92, y + 106 + i * 22, k + ':', F(MONO, 13), '#9CDCFE')
        T(d, x + 130, y + 106 + i * 22, v, F(MONO, 13), '#CE9178')
    chev(d, x + 72, y + 176 + 2, False)
    T(d, x + 72 + 13, y + 176, 'Globals', F(UI, 12.5), '#CCCCCC')
    chev(d, x + 60, y + 220 + 2, False)
    T(d, x + 60 + 13, y + 220, 'WATCH', F(UIB, 12), '#CCCCCC')
    chev(d, x + 60, y + 246 + 2, False)
    T(d, x + 60 + 13, y + 246, 'CALL STACK', F(UIB, 12), '#CCCCCC')
    chev(d, x + 60, y + 272 + 2, True)
    T(d, x + 60 + 13, y + 272, 'BREAKPOINTS', F(UIB, 12), '#CCCCCC')
    d.ellipse([(x + 74) * S, (y + 297) * S, (x + 84) * S, (y + 307) * S], fill='#E51400')
    T(d, x + 92, y + 294, 'marks.py   4', F(UI, 12.5), '#CCCCCC')
    # the toolbar
    tb_x = x + 560
    R(d, tb_x, y + 34, tb_x + 300, y + 62, fill='#3C3C3C', radius=4)
    for i, (sym, col) in enumerate([('▶', '#75BEFF'), ('↷', '#75BEFF'), ('↓', '#75BEFF'), ('↑', '#75BEFF'), ('⟳', '#89D185'), ('■', '#F48771')]):
        T(d, tb_x + 30 + i * 46, y + 48, sym, F('C:/Windows/Fonts/seguisym.ttf' if Path('C:/Windows/Fonts/seguisym.ttf').exists() else UI, 16), col, anchor='mm')
    # the editor
    ex = x + 331
    R(d, ex, y + 70, x + w - 1, y + 330, fill='#1E1E1E')
    mono = F(MONO, 14)
    kwc = {'print': '#DCDCAA', 'input': '#DCDCAA'}
    for i, ln in enumerate(PROG, 1):
        yy = y + 84 + (i - 1) * 24
        if i == 4:
            R(d, ex + 1, yy - 3, x + w - 2, yy + 20, fill='#4B4B18')
            d.polygon([((ex + 8) * S, (yy + 1) * S), ((ex + 18) * S, (yy + 8) * S), ((ex + 8) * S, (yy + 15) * S)], fill='#FFCC00')
            d.ellipse([(ex + 7) * S, (yy + 3) * S, (ex + 17) * S, (yy + 13) * S], outline='#E51400', width=2 * S)
        T(d, ex + 28, yy, str(i), F(MONO, 13), '#858585')
        pos = ex + 60
        for tok in re.findall(r'"[^"]*"|\w+|\s+|.', ln):
            col = '#CE9178' if tok.startswith('"') else kwc.get(tok, '#9CDCFE' if re.match(r'\w', tok) else '#D4D4D4')
            T(d, pos, yy, tok, mono, col)
            pos += d.textlength(tok, font=mono) / S
    # the terminal
    R(d, ex, y + 331, x + w - 1, y + h - 1, fill='#181818')
    T(d, ex + 14, y + 340, 'TERMINAL', F(UIB, 11.5), '#E7E7E7')
    for i, ln in enumerate(['Test 1: 45', 'Test 2: 38', 'Test 3: 50']):
        T(d, ex + 14, y + 366 + i * 20, ln, F(MONO, 13), '#CCCCCC')
    callout(d, x + 395, y + 450, 1, 'Red dot: a breakpoint (click left of 4)', 300)
    callout(d, x + 735, y + 450, 2, 'Yellow: the paused line', 200)
    callout(d, x + 870, y + 76, 3, 'Continue · Step Over · Step Into\nStep Out · Restart · Stop', 240)
    callout(d, x + 70, y + 460, 4, "Variables: the strings '45', '38', '50'", 230)
    save(im, 'c11-col-vscode-debug.png')


if __name__ == '__main__':
    idle_syntax()
    debugger_steps()
    vscode()
