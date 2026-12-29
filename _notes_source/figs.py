"""Small drawing helpers. Every function returns TikZ / LaTeX code as a string.

Colours always mean the same thing (see cmpe455.sty):
orange = what we do now, blue = older values we read, green = right / answer, red = attacker or wrong,
magenta = names, violet = not in the lecture notes.
"""
import re


def pic(body, opts=""):
    # never wider than the place it stands in
    return "\\begin{adjustbox}{max width=\\linewidth}\\begin{tikzpicture}[" + opts + "]\n" + body + "\\end{tikzpicture}\\end{adjustbox}"


def tt(s):
    """typewriter letters inside or outside of maths"""
    return "\\texttt{" + str(s).replace("_", "\\_").replace("#", "\\#").replace("&", "\\&") + "}"


def hx(v, n=2):
    """a byte as {2A}"""
    return f"\\hex{{{v:0{n}X}}}"


def steps(cols, items):
    """items = [(title, body)] or [(title, body, options)]; the option "raster multicolumn=2" makes a panel two columns wide"""
    return f"\\begin{{steps}}{{{cols}}}\n" + "".join(f"\\step{'[' + o[0] + ']' if o else ''}{{{t}}}{{{b}}}\n" for t, b, *o in items) + "\\end{steps}\n"


def tab(rows, cols, head=True, size="\\footnotesize", stretch=1.2, rules=True, lines=(), sep=None):
    """a plain table; rows = lists of cell texts; lines = row numbers that get a thin line above; sep = space beside the columns"""
    out = [f"{{{size}{f'\\setlength{{\\tabcolsep}}{{{sep}}}' if sep else ''}\\renewcommand{{\\arraystretch}}{{{stretch}}}\\begin{{tabular}}{{@{{}}{cols}@{{}}}}"]
    if rules:
        out.append("\\toprule\n")
    for i, r in enumerate(rows):
        if i in lines:
            out.append("\\midrule\n")
        out.append(" & ".join(f"\\textbf{{{c}}}" if head and i == 0 and c else str(c) for c in r) + "\\\\\n")
        if head and i == 0:
            out.append("\\midrule\n")
    out.append("\\bottomrule\n" if rules else "")
    return "".join(out) + "\\end{tabular}}"


# ---------------------------------------------------------------------- tables made of boxes
class Grid:
    """A table drawn cell by cell, so single cells can be coloured and joined by arrows."""

    def __init__(self, cw=0.8, ch=0.5, font="\\footnotesize"):
        self.cw, self.ch, self.font, self.b, self.after = cw, ch, font, [], []

    def xy(self, r, c, dx=0.0, dy=0.0):
        return f"({(c + dx) * self.cw:.3f},{-(r + dy) * self.ch:.3f})"

    def cell(self, r, c, text="", fill=None, color=None, bold=False, line="c-line", lw=0.5, w=1, h=1, font=None):
        f = f"fill={fill}," if fill else ""
        self.b.append(f"\\draw[{f}draw={line},line width={lw}pt] ({(c - .5) * self.cw:.3f},{-(r - .5) * self.ch:.3f}) rectangle "
                      f"({(c - .5 + w) * self.cw:.3f},{-(r - .5 + h) * self.ch:.3f});\n")
        self.text(r + (h - 1) / 2, c + (w - 1) / 2, text, color, bold, font)

    def frame(self, r, c, color="c-now", lw=1.6, h=1, w=1):
        self.after.append(f"\\draw[draw={color},line width={lw}pt,rounded corners=.3mm] ({(c - .5) * self.cw:.3f},{-(r - .5) * self.ch:.3f}) rectangle "
                          f"({(c - .5 + w) * self.cw:.3f},{-(r - .5 + h) * self.ch:.3f});\n")

    def text(self, r, c, text, color=None, bold=False, font=None, anchor=None):
        if text == "" or text is None:
            return
        o = f"font={font or self.font}{chr(92) + 'bfseries' if bold else ''},inner sep=0pt"
        o += f",text={color}" if color else ""
        o += f",anchor={anchor}" if anchor else ""
        self.after.append(f"\\node[{o}] at {self.xy(r, c)}{{{text}}};\n")

    def arrow(self, a, b, color="c-now", lw=1.0, bend=0, dash=False, shrink=1.2):
        o = f"draw={color},line width={lw}pt,-{{Stealth[length=1.7mm,width=1.5mm]}},shorten <={shrink}mm,shorten >={shrink}mm"
        o += ",dashed" if dash else ""
        self.after.append(f"\\draw[{o}] {self.xy(*a)} to[bend left={bend}] {self.xy(*b)};\n")

    def raw(self, s):
        self.after.append(s)

    def tex(self, opts=""):
        return pic("".join(self.b) + "".join(self.after), opts)


def bitrow(bits, fills=None, cw=0.34, ch=0.42, top=None, bottom=None, font="\\footnotesize\\ttfamily", left=None, group=0, gap=0.35, colors=None, right=None, lw=1.05):
    """a row of boxes, one per letter. fills = {place: colour}; top/bottom = small texts; group = extra space after every `group` boxes"""
    g = Grid(cw, ch, font)
    fills, colors = fills or {}, colors or {}
    pos = [i + (gap * (i // group) if group else 0) for i in range(len(bits))]
    for i, b in enumerate(bits):
        g.cell(0, pos[i], b, fills.get(i), colors.get(i), bool(fills.get(i)) or i in colors, line="c-mute!60" if not fills.get(i) else "c-mute")
        if top:
            g.text(-.95, pos[i], top[i], "c-mute", font="\\tiny")
        if bottom:
            g.text(.95, pos[i], bottom[i], "c-mute", font="\\tiny")
    if left:
        g.text(0, -0.9, left, None, True, "\\footnotesize", "east")
        g.raw(f"\\path ({-lw - cw / 2:.2f},0) ({pos[-1] * cw + cw / 2 + lw:.2f},0);\n")      # the same frame for every row, so rows stand exactly below each other
    if right:
        g.text(0, pos[-1] + .9, right, None, False, "\\footnotesize", "west")
    return g.tex("baseline=-0.8mm")


def matrix(rows, fills=None, cw=0.62, ch=0.5, font="\\footnotesize\\ttfamily", head=None, side=None, title=None, frames=(), colors=None):
    """a small table of bytes; fills = {(r,c): colour}"""
    g = Grid(cw, ch, font)
    fills, colors = fills or {}, colors or {}
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            f = fills.get((r, c))
            g.cell(r, c, v, f, colors.get((r, c)), bool(f), line="c-mute!55")
    for c, h in enumerate(head or []):
        g.text(-.9, c, h, "c-mute", font="\\scriptsize")
    for r, h in enumerate(side or []):
        g.text(r, -.85, h, "c-mute", font="\\scriptsize")
    if title:
        g.text(-1.0 if not head else -1.7, (len(rows[0]) - 1) / 2, title, "c-head", True, "\\footnotesize")
    for r, c, h, w, col in frames:
        g.frame(r, c, col, 1.4, h, w)
    return g.tex("baseline=(current bounding box.center)")


def hexm(s):
    return [[f"{v:02X}" for v in row] for row in s]


def shade(cells, colour="c-nowbg"):
    return {c: colour for c in cells}


def beside(*parts, sep="\\enspace"):
    """pictures and signs in one line, middles on one height"""
    return "$\\vcenter{\\hbox{" + ("}}$" + sep + "$\\vcenter{\\hbox{").join(parts) + "}}$"


# ---------------------------------------------------------------------- people and computers that talk to each other
STATE = {"now": ("c-now", "c-nowbg"), "old": ("c-line", "white"), "bad": ("c-bad", "c-badbg"), "good": ("c-good", "c-goodbg"), "read": ("c-read", "c-readbg")}


def know_box(x, y, lines, w=None):
    """what one of them knows: lines = [(text, state)], one under the other, first line at height y"""
    out, h = [], 0.46
    for i, (t, st) in enumerate(lines):
        line, fill = STATE[st]
        tw = f",text width={w}cm" if w else ""
        out.append(f"\\node[draw={line},fill={fill},line width=.6pt,rounded corners=.5mm,font=\\footnotesize,inner xsep=1.3mm,inner ysep=.9mm,align=center,anchor=north{tw}] "
                   f"at ({x:.2f},{y - i * h * 1.12:.2f}){{\\strut {t}}};\n")
    return "".join(out)


def width(t):
    """about how wide a small text is (cm)"""
    t = re.sub(r"\\[a-zA-Z]+\s*|[{}$^_\\]", "", t)
    return 0.152 * len(t)


def talk(actors, msgs=(), know=None, gap=3.6, ky=-0.95, lift=0.62, base=None, box=None, extra="", kw=None, opts=""):
    """One moment of a protocol.
    actors = [(key, name, picture[, colour[, x]])], msgs = [(from, to, text above, style[, text below])] from top to bottom,
    know = {key: [(text, state)]} is drawn below the names."""
    out, X, n = [], {}, len(msgs)
    for i, a in enumerate(actors):
        key, label, icon = a[:3]
        col = a[3] if len(a) > 3 and a[3] else ("c-bad" if icon == "evil" else "c-head")
        x = a[4] if len(a) > 4 else i * gap
        X[key] = x
        out.append(f"\\pic at ({x:.2f},0) {{{icon}={col}}};\n\\node[who,text={col},anchor=north] at ({x:.2f},-0.42) {{{label}}};\n")
        if know and know.get(key):
            out.append(know_box(x, ky, know[key], (kw or {}).get(key)))
    if base is None:        # arrows between the pictures; above them when the text is too long or somebody stands between
        far = any(width(m[2]) > abs(X[m[0]] - X[m[1]]) - 1.0 or any(min(X[m[0]], X[m[1]]) < x < max(X[m[0]], X[m[1]]) for x in X.values()) for m in msgs)
        base = 0.62 if far else 0.12
    for i, m in enumerate(msgs):
        a, b, text, sty = m[:4]
        y = base + (n - 1 - i) * lift
        xa, xb = X[a], X[b]
        s = 0.62 if xb > xa else -0.62
        out.append(f"\\draw[{sty}] ({xa + s:.2f},{y:.2f})--({xb - s:.2f},{y:.2f});\n")
        out.append(f"\\node[small,anchor=south] at ({(xa + xb) / 2:.2f},{y + .02:.2f}) {{{text}}};\n")
        if len(m) > 4 and m[4]:
            out.append(f"\\node[small,anchor=north] at ({(xa + xb) / 2:.2f},{y - .02:.2f}) {{{m[4]}}};\n")
    if box:
        out.append(f"\\path ({box[0]},{box[1]}) rectangle ({box[2]},{box[3]});\n")
    return pic("".join(out) + extra, opts)


def ladder(actors, rows, now=None, gap=5.2, dy=0.92, upto=None, notes=None, opts="", top=0.75):
    """The whole protocol: time goes down. rows = [(from, to, text, style)] or [(at, None, text, style)] for something done alone."""
    X = {a[0]: (a[4] if len(a) > 4 else i * gap) for i, a in enumerate(actors)}
    n = len(rows) if upto is None else upto
    out, y = [], -top
    ys = []
    for i, r in enumerate(rows):
        ys.append(y)
        y -= dy * (r[4] if len(r) > 4 else 1)
    bottom = y + dy * 0.45
    for a in actors:
        col = a[3] if len(a) > 3 and a[3] else ("c-bad" if a[2] == "evil" else "c-head")
        x = X[a[0]]
        out.append(f"\\draw[line width=.6pt,draw=c-line] ({x:.2f},-.42)--({x:.2f},{bottom:.2f});\n")
        out.append(f"\\pic at ({x:.2f},0.42) {{{a[2]}={col}}};\n\\node[who,text={col},anchor=north,fill=white] at ({x:.2f},0.02) {{{a[1]}}};\n")
    for i, r in enumerate(rows[:n]):
        a, b, text, sty = r[:4]
        yy = ys[i]
        if b is None:
            out.append(f"\\node[tag={sty},fill={sty}!9] at ({X[a]:.2f},{yy + .08:.2f}) {{{text}}};\n")
            continue
        if now is not None and i != now:
            sty = "msgold"
        xa, xb = X[a], X[b]
        s = 0.06 if xb > xa else -0.06
        out.append(f"\\draw[{sty}] ({xa + s:.2f},{yy:.2f})--({xb - s:.2f},{yy:.2f});\n")
        out.append(f"\\node[small,anchor=south,fill=white,fill opacity=.0,text opacity=1] at ({(xa + xb) / 2:.2f},{yy + .02:.2f}) {{{text}}};\n")
    return pic("".join(out), opts)


def chain(items, gap=0.55, w=None, dirn="right"):
    """boxes with arrows between them: items = [(text, style options)] or plain texts"""
    out = []
    for i, it in enumerate(items):
        t, o = it if isinstance(it, tuple) else (it, "")
        at = "" if i == 0 else f",{dirn}={gap}cm of b{i - 1}"
        tw = f",text width={w}cm" if w else ""
        out.append(f"\\node[flow{at}{tw}{',' + o if o else ''}](b{i}){{{t}}};\n")
        if i:
            out.append(f"\\draw[msg,draw=c-head] (b{i - 1})--(b{i});\n")
    return pic("".join(out), "baseline=(current bounding box.center)")


# ---------------------------------------------------------------------- number work that comes in many problems
def eea_tex(rows, m, b, inv, letters=None):
    """the class table q m b r | t1 t2 t3, with the answer marked"""
    q = [["$q$", "$m$", "$b$", "$r$", "", "$t_1$", "$t_2$", "$t_3=t_1-q\\cdot t_2$"]]
    n = len(rows)
    for i, (qq, mm, bb, r, t1, t2, t3) in enumerate(rows):
        last = i == n - 1
        ts = f"$\\mathbf{{{t2}}}$" if last else f"${t2}$"
        q.append([str(qq), str(mm), (f"\\good{{{bb}}}" if last and bb == 1 else str(bb)), str(r), "", f"${t1}$",
                  (f"\\colorbox{{c-goodbg}}{{{ts}}}" if last and inv is not None else ts),
                  f"${t1}-{qq}\\cdot{'(' + str(t2) + ')' if t2 < 0 else t2}={t3}$"])
    return tab(q, "rrrr@{\\hspace{6mm}}c@{}rrl", size="\\small")


def signed(v):
    return f"({v})" if v < 0 else str(v)


def power_box(base, e, n, size="\\footnotesize", what=None, tail=None):
    """square and multiply as on the board: e as a sum, the squares, the product"""
    import algos as al
    squares, used, prods, res = al.power_steps(base, e, n)
    assert res == pow(base, e, n)
    u = {k for k, _ in used}
    out = []
    if what:
        out.append(f"{{\\small {what}}}\\\\[1mm]")
    if len(squares) > 1:
        out.append(f"${e}=" + "+".join(str(k) for k, _ in reversed(used)) + "$\\\\[.6mm]")
    rows, prev = [], None
    for k, v in squares:
        if k == 1:
            work = f"${base}\\bmod {n}$" if base >= n else ""
        else:
            sq = prev * prev
            work = f"${prev}^2={sq}$" if sq >= n else f"${prev}^2$"
        val = f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{v}}}$}}" if k in u else f"${v}$"
        rows.append([f"${base}^{{{k}}}$", "$=$", work, "$\\to$" if work else "", val])
        prev = v
    out.append(tab(rows, "r@{\\,}c@{\\,}l@{\\;}c@{\\;}r", head=False, size=size, rules=False, stretch=1.12))
    if prods:
        out.append("\\\\[.8mm]" + "\\\\".join(f"${a}\\cdot{b}={a * b}\\to{c}$" if a * b >= n else f"${a}\\cdot{b}={c}$" for a, b, c in prods))
    out.append(f"\\\\[.8mm]${base}^{{{e}}}\\bmod {n}=$ \\colorbox{{c-goodbg}}{{$\\mathbf{{{res}}}$}}" + (tail or ""))
    return "{" + size + " " + "".join(out) + "}"


def eea_abc(m, b, letters=True):
    """the class form with A = (A1,A2,A3), B = (B1,B2,B3)"""
    import algos as al
    inv, rows = al.eea_rows(m, b)
    t = [["$Q$", "$A_1$", "$A_2$", "$A_3$", "", "$B_1$", "$B_2$", "$B_3$"]]
    for i, (q, A, B) in enumerate(rows):
        last = i == len(rows) - 1
        t.append(["" if q is None else str(q)] + [f"${v}$" for v in A] + [""]
                 + [f"${B[0]}$", f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{B[1]}}}$}}" if last and inv is not None else f"${B[1]}$", f"$\\mathbf{{{B[2]}}}$" if last else f"${B[2]}$"])
    return tab(t, "c@{\\hspace{5mm}}rrr@{\\hspace{5mm}}c@{}rrr", size="\\small")
