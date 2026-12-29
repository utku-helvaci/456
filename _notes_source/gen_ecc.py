"""Pictures of topic 13 (elliptic curves). Every point is calculated by algos.Curve or algos.BinCurve."""
import re
from math import cos, pi, sqrt

import algos as al
from algos import BinCurve, Curve, bits2p, gmul, pstr
from figs import Grid, beside, eea_tex, pic, steps, tab, talk
from gen_ff import eeapoly

OUT = {}


def pt(P):
    return "O" if P is None else f"({P[0]},\\,{P[1]})"


def green(t):
    return f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{t}}}$}}"


# ------------------------------------------------------------------ why ECC
OUT["13_keys"] = pic(
    "\\node[small,anchor=east] at (-.15,0){\\textbf{ECC} (ECDSA)};\\draw[draw=c-good,fill=c-goodbg,line width=.7pt] (0,-.2) rectangle (1.6,.2);\\node[small] at (.8,0){\\textbf{160} bits};\n"
    "\\node[small,anchor=east] at (-.15,-.6){\\textbf{DSA}};\\draw[draw=c-bad,fill=c-badbg,line width=.7pt] (0,-.8) rectangle (10.24,-.4);\\node[small] at (5.1,-.6){at least \\textbf{1024} bits};\n")
OUT["13_analogy"] = tab([
    ["", "Numbers (RSA, Diffie--Hellman)", "Elliptic curves"],
    ["the objects", "numbers $1,\\dots,p-1$", "\\textbf{points} $(x,y)$ on a curve, and $O$"],
    ["one step", "\\textbf{multiply} two numbers", "\\textbf{add} two points"],
    ["many steps", "power $a^k=a\\cdot a\\cdots a$", "multiple $kP=P+P+\\dots+P$"],
    ["easy", "$k\\to a^k$", "$k\\to kP$"],
    ["\\bad{hard}", "$a^k\\to k$ (discrete logarithm)", "$kP\\to k$ (discrete logarithm for elliptic curves)"],
], "lll", size="\\footnotesize", stretch=1.25)


# ------------------------------------------------------------------ curves over the real numbers
def f(a, b, x):
    return x ** 3 + a * x + b


def roots(a, b, lo=-3.0, hi=4.0, n=7000):
    out, px, pv = [], lo, f(a, b, lo)
    for i in range(1, n + 1):
        x = lo + (hi - lo) * i / n
        v = f(a, b, x)
        if pv == 0:
            out.append(px)
        elif pv * v < 0:
            l, h = px, x
            for _ in range(60):
                mid = (l + h) / 2
                if f(a, b, l) * f(a, b, mid) <= 0:
                    h = mid
                else:
                    l = mid
            out.append((l + h) / 2)
        px, pv = x, v
    return out


def curve(a, b, xmax, ux, uy, col="c-head"):
    """the curve y^2 = x^3 + ax + b as a path"""
    rs = roots(a, b)
    parts = [(rs[0], rs[1]), (rs[2], xmax)] if len(rs) == 3 else [(rs[0], xmax)]
    out = []
    for x0, x1 in parts:
        closed = x1 != xmax
        n = 40
        xs = [x0 + (x1 - x0) * ((1 - cos(pi * i / n)) / 2 if closed else (i / n) ** 2) for i in range(n + 1)]       # more points where the curve is steep
        up = [(x, sqrt(max(0, f(a, b, x)))) for x in xs]
        path = [(x, -y) for x, y in reversed(up)] + up[1:]
        out.append(f"\\draw[draw={col},line width=1.1pt] " + "--".join(f"({x * ux:.3f},{y * uy:.3f})" for x, y in path) + ("--cycle" if closed else "") + ";\n")
    return "".join(out)


def axes(x0, x1, y0, y1, ux, uy, xt=(), yt=()):
    s = (f"\\draw[draw=c-mute!55,line width=.5pt,-{{Stealth[length=1.5mm]}}] ({x0 * ux:.2f},0)--({x1 * ux:.2f},0) node[tiny,anchor=north,text=c-mute]{{$x$}};\n"
         f"\\draw[draw=c-mute!55,line width=.5pt,-{{Stealth[length=1.5mm]}}] (0,{y0 * uy:.2f})--(0,{y1 * uy:.2f}) node[tiny,anchor=east,text=c-mute]{{$y$}};\n")
    for t in xt:
        s += f"\\draw[draw=c-mute!55,line width=.5pt] ({t * ux:.2f},.05)--({t * ux:.2f},-.05) node[font=\\tiny,anchor=north,inner sep=1pt,text=c-mute]{{{t}}};\n"
    for t in yt:
        s += f"\\draw[draw=c-mute!55,line width=.5pt] (.05,{t * uy:.2f})--(-.05,{t * uy:.2f}) node[font=\\tiny,anchor=east,inner sep=1pt,text=c-mute]{{{t}}};\n"
    return s


def dot(P, ux, uy, name, col, anchor):
    return f"\\fill[{col}] ({P[0] * ux:.3f},{P[1] * uy:.3f}) circle (.075);\\node[font=\\footnotesize,anchor={anchor},inner sep=1.6pt,text={col}] at ({P[0] * ux:.3f},{P[1] * uy:.3f}){{{name}}};\n"


def line(A, B, ux, uy, ext=.35, style="draw=c-now,line width=1pt"):
    dx, dy = B[0] - A[0], B[1] - A[1]
    n = sqrt((dx * ux) ** 2 + (dy * uy) ** 2)
    ex, ey = dx / n * ext, dy / n * ext
    return f"\\draw[{style}] ({(A[0] - ex) * ux:.3f},{(A[1] - ey) * uy:.3f})--({(B[0] + ex) * ux:.3f},{(B[1] + ey) * uy:.3f});\n"


def addreal(a, b, P, Q):
    lam = (3 * P[0] ** 2 + a) / (2 * P[1]) if P == Q else (Q[1] - P[1]) / (Q[0] - P[0])
    x = lam ** 2 - P[0] - Q[0]
    return (x, lam * (P[0] - x) - P[1]), lam


def on(a, b, x, sign):
    return (x, sign * sqrt(f(a, b, x)))


def addfig(a, b, P, Q, xmax, ux, uy, ax, ap="north east", aq="south", at="south east", ar="north east", names=("$P$", "$Q$", "$-(P+Q)$", "$P+Q$")):
    R, lam = addreal(a, b, P, Q)
    T = (R[0], -R[1])
    pts = sorted([P, Q, T])
    s = axes(*ax, ux, uy) + curve(a, b, xmax, ux, uy) + line(pts[0], pts[2], ux, uy)
    s += f"\\draw[draw=c-good,line width=.9pt,dashed,-{{Stealth[length=1.8mm]}}] ({T[0] * ux:.3f},{T[1] * uy:.3f})--({R[0] * ux:.3f},{R[1] * uy + (.1 if R[1] < T[1] else -.1):.3f});\n"
    s += dot(P, ux, uy, names[0], "c-read", ap)
    if Q != P:
        s += dot(Q, ux, uy, names[1], "c-read", aq)
    s += dot(T, ux, uy, names[2], "c-mute", at) + dot(R, ux, uy, names[3], "c-good", ar)
    return s, R


A1, _ = addfig(-1, 0, on(-1, 0, -.94, -1), on(-1, 0, -.22, 1), 2.55, 1.25, .62, (-1.5, 3.1, -4.3, 4.3), "north", "south", "south east", "north east")
A2, _ = addfig(1, 1, on(1, 1, -.62, 1), on(1, 1, -.15, 1), 2.3, 1.25, .62, (-1.5, 3.0, -4.3, 4.3), "south east", "south", "south east", "north east")
OUT["13_real2"] = steps(2, [
    ("$y^2=x^3-x$, called $E(-1,0)$", pic(A1)),
    ("$y^2=x^3+x+1$, called $E(1,1)$", pic(A2)),
])

# the same rules in three more pictures, curve E(-1,1)
ux, uy = 1.15, .72
P0 = (1.0, 1.0)
T1, R1 = addfig(-1, 1, P0, P0, 2.1, ux, uy, (-1.7, 2.6, -2.7, 2.9), "north west", "south", "north", "south", ("$P$", "", "$-2P$", "$2P$"))
assert abs(R1[0] + 1) < 1e-9 and abs(R1[1] - 1) < 1e-9
Pv = on(-1, 1, 1.45, 1)
T2 = axes(-1.7, 2.6, -2.7, 2.9, ux, uy) + curve(-1, 1, 2.1, ux, uy) + f"\\draw[draw=c-now,line width=1pt,-{{Stealth[length=2mm]}}] ({Pv[0] * ux:.3f},-1.95)--({Pv[0] * ux:.3f},2.35) node[tiny,anchor=south,text=c-now]{{to $O$}};\n" + dot(Pv, ux, uy, "$P$", "c-read", "south east") + dot((Pv[0], -Pv[1]), ux, uy, "$-P$", "c-read", "north east")
T3, _ = addfig(-1, 1, on(-1, 1, -1.28, 1), on(-1, 1, .55, -1), 2.1, ux, uy, (-1.7, 2.6, -2.7, 2.9), "south", "north", "west", "west")
OUT["13_rules"] = steps(3, [
    ("Two different points: $P+Q$", pic(T3) + "\\capt{Line through $P$ and $Q$ $\\to$ third point $\\to$ mirror.}"),
    ("The same point twice: $2P=P+P$", pic(T1) + "\\capt{Take the \\textbf{tangent} in $P$ $\\to$ other point $\\to$ mirror.}"),
    ("$P+(-P)=O$", pic(T2) + "\\capt{The line is vertical. It meets the curve ``at infinity'', in $O$.}"),
])

# numbers over the reals (own example)
Pr, Qr = (1, 1), (3, 5)
R_, lam_ = addreal(-1, 1, Pr, Qr)
assert R_ == (0, 1) and lam_ == 2
s_, _ = addfig(-1, 1, Pr, Qr, 3.05, 1.05, .5, (-1.7, 3.9, -5.9, 5.9), "north west", "south east", "north west", "south west", ("$P$", "$Q$", "$(0,-1)$", "$P+Q$"))
D_, dl = addreal(-1, 1, Pr, Pr)
assert D_ == (-1, 1) and dl == 1
OUT["13_real_ex"] = steps(3, [
    ("$P=(1,1)$, $Q=(3,5)$ on $y^2=x^3-x+1$", pic(s_)),
    ("$P+Q$ with the formulas", "\\small$\\displaystyle\\Delta=\\frac{y_Q-y_P}{x_Q-x_P}=\\frac{5-1}{3-1}=2$\\\\[2mm]$x_R=\\Delta^2-x_P-x_Q$\\\\$=4-1-3=\\mathbf{0}$\\\\[2mm]$y_R=\\Delta(x_P-x_R)-y_P$\\\\$=2(1-0)-1=\\mathbf{1}$\\\\[2mm]" + green("P+Q=(0,1)") + "\\capt{The line meets the curve in $(0,-1)$. The mirror point is $(0,1)$.}"),
    ("$2P$ with the formulas", "\\small$\\displaystyle\\Delta=\\frac{3x_P^2+a}{2y_P}=\\frac{3-1}{2}=1$\\\\[2mm]$x_R=\\Delta^2-2x_P$\\\\$=1-2=\\mathbf{-1}$\\\\[2mm]$y_R=\\Delta(x_P-x_R)-y_P$\\\\$=1(1+1)-1=\\mathbf{1}$\\\\[2mm]" + green("2P=(-1,1)") + "\\capt{Compare with the picture of the tangent above.}"),
])
OUT["13_axioms"] = tab([
    ["Rule", "Meaning on the curve"],
    ["A1 closed", "$P+Q$ is again a point of the curve (or $O$)"],
    ["A2 associative", "$(P+Q)+R=P+(Q+R)$"],
    ["A3 zero element", "$P+O=P$:\\enspace $O$ is the zero"],
    ["A4 inverse", "$-P=(x,-y)$ and $P+(-P)=O$"],
    ["A5 commutative", "$P+Q=Q+P$: the line is the same"],
], "ll", size="\\footnotesize")

# ------------------------------------------------------------------ E23(1,1)
C = Curve(23, 1, 1)
pts23 = C.points()
assert len(pts23) == 27
TABLE = "(0,1) (0,22) (1,7) (1,16) (3,10) (3,13) (4,0) (5,4) (5,19) (6,4) (6,19) (7,11) (7,12) (9,7) (9,16) (11,3) (11,20) (12,4) (12,19) (13,7) (13,16) (17,3) (17,20) (18,3) (18,20) (19,5) (19,18)"
assert [tuple(map(int, x.strip("()").split(","))) for x in TABLE.split()] == pts23
OUT["13_sq23"] = tab([["$y$ or $23-y$", *[str(y) if y == 0 else f"{y}, {23 - y}" for y in range(12)]], ["$y^2\\bmod23$", *[f"\\rd{{{y * y % 23}}}" for y in range(12)]]], "l" + "c" * 12, size="\\footnotesize", sep="3.6pt")
r1, r2, r3 = ["$x$"], ["$x^3+x+1$"], ["$y$"]
half = []
for x in range(23):
    v = (x ** 3 + x + 1) % 23
    ys = [p[1] for p in pts23 if p[0] == x]
    r1.append(str(x))
    r2.append(f"\\rd{{{v}}}" if ys else f"\\muted{{{v}}}")
    r3.append("\\begin{tabular}{@{}c@{}}" + "\\\\[-.6mm]".join(f"\\good{{{y}}}" for y in ys) + "\\end{tabular}" if ys else "\\bad{--}")
OUT["13_find23"] = tab([r1, r2, r3], "l" + "c" * 23, size="\\scriptsize", stretch=1.25, sep="2.35pt")


def dots23(marks, u=.285):
    s = "".join(f"\\draw[draw=c-line!80,line width=.3pt] ({i * u:.3f},0)--({i * u:.3f},{22 * u:.3f})(0,{i * u:.3f})--({22 * u:.3f},{i * u:.3f});\n" for i in range(23))
    s += "".join(f"\\node[font=\\tiny,anchor=north,inner sep=1.5pt,text=c-mute] at ({i * u:.3f},0){{{i}}};\\node[font=\\tiny,anchor=east,inner sep=1.5pt,text=c-mute] at (0,{i * u:.3f}){{{i}}};\n" for i in range(0, 23, 2))
    s += f"\\draw[draw=c-now,line width=.9pt,dashed] (-.35,{11.5 * u:.3f})--({22 * u + .3:.3f},{11.5 * u:.3f}) node[tiny,anchor=west,text=c-now]{{$y=11.5$}};\n"
    for p in pts23:
        s += f"\\fill[{marks.get(p, 'c-head')}] ({p[0] * u:.3f},{p[1] * u:.3f}) circle ({.095 if p in marks else .07});\n"
    return s


u = .285
extra = (f"\\draw[draw=c-good,line width=.8pt,{{Stealth[length=1.5mm]}}-{{Stealth[length=1.5mm]}}] ({13 * u:.3f},{7 * u + .1:.3f})--({13 * u:.3f},{16 * u - .1:.3f});\n"
         f"\\node[tiny,anchor=west,text=c-good] at ({13 * u + .06:.3f},{7 * u - .13:.3f}){{$P=(13,7)$}};\\node[tiny,anchor=west,text=c-good] at ({13 * u + .06:.3f},{16 * u + .14:.3f}){{$-P=(13,16)$}};\n"
         f"\\node[tiny,anchor=south west,text=c-bad] at ({4 * u + .02:.3f},.02){{$(4,0)$}};\n")
OUT["13_dots23"] = pic(dots23({(13, 7): "c-good", (13, 16): "c-good", (4, 0): "c-bad"}) + extra)
OUT["13_plist"] = "{\\footnotesize\\begin{tabular}{@{}lll@{}}" + "\\\\\n".join(" & ".join(f"$({x},{y})$" for x, y in pts23[r::9]) for r in range(9)) + "\\\\\\end{tabular}}"


def frac(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


def par(v):
    return f"({v})" if v < 0 else str(v)


def ecstep(C, P, Q, name=("P", "Q"), cols=4):
    """one addition mod p in four panels, every number written out"""
    s, p = C.step(P, Q), C.p
    q_, r_ = divmod(s["lam"] ** 2 - P[0] - Q[0], p)
    if s["kind"] == "add":
        t1 = f"$\\displaystyle\\lambda={frac('y_' + name[1] + '-y_' + name[0], 'x_' + name[1] + '-x_' + name[0])}$\\\\[1.5mm]$\\displaystyle={frac(f'{Q[1]}-{P[1]}', f'{Q[0]}-{P[0]}')}={frac(s['top'], s['bot'])}$"
    else:
        aa = f"+{C.a}" if C.a >= 0 else str(C.a)
        t1 = f"$\\displaystyle\\lambda={frac('3x_' + name[0] + '^2+a', '2y_' + name[0])}$\\\\[1.5mm]$\\displaystyle={frac(f'3\\cdot{P[0]}^2{aa}', f'2\\cdot{P[1]}')}={frac(s['top'], s['bot'])}$"
    if s["topm"] != s["top"] or s["botm"] != s["bot"]:
        t1 += f"\\\\[1.5mm]$\\displaystyle={frac(s['topm'], s['botm'])}$ (mod {p})"
    k = s["botm"] * s["inv"] // p
    t2 = f"${s['botm']}^{{-1}}\\bmod{p}=\\mathbf{{{s['inv']}}}$\\\\[1mm]({s['botm']}$\\cdot${s['inv']} $=$ {s['botm'] * s['inv']} $=$ {k}$\\cdot${p}$+$1)\\\\[1.5mm]$\\lambda={s['topm']}\\cdot{s['inv']}={s['topm'] * s['inv']}$\\\\[1mm]mod ${p}=$ {green(s['lam'])}"
    raw = s["lam"] ** 2 - P[0] - Q[0]
    t3 = f"$x_R=\\lambda^2-x_{name[0]}-x_{name[1]}$\\\\[1.5mm]$={s['lam']}^2-{P[0]}-{Q[0]}$\\\\[1.5mm]$={raw}$\\\\[1.5mm]mod ${p}=$ {green(s['x'])}"
    raw = s["lam"] * (P[0] - s["x"]) - P[1]
    t4 = f"$y_R=\\lambda(x_{name[0]}-x_R)-y_{name[0]}$\\\\[1.5mm]$={s['lam']}({P[0]}-{s['x']})-{P[1]}$\\\\[1.5mm]$={raw}$\\\\[1.5mm]mod ${p}=$ {green(s['y'])}"
    return steps(cols, [("1. The slope $\\lambda$", t1), ("2. Divide = times the inverse", t2), ("3. $x_R$", t3), ("4. $y_R$", t4)]), s["R"]


OUT["13_add23"], R = ecstep(C, (3, 10), (9, 7))
assert R == (17, 20) and C.step((3, 10), (9, 7))["lam"] == 11
OUT["13_dbl23"], R = ecstep(C, (3, 10), (3, 10), ("P", "P"))
assert R == (7, 12) and C.step((3, 10), (3, 10))["lam"] == 6
assert (4 + 27) % 23 == 8

# ------------------------------------------------------------------ GF(2^4), y^2 + xy = x^3 + g^4 x^2 + 1
M4 = 0b10011
G_ = [1]
while len(G_) < 15:
    G_.append(gmul(G_[-1], 2, M4))
assert [f"{v:04b}" for v in G_] == "0001 0010 0100 1000 0011 0110 1100 1011 0101 1010 0111 1110 1111 1101 1001".split() and gmul(G_[-1], 2, M4) == 1
B = BinCurve(M4, G_[4], 1)


def gp(v):
    if v == 0:
        return "0"
    e = G_.index(v)
    return "1" if e == 0 else "g" if e == 1 else f"g^{{{e}}}"


def gpt(P):
    return f"({gp(P[0])},\\,{gp(P[1])})"


def gpoly(v):
    return pstr(bits2p(v)).replace("x", "g")


rows = [["power", "bits", "polynomial"]]
cells = [[f"${gp(v) if i else 'g^0=1'}$", f"\\texttt{{{v:04b}}}", f"${gpoly(v)}$"] for i, v in enumerate(G_)] + [["$g^{15}$", "\\texttt{0001}", "$1$"]]
OUT["13_g16"] = tab([["power", "bits", "polynomial", "", "power", "bits", "polynomial", "", "power", "bits", "polynomial", "", "power", "bits", "polynomial"]] +
                    [cells[r] + [""] + cells[r + 4] + [""] + cells[r + 8] + [""] + cells[r + 12] for r in range(4)], "lll@{\\hspace{3mm}}c@{}lll@{\\hspace{3mm}}c@{}lll@{\\hspace{3mm}}c@{}lll", size="\\scriptsize", sep="3pt")
bp = B.points()
CLASS2 = "0,1 1,6 1,13 3,8 3,13 5,3 5,11 6,8 6,14 9,10 9,13 10,1 10,8 12,0 12,12"        # exponents as in Table 10.2 (first = (0,1), (g^12, 0) is written with a real 0)
want = {(0, 1), (1, G_[6]), (1, G_[13]), (G_[3], G_[8]), (G_[3], G_[13]), (G_[5], G_[3]), (G_[5], G_[11]), (G_[6], G_[8]), (G_[6], G_[14]), (G_[9], G_[10]), (G_[9], G_[13]), (G_[10], G_[1]), (G_[10], G_[8]), (G_[12], 0), (G_[12], G_[12])}
assert set(bp) == want and len(bp) == 15
Pg, Rg = (G_[5], G_[3]), (1, G_[13])
assert B.add(Pg, Pg) == Rg and B.neg(Pg) == (G_[5], G_[11])


def dotsg():
    u, order = .37, G_ + [0]
    s = "".join(f"\\draw[draw=c-line!80,line width=.3pt] ({i * u:.3f},0)--({i * u:.3f},{15 * u:.3f})(0,{i * u:.3f})--({15 * u:.3f},{i * u:.3f});\n" for i in range(16))
    for i, v in enumerate(order):
        s += f"\\node[font=\\tiny,anchor=north,inner sep=1.5pt,text=c-mute] at ({i * u:.3f},0){{$\\mathstrut {gp(v)}$}};\\node[font=\\tiny,anchor=east,inner sep=1.5pt,text=c-mute] at (0,{i * u:.3f}){{${gp(v)}$}};\n"
    mk = {Pg: ("c-read", "$P$", "south west"), B.neg(Pg): ("c-read", "$-P$", "south west"), Rg: ("c-good", "$2P$", "south west")}
    for q in bp:
        x, y = order.index(q[0]) * u, order.index(q[1]) * u
        col, nm, an = mk.get(q, ("c-head", "", "south west"))
        s += f"\\fill[{col}] ({x:.3f},{y:.3f}) circle ({.095 if nm else .07});" + (f"\\node[tiny,anchor={an},text={col},inner sep=1.5pt] at ({x + .03:.3f},{y + .02:.3f}){{{nm}}};" if nm else "") + "\n"
    return pic(s)


OUT["13_dotsg"] = dotsg()
OUT["13_plistg"] = "{\\footnotesize\\begin{tabular}{@{}lll@{}}" + "\\\\\n".join(" & ".join(f"${gpt(q)}$" for q in sorted(bp, key=lambda t: (G_ + [0]).index(t[0]) if t[0] else -1)[r::5]) for r in range(5)) + "\\\\\\end{tabular}}"
x, y = Pg
L1, L2, RR = gmul(y, y, M4), gmul(x, y, M4), [B.mul_(x, x, x), B.mul_(G_[4], x, x), 1]
assert L1 ^ L2 == RR[0] ^ RR[1] ^ RR[2] == 0b1001
OUT["13_checkg"] = steps(2, [
    ("Left side: $y^2+xy$", f"\\small$(g^3)^2+g^5g^3=g^6+g^8$\\\\[1mm]\\texttt{{{L1:04b}}} $\\oplus$ \\texttt{{{L2:04b}}} $=$ \\colorbox{{c-goodbg}}{{\\texttt{{\\textbf{{{L1 ^ L2:04b}}}}}}}"),
    ("Right side: $x^3+g^4x^2+1$", f"\\small$(g^5)^3+g^4(g^5)^2+1=g^{{15}}+g^{{14}}+1$\\\\[1mm]\\texttt{{{RR[0]:04b}}} $\\oplus$ \\texttt{{{RR[1]:04b}}} $\\oplus$ \\texttt{{0001}} $=$ \\colorbox{{c-goodbg}}{{\\texttt{{\\textbf{{{L1 ^ L2:04b}}}}}}}"),
])
pan, tb, inv = eeapoly(M4, G_[5])
assert al.p2bits(inv) == 0b0111 == G_[10]
OUT["13_invg"] = re.sub(r"(?<![a-zA-Z\\\\])x(?![a-zA-Z])", "g", pan[0][1])          # the same division, written with g instead of x
lam = B.step(Pg, Pg)["lam"]
assert lam == G_[7] == 0b1011
xr = gmul(lam, lam, M4) ^ lam ^ G_[4]
yr = gmul(x, x, M4) ^ gmul(lam ^ 1, xr, M4)
assert (xr, yr) == Rg


def bx(*v, res):
    return " $\\oplus$ ".join(f"\\texttt{{{q:04b}}}" for q in v) + f" $=$ \\colorbox{{c-goodbg}}{{\\texttt{{\\textbf{{{res:04b}}}}}}}"


OUT["13_dblg"] = steps(3, [
    ("1. $\\lambda=x_P+y_P\\cdot x_P^{-1}$", "$=g^5+g^3\\cdot g^{10}=g^5+g^{13}$\\\\[1mm]" + bx(G_[5], G_[13], res=lam) + "\\\\[1mm]$\\lambda=g^3+g+1=\\mathbf{g^7}$"),
    ("2. $x_R=\\lambda^2+\\lambda+a$", "$=g^{14}+g^7+g^4$\\\\[1mm]" + bx(G_[14], G_[7], G_[4], res=xr) + "\\\\[1mm]$x_R=\\mathbf1$"),
    ("3. $y_R=x_P^2+(\\lambda+1)\\,x_R$", "$=g^{10}+(g^3+g)\\cdot1$\\\\[1mm]" + bx(G_[10], lam ^ 1, res=yr) + "\\\\[1mm]$y_R=g^3+g^2+1=\\mathbf{g^{13}}$"),
])
Qg = (G_[9], G_[13])
Sg = B.add(Pg, Qg)
lam2 = B.step(Pg, Qg)["lam"]
num, den = Pg[1] ^ Qg[1], Pg[0] ^ Qg[0]
xr2 = gmul(lam2, lam2, M4) ^ lam2 ^ Pg[0] ^ Qg[0] ^ G_[4]
yr2 = gmul(lam2, Pg[0] ^ xr2, M4) ^ xr2 ^ Pg[1]
assert (xr2, yr2) == Sg and B.on(Sg)
e1, e2 = G_.index(num), G_.index(den)
OUT["13_addg"] = steps(3, [
    ("1. $\\lambda=(y_Q+y_P)\\cdot(x_Q+x_P)^{-1}$", f"$y_Q+y_P={gp(Qg[1])}+{gp(Pg[1])}={gp(num)}$\\\\[.6mm]$x_Q+x_P={gp(Qg[0])}+{gp(Pg[0])}={gp(den)}$\\\\[.6mm]$\\lambda=g^{{{e1}-{e2}}}" + (f"=g^{{{e1 - e2}}}" if e1 < e2 else "") + f"=\\mathbf{{{gp(lam2)}}}$" + (f" (exponents mod 15)" if e1 < e2 else "")),
    ("2. $x_R=\\lambda^2+\\lambda+x_P+x_Q+a$", f"$={gp(gmul(lam2, lam2, M4))}+{gp(lam2)}+{gp(Pg[0])}+{gp(Qg[0])}+g^4$\\\\[1mm]" + "{\\scriptsize " + bx(gmul(lam2, lam2, M4), lam2, Pg[0], Qg[0], G_[4], res=xr2) + f"}}\\\\[1mm]$x_R=\\mathbf{{{gp(xr2)}}}$"),
    ("3. $y_R=\\lambda(x_P+x_R)+x_R+y_P$", f"$={gp(lam2)}\\cdot {gp(Pg[0] ^ xr2)}+{gp(xr2)}+{gp(Pg[1])}$\\\\[1mm]" + bx(gmul(lam2, Pg[0] ^ xr2, M4), xr2, Pg[1], res=yr2) + f"\\\\[1mm]$y_R=\\mathbf{{{gp(yr2)}}}$"),
])
assert gpt(Pg) == "(g^{5},\\,g^{3})" and gpt(Qg) == "(g^{9},\\,g^{13})"          # these two stand in the title of the problem
OUT["13_addg_P"], OUT["13_addg_Q"], OUT["13_addg_R"] = (f"${gpt(q)}$" for q in (Pg, Qg, Sg))

# ------------------------------------------------------------------ the hard problem: E23(9,17)
D = Curve(23, 9, 17)
P16 = (16, 5)
mult = D.multiples(P16)
assert mult[:9] == [(16, 5), (20, 20), (14, 14), (19, 20), (13, 10), (7, 3), (8, 7), (12, 17), (4, 5)] and D.order(P16) == 32
rows = [["$k$", "how", "$\\lambda$", "$kP$"], ["1", "", "", f"${pt(P16)}$"]]
for k in range(2, 10):
    s = D.step(mult[k - 2], P16)
    how = "$P+P$" if k == 2 else f"${k - 1}P+P$"
    L_ = f"${par(s['top'])}/{par(s['bot'])}={s['topm']}\\cdot{s['inv']}={s['lam']}$"
    rows.append([str(k), how, L_, (green(pt(mult[k - 1])) if k == 9 else f"${pt(mult[k - 1])}$")])
OUT["13_dlog"] = tab(rows, "clll", size="\\footnotesize", stretch=1.3)
OUT["13_dlog32"] = tab([[f"{k}" for k in range(r, r + 8)] if h == 0 else [f"${pt(mult[k - 1]) if k < 32 else 'O'}$" for k in range(r, r + 8)] for r in range(1, 33, 8) for h in (0, 1)], "cccccccc", head=False, size="\\scriptsize", lines=(2, 4, 6), sep="4.2pt")


def dbladd(C, k, P, name, start_name=None):
    """double and add: (rows of doublings, chain of additions)"""
    out, Q, e, used = [], P, 1, []
    while e <= k:
        out.append((e, Q, bool(k & e)))
        if k & e:
            used.append((e, Q))
        Q, e = C.add(Q, Q), 2 * e
    acc, chain_ = None, []
    for e, Q in used:
        if acc is None:
            acc, tot = Q, e
        else:
            acc, tot = C.add(acc, Q), tot + e
            chain_.append((tot - e, e, tot, acc))
    assert acc == C.mul(k, P)
    return out, chain_, acc


out, ch, acc = dbladd(D, 9, P16, "P")
assert acc == (4, 5)
OUT["13_double9"] = "$" + "\\xrightarrow{\\,\\cdot2\\,}".join(f"\\underset{{{'' if e == 1 else e}P}}{{{pt(Q)}}}" for e, Q, _ in out) + f"\\xrightarrow{{\\,+P\\,}}\\underset{{\\mathbf{{9P}}}}{{\\mathbf{{{pt(acc)}}}}}$"

# ------------------------------------------------------------------ Diffie-Hellman, p = 211
E = Curve(211, 0, -4)
G2 = (2, 2)
nA, nB = 121, 203
PA, PB = E.mul(nA, G2), E.mul(nB, G2)
K = E.mul(nA, PB)
assert PA == (115, 48) and PB == (130, 203) and K == (161, 69) == E.mul(nB, PA)
assert E.order(G2) == 241 and E.mul(240, G2) == E.neg(G2) and E.mul(241, G2) is None
OUT["13_neg240"] = f"${pt(E.mul(240, G2))}$"
A, Bo, Ev = ("A", "A", "person"), ("B", "B", "person"), ("E", "attacker", "evil")
OUT["13_ecdh"] = steps(3, [
    ("1. Everybody has a secret number", talk([A, Bo], [], {"A": [("secret $n_A$", "read"), ("$P_A=n_A\\cdot G$", "now")], "B": [("secret $n_B$", "read"), ("$P_B=n_B\\cdot G$", "now")]}, gap=3.0) + "\\capt{Public for all: the curve and the point $G$.}"),
    ("2. Exchange the points, not hidden", talk([A, Bo], [("A", "B", "$P_A$", "msg"), ("B", "A", "$P_B$", "msg")], {"A": [("$n_A$, $P_B$", "read")], "B": [("$n_B$, $P_A$", "read")]}, gap=3.0) + "\\capt{An attacker sees $G$, $P_A$, $P_B$. To find $n_A$ the attacker must solve the hard problem.}"),
    ("3. Both calculate the same point", talk([A, Bo], [], {"A": [("$K=n_A\\cdot P_B$", "good")], "B": [("$K=n_B\\cdot P_A$", "good")]}, gap=3.0) + "\\capt{$n_AP_B=n_A(n_BG)=n_B(n_AG)=n_BP_A$}"),
])


def dbl_table(C, ks, P, nm):
    """table of doublings of P and the sums for all numbers ks"""
    top = max(ks)
    out, _, _ = dbladd(C, top, P, nm)
    head = [f"${nm}$" if e == 1 else f"${e}{nm}$" for e, _, _ in out]
    rows = [["double"] + head, ["point"] + [f"${pt(Q)}$" for _, Q, _ in out]]
    for k in ks:
        rows.append([f"${k}={'+'.join(str(e) for e, _, _ in reversed(out) if k & e)}$"] + ["\\good{\\checkmark}" if k & e else "" for e, _, _ in out])
    return tab(rows, "l" + "c" * len(out), size="\\scriptsize", stretch=1.25, sep="3.2pt", lines=(2,))


def sums(C, k, P, nm):
    _, ch, acc = dbladd(C, k, P, nm)
    first = ch[0][0]
    t = [f"${'' if first == 1 else first}{nm}={pt(C.mul(first, P))}$"]
    for a_, e, tot, Q in ch:
        t.append(f"$+\\,{e}{nm}\\to {tot}{nm}=" + (f"\\mathbf{{{pt(Q)}}}$" if tot == k else f"{pt(Q)}$"))
    return "\\\\[.4mm]".join(t)


OUT["13_dh_table"] = dbl_table(E, (nA, nB), G2, "G")
OUT["13_dh_sums"] = steps(3, [
    ("A: $P_A=121\\cdot G$", sums(E, nA, G2, "G") + f"\\\\[1mm]{green('P_A=' + pt(PA))}"),
    ("B: $P_B=203\\cdot G$", sums(E, nB, G2, "G") + f"\\\\[1mm]{green('P_B=' + pt(PB))}"),
    ("The key: both get the same", f"A: $121\\cdot P_B=121\\cdot{pt(PB)}$\\\\[1mm]$=\\mathbf{{{pt(K)}}}$\\\\[2.5mm]B: $203\\cdot P_A=203\\cdot{pt(PA)}$\\\\[1mm]$=\\mathbf{{{pt(K)}}}$\\\\[1.5mm]{green('K=' + pt(K))}"),
])
OUT["13_dh_first"], R = ecstep(E, G2, G2, ("P", "P"))
assert R == E.mul(2, G2)
OUT["13_dh_2G"] = f"${pt(R)}$"

# a small one for paper: E23(9,17), G = P = (16,5)
a3, b5 = 3, 5
K15 = D.mul(15, P16)
assert D.mul(a3, D.mul(b5, P16)) == K15 == D.mul(b5, D.mul(a3, P16))
OUT["13_small_K"] = f"${pt(K15)}$"

# ------------------------------------------------------------------ encryption
OUT["13_enc"] = steps(3, [
    ("1. B has a key pair", talk([A, Bo], [("B", "A", "$P_B=n_B\\cdot G$", "msg")], {"A": [("message $P_m$, $P_B$", "read")], "B": [("secret $n_B$", "read")]}, gap=3.0) + "\\capt{The message is written as a point $P_m$ of the curve.}"),
    ("2. A hides the message with a mask", talk([A, Bo], [("A", "B", "$C_1$, $C_2$", "msg")], {"A": [("random $k$", "now"), ("$C_1=k\\cdot G$", "now"), ("$C_2=P_m+k\\cdot P_B$", "now")], "B": [("secret $n_B$", "read")]}, gap=3.0) + "\\capt{The mask is $kP_B$. $C_1$ is the clue to remove it.}"),
    ("3. B makes the same mask", talk([A, Bo], [], {"A": [("$k$ is deleted", "old")], "B": [("$n_B\\cdot C_1=k\\cdot P_B$", "good"), ("$C_2-n_BC_1=P_m$", "good")]}, gap=3.0) + "\\capt{$n_B(kG)=k(n_BG)=kP_B$: the same mask.}"),
])
F = Curve(257, 0, -4)
k41, nB1 = 41, 101
PB1, Pm = F.mul(nB1, G2), (112, 26)
C1, mask = F.mul(k41, G2), F.mul(k41, PB1)
C2 = F.add(Pm, mask)
assert PB1 == (197, 167) and C1 == (136, 128) and mask == (68, 84) and C2 == (246, 174) and F.mul(nB1, C1) == mask and F.add(C2, F.neg(mask)) == Pm and F.on(Pm)
OUT["13_enc257_a"] = steps(3, [
    ("B's keys", f"secret $n_B=101$\\\\[1mm]$P_B=101\\cdot(2,2)=\\mathbf{{{pt(PB1)}}}$"),
    ("A: random $k=41$", f"$C_1=kG=41\\cdot(2,2)=\\mathbf{{{pt(C1)}}}$\\\\[1mm]mask $kP_B=41\\cdot{pt(PB1)}={pt(mask)}$"),
    ("A: add the mask", f"$C_2=P_m+kP_B$\\\\[1mm]$={pt(Pm)}+{pt(mask)}=\\mathbf{{{pt(C2)}}}$"),
])
OUT["13_enc257_add"], R = ecstep(F, Pm, mask, ("m", "k"))
assert R == C2
OUT["13_enc257_sub"], R = ecstep(F, C2, F.neg(mask), ("2", "k"))
assert R == Pm
H_ = Curve(751, -1, 188)
Gk, Pmk, PBk, kk = (0, 376), (562, 201), (201, 5), 386
c1, mk_ = H_.mul(kk, Gk), H_.mul(kk, PBk)
c2 = H_.add(Pmk, mk_)
assert c1 == (676, 558) and c2 == (385, 328) and mk_ == (239, 377) and all(H_.on(q) for q in (Gk, Pmk, PBk))
OUT["13_enc751"], R = ecstep(H_, Pmk, mk_, ("m", "k"))
assert R == c2
# small one on E23(9,17): everything is a multiple of G
Pm2, ks = D.mul(2, P16), 3
assert D.add(Pm2, D.mul(15, P16)) == D.mul(17, P16)
OUT["13_small_C2"] = f"${pt(D.mul(17, P16))}$"

# ------------------------------------------------------------------ ECDSA on the curve p = 211 with n = 241 (own example)
n, d, z, k = 241, 121, 100, 57
QA = PA
R57 = E.mul(k, G2)
r = R57[0] % n
g_, ki, krows = al.eea_table(n, k)
s = ki * (z + r * d) % n
assert g_ == 1 and r and s and al.primes(60)[52] == 241
g_, w, srows = al.eea_table(n, s)
u1, u2 = z * w % n, r * w % n
X = E.add(E.mul(u1, G2), E.mul(u2, QA))
assert X == R57 and X[0] % n == r
OUT["13_sign"] = steps(2, [
    ("1. Random $k=57$, point $kG$", f"\\small$57\\cdot G=57\\cdot(2,2)={pt(R57)}$\\\\[1.5mm]$r=x\\bmod n=\\mathbf{{{r}}}$\\\\[1.5mm]\\footnotesize If $r=0$: take another $k$."),
    ("2. $k^{-1}\\bmod n$", eea_tex(krows, n, k, ki).replace("\\small", "\\footnotesize") + f"\\\\[1mm]$57^{{-1}}\\bmod241={krows[-1][5]}" + (f"+241=\\mathbf{{{ki}}}$" if krows[-1][5] < 0 else "$")),
    ("3. $s=k^{-1}(z+r\\cdot d_A)\\bmod n$", f"\\small$={ki}\\,(100+{r}\\cdot121)={ki}\\cdot{z + r * d}$.\\quad ${z + r * d}\\bmod241={(z + r * d) % n}$.\\quad ${ki}\\cdot{(z + r * d) % n}={ki * ((z + r * d) % n)}$,\\enspace mod $241=\\mathbf{{{s}}}$", "raster multicolumn=2"),
])
OUT["13_verify"] = steps(2, [
    ("1. $w=s^{-1}\\bmod n$", eea_tex(srows, n, s, w).replace("\\small", "\\footnotesize") + f"\\\\[1mm]${s}^{{-1}}\\bmod241={srows[-1][5]}" + (f"+241=\\mathbf{{{w}}}$" if srows[-1][5] < 0 else "$")),
    ("2. Two numbers", f"\\small$u_1=z\\cdot w=100\\cdot{w}\\bmod241=\\mathbf{{{u1}}}$\\\\[1.5mm]$u_2=r\\cdot w={r}\\cdot{w}\\bmod241=\\mathbf{{{u2}}}$"),
    ("3. One point", f"\\small$u_1G+u_2Q_A={u1}\\cdot(2,2)+{u2}\\cdot{pt(QA)}={pt(E.mul(u1, G2))}+{pt(E.mul(u2, QA))}=\\mathbf{{{pt(X)}}}$\\\\[1.5mm]$x\\bmod n={r}=r$:\\enspace\\good{{the signature is valid}}", "raster multicolumn=2"),
])
OUT["13_sig"] = f"$(r,s)=({r},\\,{s})$"
z2 = 150
s2 = ki * (z2 + r * d) % n
kk_ = (z - z2) * pow(s - s2, -1, n) % n
dd = (s * k - z) * pow(r, -1, n) % n
assert kk_ == k and dd == d
OUT["13_samek"] = (f"Two messages with $z=100$ and $z'=150$, both signed with $k=57$: $(r,s)=({r},{s})$ and $(r,s')=({r},{s2})$. The same $r$ shows the attacker that $k$ is the same. "
                   f"$k=(z-z')(s-s')^{{-1}}=({z}-{z2})({s}-{s2})^{{-1}}\\bmod241=\\mathbf{{{kk_}}}$, then $d_A=(sk-z)\\,r^{{-1}}\\bmod241=\\mathbf{{{dd}}}$: \\bad{{the private key}}.")

# ------------------------------------------------------------------ home page
OUT["13_card"] = pic(addfig(1, 1, on(1, 1, -.62, 1), on(1, 1, -.15, 1), 2.3, 1.25, .5, (-1.5, 3.0, -4.3, 4.3), "south east", "south", "south east", "north east")[0])
