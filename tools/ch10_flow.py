"""Chapter 10: every flowchart of the online pages, made from its Python program (2 Dec 2026; online plan
ch10-online-plan-v4-1.md, approved "yes to all O-A to O-G"; decision (b): the questions AND the programs of the chapter
text get their flowcharts online).

Chapter 9 drew each flowchart by hand. Chapter 10 has about 40 loop programs, so the flowchart is made FROM the program:
  * the program is read with Python's own `ast` module, statement by statement;
  * input lines -> an input box; assignments -> a process box (two or three in a row share one box); print() -> an
    output box (its sep and end kept); while -> a decision with the arrow back; while True -> the arrow back, no
    decision; for over a range -> its while form, exactly as section 10.6 teaches (the start, the test, the update);
    if / elif / else -> decisions with the branch at the side; break -> to the line that leaves the loop;
    continue -> to the update;
  * the layout: one main column; branches at the side; the arrow back of a loop on its left, the way out on its right.
Then for every item: algo_lib's check() (every box reachable, every decision with Yes and No, the drawing matches the
logic), no crossing arrows, and run(): the flowchart is RUN on every example (walk() below, with print's end) and its
printed text compared with the real program run by a fresh Python.
Used by tools/ch10_player.py ("Watch the loop"), tools/ch10_pages.py (section pages) and tools/ch10_qflow.py (O11)."""
import ast
import copy
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch10-loops'
MD = (CH / 'ch10-loops-v51.md').read_text(encoding='utf-8')   # 26 Dec 2026: book v51; 23 Dec 2026: book v50 (Q25 and Q26 swapped; v9, v8, v7, v4 before)
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch10'
IMG.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(PROJECT / '50-tools'))
from algo_lib import Algo, Edge, Node  # noqa: E402

GAP = 0.3          # between boxes, inches
EPS = 1e-6


def block(label):
    """The code of the chapter's fenced python block whose fence line contains `label`."""
    lines = MD.split('\n')
    for i, ln in enumerate(lines):
        if ln.startswith('```python') and label in ln:
            j = lines.index('```', i + 1)
            return '\n'.join(lines[i + 1:j]) + '\n'
    raise KeyError(label)


def pretty(s):
    return (s.replace(' * ', ' × ').replace('<=', '≤').replace('>=', '≥').replace('!=', '≠')
            .replace(' // ', ' // ').replace("'", '"'))


def wrap(s, n=20):
    """Break a long box text at a space (at most 3 lines)."""
    if len(s) <= n or '\n' in s:
        return s
    words, lines, cur = s.split(' '), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    # 4 Dec (Chapter 12, Q9): a last piece of one or two characters ("+ 1" broken before "1") stays on the line before,
    # if that line is then at most 4 characters over the limit.
    if len(lines) > 1 and len(lines[-1]) <= 2 and len(lines[-2]) + 1 + len(lines[-1]) <= n + 4:
        lines[-2:] = [lines[-2] + ' ' + lines[-1]]
    return '\n'.join(lines)


def size(kind, text):
    ls = text.split('\n')
    m = max(len(x) for x in ls)
    if kind == 'decision':
        return (max(1.05, 0.075 * m + 0.55), max(0.6, 0.24 + 0.17 * len(ls)))
    if kind in ('start', 'stop'):
        return (0.8, 0.34)
    w = max(0.95, 0.07 * m + 0.34) + (0.12 if kind in ('input', 'output') else 0)
    return (w, 0.42 + 0.16 * (len(ls) - 1))


@dataclass
class End:
    src: int
    label: str = ''
    out: str = 'bottom'
    via: list = field(default_factory=list)
    lane: tuple | None = None          # (key, x): leave sideways to a lane at x, then down


@dataclass
class Frag:
    entry: int | None
    ends: list
    top: float
    bottom: float
    xmin: float
    xmax: float
    nums: list = field(default_factory=list)
    edges: list = field(default_factory=list)
    breaks: list = field(default_factory=list)
    conts: list = field(default_factory=list)


class Builder:
    def __init__(self, name, src):
        self.name, self.src = name, src
        self.nodes, self.edges, self.lines, self.kinds, self.extra = [], [], {}, {}, {}
        self.lane_n = 0

    # ------------------------------------------------------------------ nodes and geometry
    def new(self, kind, text, x, ytop, lines=(), **kw):
        w, h = size(kind, text)
        nd = Node(len(self.nodes) + 1, kind, text, (x, ytop - h / 2), size=(w, h), **kw)
        self.nodes.append(nd)
        if lines:
            self.lines[nd.num] = sorted(set(lines))
        return nd

    def node(self, n):
        return self.nodes[n - 1]

    def anchor(self, n, side):
        x = self.node(n)
        cx, cy = x.at
        w, h = x.wh
        k = 0.065 if x.kind in ('input', 'output') else 0
        return {'left': (cx - w / 2 + k, cy), 'right': (cx + w / 2 - k, cy), 'top': (cx, cy + h / 2),
                'bottom': (cx, cy - h / 2)}[side]

    def exit_pt(self, e):
        return e.via[-1] if e.via else self.anchor(e.src, e.out)

    def edge(self, src, dst, label='', out='', into='', via=(), goes_to=None, frag_edges=None):
        ed = Edge(src, dst, label, out=out, into=into, via=[tuple(v) for v in via], goes_to=goes_to)
        self.edges.append(ed)
        to = dst if isinstance(dst, int) else goes_to
        nd = self.node(src)
        if label == 'Yes':
            nd.yes = to
        elif label == 'No':
            nd.no = to
        else:
            nd.next = to
        if frag_edges is not None:
            frag_edges.append(ed)
        return ed

    def box(self, kind, text, x, ytop, lines, **kw):
        nd = self.new(kind, text, x, ytop, lines, **kw)
        w, h = nd.wh
        return Frag(nd.num, [End(nd.num)], ytop, ytop - h, x - w / 2, x + w / 2, [nd.num])

    def shift(self, f, dx, dy):
        for n in f.nums:
            nd = self.node(n)
            nd.at = (nd.at[0] + dx, nd.at[1] + dy)
        for ed in f.edges:
            ed.via = [(a + dx, b + dy) for a, b in ed.via]
            if not isinstance(ed.dst, int):
                ed.dst = (ed.dst[0] + dx, ed.dst[1] + dy)
        for e in f.ends + f.breaks + f.conts:
            e.via = [(a + dx, b + dy) for a, b in e.via]
            if e.lane:
                e.lane = (e.lane[0], e.lane[1] + dx)
        f.top += dy
        f.bottom += dy
        f.xmin += dx
        f.xmax += dx

    # ------------------------------------------------------------------ joining loose ends to the next box
    def connect(self, ends, t, fe):
        tx, ttop = self.anchor(t, 'top')
        J = (tx, ttop + 0.16)
        lanes, singles = {}, []
        for e in ends:
            (lanes.setdefault(e.lane[0], []) if e.lane else singles).append(e)
        main = [e for e in singles if abs(self.exit_pt(e)[0] - tx) < EPS]
        rest = [e for e in singles if e not in main]
        primary = False
        if main:
            e = main.pop(0)
            self.edge(e.src, t, e.label, e.out, 'top', e.via, frag_edges=fe)
            primary = True
        for key, group in lanes.items():
            group.sort(key=lambda e: -self.exit_pt(e)[1])
            lx = group[0].lane[1]
            g = group[0]
            p = self.exit_pt(g)
            via = list(g.via) + ([] if abs(p[0] - lx) < EPS else [(lx, p[1])]) + [(lx, J[1])]
            if primary:
                self.edge(g.src, J, g.label, g.out, '', via, goes_to=t, frag_edges=fe)
            else:
                self.edge(g.src, t, g.label, g.out, 'top', via + [J], frag_edges=fe)
                primary = True
            for e in group[1:]:
                q = self.exit_pt(e)
                self.edge(e.src, (lx, q[1]), e.label, e.out, '', e.via, goes_to=t, frag_edges=fe)
        for e in main + rest:
            p = self.exit_pt(e)
            via = list(e.via) + ([] if abs(p[1] - J[1]) < EPS else [(p[0], J[1])])
            if not primary:
                self.edge(e.src, t, e.label, e.out, 'top', via + [J], frag_edges=fe)
                primary = True
            else:
                self.edge(e.src, J, e.label, e.out, '', via, goes_to=t, frag_edges=fe)

    # ------------------------------------------------------------------ statements
    def simple(self, st):
        """('input', names, kinds, lines) | ('process', text, do, lines) | ('output', text, show, end, lines) | None"""
        if isinstance(st, ast.Assign) and isinstance(st.value, ast.Call):
            c = st.value
            kind = None
            if isinstance(c.func, ast.Name) and c.func.id == 'input':
                kind = 'str'
            elif (isinstance(c.func, ast.Name) and c.func.id in ('int', 'float') and c.args and isinstance(c.args[0], ast.Call)
                  and isinstance(c.args[0].func, ast.Name) and c.args[0].func.id == 'input'):
                kind = c.func.id
            if kind:
                name = st.targets[0].id
                return ('input', [name], {name: kind}, [st.lineno])
        if isinstance(st, (ast.Assign, ast.AugAssign)):
            text = ast.get_source_segment(self.src, st)      # as the author wrote it (unparse adds brackets)
            do = text
            if isinstance(st, ast.AugAssign):
                op = text.split('=')[0].split()[-1]
                tgt = ast.unparse(st.target)
                do = f'{tgt} = {tgt} {op} ({ast.unparse(st.value)})'
            return ('process', pretty(text), do, [st.lineno])
        if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'print':
            c = st.value
            kw = {k.arg: k.value.value for k in c.keywords}
            sep, end = kw.get('sep', ' '), kw.get('end', '\n')
            parts = []
            for a in c.args:
                if isinstance(a, ast.Constant) and isinstance(a.value, str):
                    parts.append(repr(a.value))
                else:
                    parts.append(f'str({ast.unparse(a)})')
            show = f' + {sep!r} + '.join(parts) if parts else "''"
            show = re.sub(r"'([^'\"]*)' \+ '([^'\"]*)'", lambda m: repr(m.group(1) + m.group(2)), show)
            show = re.sub(r"'([^'\"]*)' \+ '([^'\"]*)'", lambda m: repr(m.group(1) + m.group(2)), show)
            if not c.args:
                text = 'Print: end\nthe line' if end == '\n' else 'Print nothing'
            else:
                text = 'Print ' + ', '.join(ast.unparse(a) for a in c.args)
                text = pretty(text)
                if end == '':
                    text += ',\nno new line'
                elif end != '\n':
                    text += f',\nthen "{end}"' if end != ' ' else ',\nthen a space'
            return ('output', wrap(text, 30), show, end, [st.lineno])
        return None

    def seq(self, stmts, x, ytop, tail=None):
        """A list of statements in the main column at x, from ytop down; tail: a node made after them (a for's update)."""
        frags, i = [], 0
        y = ytop
        while i < len(stmts):
            st = stmts[i]
            s = self.simple(st)
            if s and s[0] == 'input':
                names, kinds, lines = list(s[1]), dict(s[2]), list(s[3])
                while i + 1 < len(stmts) and (t := self.simple(stmts[i + 1])) and t[0] == 'input':
                    names += t[1]; kinds.update(t[2]); lines += t[3]; i += 1
                self.kinds.update(kinds)
                f = self.box('input', 'Input ' + ', '.join(names), x, y, lines, reads=names)
            elif s and s[0] == 'process':
                texts, dos, lines = [s[1]], [s[2]], list(s[3])
                while (i + 1 < len(stmts) and len(texts) < 3 and (t := self.simple(stmts[i + 1])) and t[0] == 'process'
                       and '# box' not in self.src.split('\n')[stmts[i + 1].lineno - 1]):   # a book's "# box N" starts a box
                    texts.append(t[1]); dos.append(t[2]); lines += t[3]; i += 1
                f = self.box('process', '\n'.join(texts), x, y, lines, do='\n'.join(dos))
            elif s and s[0] == 'output':
                f = self.box('output', s[1], x, y, s[4], show=s[2])
                self.extra[f.entry] = {'end': s[3]}
            elif isinstance(st, ast.While):
                f = self.loop_while(st, x, y)
            elif isinstance(st, ast.For):
                f = self.loop_for(st, x, y)
            elif isinstance(st, ast.If):
                f = self.chain(st, x, y)
            elif isinstance(st, ast.Break):
                f = Frag(None, [], y, y, x, x, breaks=[('pending', st.lineno)])
            elif isinstance(st, ast.Continue):
                f = Frag(None, [], y, y, x, x, conts=[('pending', st.lineno)])
            elif isinstance(st, ast.Pass):
                i += 1
                continue
            else:
                raise NotImplementedError(ast.dump(st)[:80])
            frags.append(f)
            y = f.bottom - GAP
            i += 1
        if tail is not None:
            frags.append(tail(x, y))
        return self.join(frags, x, ytop)

    def join(self, frags, x, ytop):
        out = Frag(None, [], ytop, ytop, x, x)
        prev_ends = None
        for f in frags:
            if f.entry is None:                     # a bare break / continue: the ends before it jump
                for kind, _ in f.breaks:
                    out.breaks += [self.jumpify(e) for e in (prev_ends or [])]
                for kind, _ in f.conts:
                    out.conts += [self.jumpify(e) for e in (prev_ends or [])]
                prev_ends = []
                continue
            if out.entry is None:
                out.entry = f.entry
            if prev_ends:
                self.connect(prev_ends, f.entry, out.edges)
            prev_ends = f.ends
            out.nums += f.nums
            out.edges += f.edges
            out.breaks += f.breaks
            out.conts += f.conts
            out.bottom = min(out.bottom, f.bottom)
            out.xmin = min(out.xmin, f.xmin)
            out.xmax = max(out.xmax, f.xmax)
        out.ends = prev_ends or []
        return out

    def jumpify(self, e):
        """An end that will jump sideways (break, continue): leave to the right."""
        if e.out == 'bottom' and not e.via:
            p = self.anchor(e.src, 'bottom')
            return End(e.src, e.label, 'bottom', [(p[0], p[1] - 0.14)])
        return End(e.src, e.label, e.out, list(e.via))

    # ------------------------------------------------------------------ loops
    def back(self, ends, target, x, f, x_left):
        """The arrow back: from the body's ends down, left to a lane, up, and into the line above `target`."""
        if not ends:
            return
        ttop = self.anchor(target, 'top')[1]
        yM = ttop + 0.09
        y_back = f.bottom - 0.2
        groups, heads = {}, []
        for e in ends:
            if e.lane:
                groups.setdefault(e.lane[0], []).append(e)
            else:
                p = self.exit_pt(e)
                heads.append((p[0], e, list(e.via)))
        for key, g in groups.items():              # a lane: its topmost end goes down it, the others join it
            g.sort(key=lambda e: -self.exit_pt(e)[1])
            lx = g[0].lane[1]
            p = self.exit_pt(g[0])
            heads.append((lx, g[0], list(g[0].via) + ([] if abs(p[0] - lx) < EPS else [(lx, p[1])])))
            for e in g[1:]:
                q = self.exit_pt(e)
                self.edge(e.src, (lx, q[1]), e.label, e.out, '', e.via, goes_to=target, frag_edges=f.edges)
        heads.sort(key=lambda h: -h[0])
        xd, g, pre = heads[0]
        self.edge(g.src, (x, yM), g.label, g.out, '', pre + [(xd, y_back), (x_left, y_back), (x_left, yM)],
                  goes_to=target, frag_edges=f.edges)
        for xd, e, pre in heads[1:]:
            self.edge(e.src, (xd, y_back), e.label, e.out, '', pre, goes_to=target, frag_edges=f.edges)
        f.bottom = y_back - 0.05
        f.xmin = min(f.xmin, x_left - 0.05)

    def cont_lane(self, conts, f):
        """continue in a while loop: to a lane at the right, then down to the arrow back."""
        if not conts:
            return []
        self.lane_n += 1
        xc = f.xmax + 0.25
        f.xmax = xc + 0.05
        return [End(e.src, e.label, e.out, e.via, (f'C{self.lane_n}', xc)) for e in conts]

    def finish_loop(self, f, head_node, x, xmin_core, extra_ends=()):
        """Breaks of the body become lane ends to the loop's way out on the right."""
        self.lane_n += 1
        key = f'L{self.lane_n}'
        x_r = f.xmax + 0.3
        ends = []
        for e in extra_ends:
            ends.append(End(e.src, e.label, e.out, e.via, (key, x_r)))
        for e in f.breaks:
            ends.append(End(e.src, e.label, 'right' if not e.via else e.out, e.via, (key, x_r)))
        f.breaks = []
        f.ends = ends
        f.xmax = x_r + 0.05
        return f

    def loop_while(self, st, x, ytop):
        forever = isinstance(st.test, ast.Constant) and st.test.value is True
        if forever:
            body = self.seq(st.body, x, ytop)
            f = Frag(body.entry, [], ytop, body.bottom, body.xmin, body.xmax, list(body.nums), list(body.edges),
                     list(body.breaks), [])
            self.node(body.entry).__dict__['head'] = st.lineno
            self.extra.setdefault(body.entry, {})['head'] = st.lineno
            x_left = min(body.xmin, x - 0.6) - 0.25
            self.back(body.ends + self.cont_lane(body.conts, f), body.entry, x, f, x_left)
            return self.finish_loop(f, body.entry, x, body.xmin)
        text = wrap(pretty(ast.unparse(st.test)) + '?', 16)
        D = self.new('decision', text, x, ytop, [st.lineno], test=ast.unparse(st.test))
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        body = self.seq(st.body, x, ytop - hD - GAP)
        f = Frag(D.num, [], ytop, body.bottom, min(body.xmin, x - wD / 2), max(body.xmax, x + wD / 2),
                 [D.num] + body.nums, list(body.edges), list(body.breaks), [])
        self.connect([End(D.num, 'Yes', 'bottom')], body.entry, f.edges)
        x_left = f.xmin - 0.25
        self.back(body.ends + self.cont_lane(body.conts, f), D.num, x, f, x_left)
        return self.finish_loop(f, D.num, x, f.xmin, [End(D.num, 'No', 'right')])

    def loop_for(self, st, x, ytop):
        it = st.iter
        v = st.target.id
        if not (isinstance(it, ast.Call) and getattr(it.func, 'id', '') == 'range'):
            return self.loop_items(st, x, ytop)
        a = [ast.unparse(v) for v in it.args]
        start, stop, step = ('0', a[0], '1') if len(a) == 1 else (a[0], a[1], a[2] if len(a) == 3 else '1')
        neg = step.startswith('-')
        init = self.box('process', f'{v} = {start}', x, ytop, [st.lineno], do=f'{v} = {start}')
        if neg:
            test, shown = f'{v} > {stop}', f'{v} > {stop}?'
        elif stop.endswith(' + 1'):
            test, shown = f'{v} <= {stop[:-4]}', f'{v} ≤ {stop[:-4]}?'
        elif re.fullmatch(r'\d+', stop):
            test, shown = f'{v} <= {int(stop) - 1}', f'{v} ≤ {int(stop) - 1}?'
        else:
            test, shown = f'{v} < {stop}', f'{v} < {stop}?'
        y = init.bottom - GAP
        D = self.new('decision', pretty(shown), x, y, [st.lineno], test=test)
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        upd_text = f'{v} = {v} + {step}' if not neg else f'{v} = {v} − {step[1:]}'
        upd_do = f'{v} = {v} + {step}' if not neg else f'{v} = {v} - {step[1:]}'

        def tail(xx, yy):
            return self.box('process', upd_text, xx, yy, [st.lineno], do=upd_do)

        # the body without its update first, so that continue can reach the update by a lane at its right
        body = self.seq(st.body, x, y - hD - GAP)
        upd = tail(x, body.bottom - GAP - (0.12 if body.conts else 0))
        fe = list(body.edges)
        if body.ends:
            self.connect(body.ends, upd.entry, fe)
        if body.conts:
            self.lane_n += 1
            xc = max(body.xmax, x + wD / 2) + 0.25
            self.connect([End(e.src, e.label, e.out, e.via, (f'C{self.lane_n}', xc)) for e in body.conts], upd.entry, fe)
            body.xmax = xc + 0.05
        f = Frag(init.entry, [], ytop, upd.bottom, min(body.xmin, x - wD / 2, init.xmin), max(body.xmax, x + wD / 2, upd.xmax),
                 init.nums + [D.num] + body.nums + upd.nums, fe, list(body.breaks), [])
        self.connect(init.ends, D.num, f.edges)
        self.connect([End(D.num, 'Yes', 'bottom')], body.entry if body.entry else upd.entry, f.edges)
        x_left = f.xmin - 0.25
        self.back(upd.ends, D.num, x, f, x_left)
        return self.finish_loop(f, D.num, x, f.xmin, [End(D.num, 'No', 'right')])

    def loop_items(self, st, x, ytop):
        """for v in "ABCDE" (or a list): as the for shape of section 10.5: take the items, an item left?, v = the
        next item. The helper names _s and _k are hidden on the page."""
        seq, v = ast.unparse(st.iter), st.target.id
        init = self.box('process', f'Take the items\nof {pretty(seq)}', x, ytop, [st.lineno], do=f'_s = {seq}\n_k = 0')
        D = self.new('decision', 'An item\nleft?', x, init.bottom - GAP, [st.lineno], test='_k < len(_s)')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        nxt = self.box('process', f'{v} = the\nnext item', x, D.at[1] - hD / 2 - GAP, [st.lineno], do=f'{v} = _s[_k]\n_k = _k + 1')
        body = self.seq(st.body, x, nxt.bottom - GAP)
        # 20 Dec 2026 (book v7, Q25): continue goes back to "An item left?", by a lane as in a while loop
        f = Frag(init.entry, [], ytop, body.bottom, min(body.xmin, x - wD / 2, init.xmin, nxt.xmin),
                 max(body.xmax, x + wD / 2, init.xmax, nxt.xmax), init.nums + [D.num] + nxt.nums + body.nums,
                 list(body.edges), list(body.breaks), [])
        self.connect(init.ends, D.num, f.edges)
        self.connect([End(D.num, 'Yes', 'bottom')], nxt.entry, f.edges)
        self.connect(nxt.ends, body.entry, f.edges)
        self.back(body.ends + self.cont_lane(body.conts, f), D.num, x, f, f.xmin - 0.25)
        return self.finish_loop(f, D.num, x, f.xmin, [End(D.num, 'No', 'right')])

    # ------------------------------------------------------------------ if / elif / else
    def chain(self, st, x, ytop):
        conds, node = [], st
        while True:
            conds.append((node.test, node.body, node.lineno))
            if len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If):
                node = node.orelse[0]
                continue
            orelse = node.orelse
            break
        texts = [wrap(pretty(ast.unparse(t)) + '?', 16) for t, _, _ in conds]
        wmax = max(size('decision', t)[0] for t in texts)
        xs_min = x + wmax / 2 + 0.35
        f = Frag(None, [], ytop, ytop, x - wmax / 2, x + wmax / 2)
        y = ytop
        prevD = None
        branch_ends = []
        for (test, body, ln), text in zip(conds, texts):
            D = self.new('decision', text, x, y, [ln], test=ast.unparse(test))
            f.nums.append(D.num)
            if f.entry is None:
                f.entry = D.num
            if prevD:
                self.edge(prevD, D.num, 'No', 'bottom', 'top', frag_edges=f.edges)
            wD, hD = D.wh
            yD = D.at[1]
            only = [s for s in body if not isinstance(s, ast.Pass)]
            if len(only) == 1 and isinstance(only[0], ast.Break):
                f.breaks.append(End(D.num, 'Yes', 'right'))
                y = yD - hD / 2 - GAP
            elif len(only) == 1 and isinstance(only[0], ast.Continue):
                f.conts.append(End(D.num, 'Yes', 'right'))
                y = yD - hD / 2 - GAP
            else:
                bf = self.seq(body, 0, 0)
                ex = self.node(bf.entry).at[0]
                self.shift(bf, xs_min - bf.xmin, (yD - 0.22) - bf.top)
                ex = self.node(bf.entry).at[0]
                self.edge(D.num, bf.entry, 'Yes', 'right', 'top', [(ex, yD)], frag_edges=f.edges)
                f.nums += bf.nums
                f.edges += bf.edges
                f.breaks += bf.breaks
                f.conts += bf.conts
                branch_ends.append(bf.ends)
                f.xmin = min(f.xmin, bf.xmin)
                f.xmax = max(f.xmax, bf.xmax)
                y = min(yD - hD / 2, bf.bottom) - GAP
                f.bottom = min(f.bottom, bf.bottom)
            f.bottom = min(f.bottom, yD - hD / 2)
            prevD = D.num
        ef = None
        if orelse:
            ef = self.seq(orelse, x, y)
            self.connect([End(prevD, 'No', 'bottom')], ef.entry, f.edges) if ef.entry else None
            f.nums += ef.nums
            f.edges += ef.edges
            f.breaks += ef.breaks
            f.conts += ef.conts
            f.bottom = min(f.bottom, ef.bottom)
            f.xmin = min(f.xmin, ef.xmin)
        self.lane_n += 1
        key = f'B{self.lane_n}'
        x_rr = max(f.xmax, ef.xmax if ef else f.xmax) + 0.25
        lane_ends = []
        last = len(branch_ends) - 1
        for bi, ends in enumerate(branch_ends):
            for e in ends:
                p = self.exit_pt(e)
                # the lowest branch drops straight down when nothing below it reaches its column
                if bi == last and (ef is None or ef.xmax < p[0] - 0.6):
                    lane_ends.append(End(e.src, e.label, e.out, list(e.via)))
                    continue
                via = list(e.via)
                if e.out == 'bottom' and not e.via:
                    via = [(p[0], p[1] - 0.14)]
                lane_ends.append(End(e.src, e.label, e.out, via, (key, x_rr)))
        f.xmax = max(f.xmax, ef.xmax if ef else f.xmax)
        if any(e.lane for e in lane_ends):
            f.xmax = x_rr + 0.05
        if ef is not None:
            f.ends = ef.ends + lane_ends
            if ef.entry is None:            # else: break
                f.breaks += [End(prevD, 'No', 'bottom', [(x, self.anchor(prevD, 'bottom')[1] - 0.14)])]
                f.ends = lane_ends
        else:
            f.ends = [End(prevD, 'No', 'bottom')] + lane_ends
        return f

    # ------------------------------------------------------------------ the whole program
    def build(self):
        tree = ast.parse(self.src)
        S = self.new('start', 'Start', 0.0, 0.0)
        body = self.seq(tree.body, 0.0, -0.34 - GAP)
        assert not body.breaks and not body.conts
        self.connect([End(S.num)], body.entry, [])
        T = self.new('stop', 'Stop', 0.0, body.bottom - GAP)
        self.connect(body.ends, T.num, [])
        for n, d in self.extra.items():
            for k, v in d.items():
                setattr(self.node(n), k, v)
        for ed in self.edges:                              # tidy: no repeated points
            pts = []
            for p in ed.via:
                if not pts or abs(pts[-1][0] - p[0]) > EPS or abs(pts[-1][1] - p[1]) > EPS:
                    pts.append(p)
            ed.via = pts
        al = Algo(name=self.name, title=self.name, nodes=self.nodes, edges=self.edges, tests=[])
        al.check()
        cr = al.crossings()
        hops = {k for k, ed in enumerate(self.edges) if ed.hop}
        cr = [c for c in cr if c[0] not in hops and c[1] not in hops]
        if cr:                                             # a break that must cross a branch lane: drawn with a hop
            for a, b, _ in cr:
                for k in (a, b):
                    if self.edges[k].goes_to is not None and self.edges[k].out == 'right':
                        self.edges[k].hop = True
            cr = [c for c in al.crossings() if not (self.edges[c[0]].hop or self.edges[c[1]].hop)]
        assert not cr, (self.name, cr)
        return al


# ------------------------------------------------------------------ running a flowchart as the page does
def conv(kind, s):
    return int(s) if kind == 'int' else float(s) if kind == 'float' else s


def walk(al, values, limit=3000, kinds=None):
    """Box by box: rows [(box, what)], printed text, error or None. Typed values (strings) are converted when they
    are read, as int(input()) converts them."""
    stream, env, text, rows = list(values), {}, '', []
    n = 1
    for _ in range(limit):
        x = al.node(n)
        nxt = x.next
        try:
            if x.kind == 'stop':
                rows.append((x.num, 'end'))
                return rows, text, None
            if x.kind == 'input':
                for v in x.reads:
                    env[v] = conv((kinds or {}).get(v, 'str'), stream.pop(0))
            elif x.kind == 'process':
                exec(x.do, {}, env)
            elif x.kind == 'output':
                text += str(eval(x.show, {}, env)) + getattr(x, 'end', '\n')
            elif x.kind == 'decision':
                nxt = x.yes if bool(eval(x.test, {}, env)) else x.no
        except Exception as e:  # noqa: BLE001
            return rows, text, f'{type(e).__name__}: {e}'
        rows.append((x.num, ''))
        n = nxt
    return rows, text, 'too many steps'


# ------------------------------------------------------------------ the items
@dataclass
class Item:
    key: str
    title: str
    program: str
    examples: list                   # lists of typed inputs (strings); the first is the page's example
    where: str
    hint: str = ''
    section: str = ''                # '10.2' … '10.9', or 'Q' for a question
    path: list | None = None
    algo: Algo | None = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)

    def names(self):
        return [v for x in self.algo.nodes if x.kind == 'input' for v in x.reads]



def run_py(item, typed):
    src = re.sub(r'input\("[^"]*"\)', 'input()', item.program)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], input=''.join(s + '\n' for s in typed),
                       capture_output=True, text=True, encoding='utf-8', timeout=20)
    assert r.returncode == 0, (item.key, typed, r.stderr)
    return r.stdout


ITEMS = {}


def add(key, title, program, examples, where, section, hint=''):
    assert key not in ITEMS, key
    b = Builder('c10-web-' + key, program)
    al = b.build()
    it = Item(key, title, program, examples, where, hint, section, examples[0], al, b.lines, b.kinds)
    ITEMS[key] = it
    return it


def chapter_items():
    add('oneloop', 'One loop: the same four lines (10.1)', block('label=One loop: the same four lines}'), [[]], 'section 10.1', '10.1',
        'note goes 1, 2, 3, 4: four iterations, then the test is false.')
    add('withwhile', 'With while (10.2): Hello three times', block('label=With while}'), [[]], 'section 10.2', '10.2',
        'Compare the book\'s Figure 10.2: the only difference from the if is the arrow back.')
    add('squares', 'Squares (10.2): a while loop and its trace table', block('label=Squares}'), [[]], 'section 10.2', '10.2',
        'Watch n: the test n <= 4 is asked five times, true four times.')
    add('day', "day.py (10.2): the store's day", block('label=day.py}'), [['450', '1200', '799.5', '0'], ['0'], ['100', '0']],
        'section 10.2', '10.2', 'Type 0 first: the body never runs, and the if stops the division by 0.')
    add('factorial', 'factorial.py (10.3): a product', block('label=factorial.py}'), [['5'], ['-3'], ['0'], ['1'], ['10']],
        'section 10.3', '10.3', 'fact starts at 1: try n = 0, and -3, which the if refuses.')
    add('series', 'series.py (10.3): 1 + x + x² + … + xⁿ', block('label=series.py}'), [['2', '4'], ['3', '2'], ['5', '0'], ['1', '5']],
        'section 10.3', '10.3', 'Each term is the one before it times x.')
    add('extremes', 'extremes.py (10.3): the largest so far', block('label=extremes.py}'),
        [['4', '450', '1200', '799.5', '250'], ['1', '300'], ['3', '500', '500', '500'], ['3', '-5', '-2', '-9']],
        'section 10.3', '10.3', 'big and small start at the first bill, not at 0.')
    add('rw-while', 'while, rewritten with for (10.6): 1, 3, 5, 7, 9', block('label=while}'), [[]], 'section 10.6', '10.6',
        'Its for form, range(1, 10, 2), has this same flowchart.')
    add('rw-for', 'for, rewritten with while (10.6): 10, 7, 4, 1', block('label=for}'), [[]], 'section 10.6', '10.6',
        'A negative step: the test is k > 0.')
    add('count', 'count.py (10.5): a for loop', block('label=count.py}'), [['3'], ['0'], ['1']], 'section 10.5', '10.5',
        'Drawn in its while form: i = 1, the test i ≤ n, the update i = i + 1 (section 10.6).')
    add('receipt', 'receipt.py (10.5): a receipt', block('label=receipt.py}'), [['3', '499', '1299.5', '250'], ['0'], ['1', '99']],
        'section 10.5', '10.5', 'The number of items is read first, so the number of iterations is known: a for loop.')
    add('break', 'break (10.7)', block('label=break}'), [[]], 'section 10.7', '10.7', 'At 4 the loop is left at once.')
    add('continue', 'continue (10.7)', block('label=continue}'), [[]], 'section 10.7', '10.7',
        'At 3 the rest of the body is skipped; the loop goes on with the next value.')
    add('middle', 'The test in the middle (10.7)', block('label=Middle test}'), [['450', '1200', '0'], ['0']], 'section 10.7', '10.7',
        'while True: no test at the top; the break in the middle is the only way out.')
    add('last', 'The test last (10.7)', block('label=Test last}'), [['0', '14', '3'], ['5']], 'section 10.7', '10.7',
        'The body always runs once; the test comes at its end.')
    add('calculator', 'calculator.py (10.7): the menu comes back', block('label=calculator.py}'),
        [['1', '12', '5', '7', '5'], ['3', '4', '6', '4', '9', '0', '5'], ['5']], 'section 10.7', '10.7',
        'The menu is printed again after every choice until 5 is typed.')
    add('twoloops', 'Two loops (10.8): a nested loop', block('label=Two loops}'), [[]], 'section 10.8', '10.8',
        'The inner loop starts again from 0 for every value of the outer loop.')
    add('pattern1', 'Pattern 1 (10.8)', block('label=Pattern 1}'), [[]], 'section 10.8', '10.8',
        'The inner loop prints the stars of one row; print() ends the row.')
    add('pattern2', 'Pattern 2 (10.8)', block('label=Pattern 2}'), [[]], 'section 10.8', '10.8', '')
    add('pattern3', 'Pattern 3 (10.8)', block('label=Pattern 3}'), [[]], 'section 10.8', '10.8', '')
    add('pyramid', 'pyramid.py (10.8): a pattern with spaces', block('label=pyramid.py}'), [[]], 'section 10.8', '10.8',
        'Row r: n − r spaces, then 2r − 1 stars, both made by a string repeated.')
    add('series2', 'series2.py (10.9): three more series', block('label=series2.py}'), [['2', '4'], ['1', '1']], 'section 10.9, Program 1', '10.9', '')
    add('fibonacci', 'fibonacci.py (10.9): Fibonacci terms', block('label=fibonacci.py}'), [['10'], ['1'], ['2']],
        'section 10.9, Program 2', '10.9', 'a and b move one step along the series at every iteration.')
    add('prime', 'prime.py (10.9): prime or composite', block('label=prime.py}'), [['91'], ['97'], ['2'], ['1'], ['0'], ['4']],
        'section 10.9, Program 3', '10.9', 'The break leaves the loop at the first divisor.')
    add('digits', 'digits.py (10.9): the digits of a number', block('label=digits.py}'), [['4721'], ['12321'], ['7']],
        'section 10.9, Program 4', '10.9', 'n % 10 is the last digit; n // 10 drops it.')
    add('armstrong', 'armstrong.py (10.9): an Armstrong number', block('label=armstrong.py}'), [['371'], ['370'], ['153']],
        'section 10.9, Program 5', '10.9', '')
    add('perfect', 'perfect.py (10.9): a perfect number', block('label=perfect.py}'), [['28'], ['12'], ['6']],
        'section 10.9, Program 5', '10.9', '')
    add('gcd', 'gcd.py (10.9): the GCD and the LCM', block('label=gcd.py}'), [['30', '21'], ['12', '18'], ['7', '5'],
        ['21', '30']], 'section 10.9, Program 6', '10.9',
        "Euclid's method: the pair (x, y) becomes (y, x % y) until y is 0; the last x is the GCD.")


def question_items():
    add('q-ec-sum', 'Exam Corner: the sum 1 + 1/2 + … + 1/n', block('{lines predict side input=4}\nn = int(input("n: "))'[:28]) if False else
        'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + 1 / i\nprint("Sum:", total)\n',
        [['4'], ['1']], 'Exam Corner', 'Q', 'The range is range(1, n + 1): n terms.')
    add('q-ec-table', 'Exam Corner: a multiplication table',
        'n = int(input("Table of: "))\nfor i in range(1, 11):\n    print(n, "x", i, "=", n * i)\n', [['7']], 'Exam Corner', 'Q', '')
    add('q-ec-rewrite', 'Exam Corner: rewritten with for (20, 15, 10, 5)', 'for x in range(20, 0, -5):\n    print(x)\n', [[]],
        'Exam Corner', 'Q', 'A negative step: the test is x > 0.')
    add('q1', 'Q1: range(20, 30, 4)', 'for i in range(20, 30, 4):\n    print(i)\n', [[]], 'Q1', 'Q', '32 would be past the stop.')
    add('q2', 'Q2: k = k * 3 while k < 50', 'k = 1\nwhile k < 50:\n    k = k * 3\n', [[]], 'Q2', 'Q', 'Count the Yes answers of the test.')
    add('q5', 'Q5: rewritten with while (3, 7, 11, 15)', 'i = 3\nwhile i < 16:\n    print(i)\n    i = i + 4\n', [[]], 'Q5', 'Q', '')
    add('q6', 'Q6: predict the output', block('{lines norun}\nfor i in range(1, 4)'[:13]) if False else
        'for i in range(1, 4):\n    for j in range(i):\n        print(i, end="")\n    print()\n', [[]], 'Q6', 'Q', '')
    add('q7', 'Q7: the corrected program', 'n = 5\nwhile n > 0:\n    print(n)\n    n = n - 1\n', [[]], 'Q7', 'Q', '')
    add('q8', 'Q8: the pattern 1 / 1 2 / 1 2 3', 'n = int(input("Rows: "))\nfor r in range(1, n + 1):\n    for c in range(1, r + 1):\n'
        '        print(c, end=" ")\n    print()\n', [['4'], ['1']], 'Q8', 'Q', '')
    add('q10', 'Q10: the factors of a number', block('{lines predict side input=36}'), [['36'], ['7'], ['1']], 'Q10', 'Q', '')
    add('q11', 'Q11: even and odd until a negative number', block('{lines predict side input=4|7|10|0|-1}'),
        [['4', '7', '10', '0', '-1'], ['-3']], 'Q11', 'Q', 'The negative number is read but not counted: the break comes first.')
    add('q12', 'Q12: 1, 4, 9, 16, … and their sum', block('{lines predict side input=5}\nn = int(input("Terms'[:30]) if False else
        'n = int(input("Terms: "))\ntotal = 0\nfor i in range(1, n + 1):\n    print(i * i, end=" ")\n    total = total + i * i\n'
        'print()\nprint("Sum:", total)\n', [['5'], ['1']], 'Q12', 'Q', '')
    add('q14', 'Q14: the four elements of a while loop', block('label=Four elements}'), [[]], 'Q14', 'Q',
        'Initial value, test, body, update: one box each.')
    add('q15', 'Q15: while x > 10, x = x - 3', 'x = 20\nwhile x > 10:\n    print(x)\n    x = x - 3\n', [[]], 'Q15', 'Q', '')
    add('q16', 'Q16: a nested loop with break', 'for i in range(1, 4):\n    for j in range(1, 4):\n        if j == i:\n'
        '            break\n        print(i, j)\n', [[]], 'Q16', 'Q', 'The break leaves the inner loop only.')
    add('q17', 'Q17: continue and break in one loop', 'n = 0\nwhile n < 8:\n    n = n + 1\n    if n % 3 == 0:\n        continue\n'
        '    if n == 7:\n        break\n    print(n)\n', [[]], 'Q17', 'Q', '')
    add('q18', 'Q18: how many digits (1 for 0)', block('label=digitcount.py}'), [['4721'], ['0'], ['7']], 'Q18', 'Q',
        'For 0 the loop runs 0 times; the if after it gives 1.')
    add('q19', 'Q19: squares until 0 is typed', 'x = int(input("x: "))\nwhile x != 0:\n    print(x * x)\n    x = int(input("x: "))\n',
        [['3', '5', '0'], ['0']], 'Q19', 'Q', 'The number of iterations depends on what is typed: no for over a range.')
    add('q20a', 'Q20 (a): rewritten with while (15, 11, 7, 3)', 'i = 15\nwhile i > 0:\n    print(i)\n    i = i - 4\n', [[]], 'Q20', 'Q', '')
    add('q20b', 'Q20 (b): rewritten with while, with continue', 'n = 0\nwhile n < 7:\n    n = n + 1\n    if n % 2 == 0:\n'
        '        continue\n    print(n)\n', [[]], 'Q20', 'Q', 'The update comes first, so continue cannot skip it.')
    add('q21', 'Q21: 1, 4, 7, 10, … and their sum', 'n = int(input("Terms: "))\nterm = 1\ntotal = 0\nfor i in range(n):\n'
        '    print(term, end=" ")\n    total = total + term\n    term = term + 3\nprint()\nprint("Sum:", total)\n',
        [['5'], ['1'], ['0']], 'Q21', 'Q', '')
    add('q22', 'Q22: 0, 1, 2, 3, 6, 11, 20, …', 'n = int(input("Terms: "))\na, b, c = 0, 1, 2\nfor i in range(n):\n'
        '    print(a, end=" ")\n    a, b, c = b, c, a + b + c\nprint()\n', [['8'], ['3']], 'Q22', 'Q', '')
    add('q23', 'Q23: −5, 10, −15, 20, …', 'n = int(input("Terms: "))\nsign = -1\nfor i in range(1, n + 1):\n'
        '    print(sign * 5 * i, end=" ")\n    sign = -sign\nprint()\n', [['6'], ['1']], 'Q23', 'Q', '')
    add('q24', 'Q24: the sum 1 + 1/8 + 1/27 + … + 1/n³', 'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n'
        '    total = total + 1 / i ** 3\nprint("Sum:", total)\n', [['3'], ['1'], ['2']], 'Q24', 'Q', '')
    add('q25', 'Q25: the pattern 1 / 2 1 2 / 3 2 1 2 3', 'n = int(input("Rows: "))\nfor r in range(1, n + 1):\n'
        '    for c in range(r, 0, -1):\n        print(c, end=" ")\n    for c in range(2, r + 1):\n        print(c, end=" ")\n'
        '    print()\n', [['4'], ['1']], 'Q25', 'Q', 'Two inner loops, one after the other.')
    add('q26', 'Q26: the pattern A / BC / CDE / DEFG', 'n = int(input("Rows: "))\nfor r in range(1, n + 1):\n    i = 0\n'
        '    for ch in "ABCDEFGHIJKL":\n        i = i + 1\n        if i < r:\n            continue\n        if i >= 2 * r:\n'
        '            break\n        print(ch, end="")\n    print()\n', [['4'], ['1']], 'Q26', 'Q', '')
    add('q27', 'Q27: the primes between two numbers', 'a = int(input("From: "))\nb = int(input("To: "))\nfor n in range(a, b + 1):\n'
        '    d = 2\n    while d * d <= n:\n        if n % d == 0:\n            break\n        d = d + 1\n'
        '    if d * d > n and n > 1:\n        print(n, end=" ")\n', [['10', '30'], ['1', '10'], ['24', '28']], 'Q27', 'Q',
        'prime.py inside a for: the break leaves only the inner while.')
    add('q28', 'Q28: a diamond of stars', 'n = int(input("n: "))\nfor k in range(1, 2 * n):\n    if k <= n:\n        r = k\n'
        '    else:\n        r = 2 * n - k\n    print(" " * (n - r) + "*" * (2 * r - 1))\n', [['3'], ['1']], 'Q28', 'Q', '')
    add('q29', 'Q29: a hollow diamond', 'n = int(input("n: "))\nfor k in range(1, 2 * n):\n    if k <= n:\n        r = k\n'
        '    else:\n        r = 2 * n - k\n    left = " " * (n - r) + "*"\n    if r == 1:\n        print(left)\n    else:\n'
        '        print(left + " " * (2 * r - 3) + "*")\n', [['3'], ['2']], 'Q29', 'Q', '')
    add('q30', 'Q30: the sum of the first n natural numbers', 'n = int(input("n: "))\ntotal = 0\ni = 1\nwhile i <= n:\n'
        '    total = total + i\n    i = i + 1\nprint("Sum:", total)\n', [['5'], ['1'], ['0']], 'Q30', 'Q', '')
    add('cy-x10', 'Check yourself 10.2 (1): while x > 10 with x = 3', 'x = 3\nwhile x > 10:\n    x = x - 1\nprint("x:", x)\n', [[]],
        'Check yourself, section 10.2', 'Q', 'The test is false at the start: the body runs 0 times.')
    add('cy-sum100', 'Check yourself 10.3 (1): the sum 1 to 100', 'total = 0\nfor i in range(1, 101):\n    total = total + i\n'
        'print(total)\n', [[]], 'Check yourself, section 10.3', 'Q', '5050 = 100 × 101 ÷ 2.')
    add('cy-range', 'Check yourself 10.5 (1): range(3, 18, 4)', 'for k in range(3, 18, 4):\n    print(k)\n', [[]],
        'Check yourself, section 10.5', 'Q', '')
    add('cy-rewrite', 'Check yourself 10.6 (1): 5 down to 1 with for', 'for n in range(5, 0, -1):\n    print(n)\n', [[]],
        'Check yourself, section 10.6', 'Q', '')
    add('cy-continue', 'Check yourself 10.7 (1): continue at 3', 'for n in range(1, 6):\n    if n == 3:\n        continue\n    print(n)\n',
        [[]], 'Check yourself, section 10.7', 'Q', '')
    add('cy-nested', 'Check yourself 10.8 (1): how many times print() runs', 'for i in range(4):\n    for j in range(3):\n        print(i * j)\n',
        [[]], 'Check yourself, section 10.8', 'Q', '4 × 3 = 12 times.')
    add('cy-count0', 'Check yourself 10.9 (1): a digit counter given 0',
        'm = int(input("m: "))\ncount = 0\nwhile m > 0:\n    count = count + 1\n    m = m // 10\nprint("Digits:", count)\n',
        [['0'], ['4721']], 'Check yourself, section 10.9', 'Q', 'For 0 the loop runs 0 times: the answer 0 is wrong.')


MORE = {
    'm-safety': ('The forgotten update, with a safety limit', '10.3', [[]],
                 'i = 1\nsafety = 0\nwhile i <= 5 and safety < 10:\n    print(i, end=" ")\n    safety = safety + 1\nprint()\n'
                 'print("Stopped by the safety limit:", safety == 10)\n',
                 'i never changes, so i <= 5 stays true; only the safety counter ends the loop.'),
    'm-valid': ('Ask again until the input is possible', '10.3', [['130', '-4', '87'], ['55']],
                'marks = int(input("Marks (0-100): "))\nwhile marks < 0 or marks > 100:\n    print("Not possible, type again")\n'
                '    marks = int(input("Marks (0-100): "))\nprint("Marks accepted:", marks)\n',
                'A good input at once: the body runs 0 times.'),
    'm-evenodd': ('The sums of the even and of the odd numbers up to n', '10.3', [['10'], ['1'], ['0']],
                  'n = int(input("n: "))\neven_sum = 0\nodd_sum = 0\nfor i in range(1, n + 1):\n    if i % 2 == 0:\n'
                  '        even_sum = even_sum + i\n    else:\n        odd_sum = odd_sum + i\nprint("Even:", even_sum, "Odd:", odd_sum)\n',
                  'Two accumulators; exactly one of them grows at each iteration.'),
    'm-second': ('The largest and the second largest', '10.3', [['5', '450', '1200', '799.5', '250', '999'], ['2', '7', '7'], ['3', '-1', '-8', '-3']],
                 'n = int(input("How many (2 or more): "))\na = float(input("Number: "))\nb = float(input("Number: "))\n'
                 'if a > b:\n    big, second = a, b\nelse:\n    big, second = b, a\ni = 2\nwhile i < n:\n'
                 '    x = float(input("Number: "))\n    if x > big:\n        second = big\n        big = x\n'
                 '    elif x > second:\n        second = x\n    i = i + 1\nprint("Largest:", big, "Second:", second)\n',
                 'A new largest pushes the old largest down to second place.'),
    'm-fizzbuzz': ('FizzBuzz', '10.9', [[]],
                   'for n in range(1, 16):\n    if n % 15 == 0:\n        print("FizzBuzz")\n    elif n % 3 == 0:\n        print("Fizz")\n'
                   '    elif n % 5 == 0:\n        print("Buzz")\n    else:\n        print(n)\n',
                   'n % 15 must come first: 15 is also divisible by 3.'),
    'm-handshakes': ('Handshakes: everyone shakes hands with everyone once', '10.9', [['4'], ['2'], ['1']],
                     'n = int(input("People: "))\ncount = 0\nfor a in range(1, n + 1):\n    for b in range(a + 1, n + 1):\n'
                     '        count = count + 1\nprint("Handshakes:", count)\n',
                     'The inner loop starts at a + 1, so no pair is counted twice.'),
    'm-buy8': ('Buy 8, get 1 free', '10.9', [['20', '499'], ['8', '100'], ['9', '100']],
               'items = int(input("Items: "))\nprice = float(input("Price of one: "))\nfree = 0\ncount = 0\n'
               'for i in range(1, items + 1):\n    count = count + 1\n    if count == 9:\n        free = free + 1\n'
               '        count = 0\nprint("Free items:", free)\nprint("To pay:", (items - free) * price)\n',
               'Every ninth item is free: count goes back to 0 after it.'),
    'm-fracsum': ('The sum 1/2 + 2/3 + … + n/(n + 1)', '10.9', [['3'], ['1']],
                  'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + i / (i + 1)\nprint("Sum:", total)\n', ''),
    'm-mult35': ('The sum of the multiples of 3 or 5 up to n', '10.9', [['20'], ['5']],
                 'n = int(input("Up to: "))\ntotal = 0\nfor i in range(1, n + 1):\n    if i % 3 == 0 or i % 5 == 0:\n'
                 '        total = total + i\nprint("Sum:", total)\n', '15 is a multiple of both: or counts it once.'),
    'm-hailstone': ('Challenge: The hailstone sequence', '10.9', [['6'], ['27'], ['1']],
                    'n = int(input("Start: "))\nsteps = 0\nwhile n != 1:\n    print(n, end=" ")\n    if n % 2 == 0:\n'
                    '        n = n // 2\n    else:\n        n = 3 * n + 1\n    steps = steps + 1\nprint(n)\nprint("Steps:", steps)\n',
                    'Nobody has proved that every start reaches 1: try 27.'),
}


def more_items():
    for key, (title, sec, examples, src, hint) in MORE.items():
        add(key, title if title.startswith('Challenge') else f'Program: {title}', src, examples, f'online page for {sec}', sec, hint).more = True


def build():
    if not ITEMS:
        chapter_items()
        question_items()
        more_items()
    return ITEMS


def verify(item):
    n = 0
    plines = item.program.split('\n')
    for x in item.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        assert x.num in item.lines, (item.key, 'box without a line', x.num)
        if x.kind == 'decision':
            ln = ' '.join(plines[i - 1] for i in item.lines[x.num])
            assert ('while' in ln or 'for' in ln or x.test in ln), (item.key, x.num, x.test, ln)
        n += 1
    for k, ln in enumerate(plines, 1):            # the book's "# box N" comments name the right box
        m = re.search(r'# box (\d+)', ln)
        if m:
            assert k in item.lines.get(int(m.group(1)), []), (item.key, 'line', k, 'is not box', m.group(1))
            n += 1
    for typed in item.examples:
        rows, text, err = walk(item.algo, typed, kinds=item.kinds)
        assert err is None, (item.key, typed, err)
        want = run_py(item, typed)
        assert text == want, (item.key, typed, text, want)
        n += 1
    return n


def draw(item, path=False):
    a = copy.copy(item.algo)
    a.name = 'c10-web-' + item.key + ('-path' if path else '')
    steps = None
    if path:
        rows, _, _ = walk(item.algo, item.path, kinds=item.kinds)
        steps = [b for b, _ in rows]
    p, wd, ht = a.draw(IMG, path=steps)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return a, p


if __name__ == '__main__':
    total = 0
    for it in build().values():
        total += verify(it)
    print(len(ITEMS), 'flowcharts;', total, 'checks')
