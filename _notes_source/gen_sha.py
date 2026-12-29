"""Pictures of topic 07 (SHA-512), drawn from a real run of the algorithm."""
import hashlib

import algos as al
from figs import Grid, bitrow, pic, steps, tab

OUT = {}
ABC = al.sha512_trace(b"abc")
CBC = al.sha512_trace(b"cbc")
R = ABC["blocks"][0]["rounds"]
W = ABC["blocks"][0]["W"]
NAMES = "abcdefgh"


def h64(v, sep="\\,"):
    s = f"{v:016x}"
    return "\\texttt{" + sep.join(s[i:i + 4] for i in range(0, 16, 4)) + "}"


# ------------------------------------------------------------------ 1 the idea
def machine():
    b = ["\\node[draw=c-head,fill=c-head,text=white,rounded corners=1mm,minimum width=2.5cm,minimum height=3.0cm,align=center,font=\\bfseries](m) at (0,0){SHA-512\\\\[1mm]{\\footnotesize\\mdseries a fixed recipe,}\\\\{\\footnotesize\\mdseries no key}};\n"]
    data = [("abc", b"abc", "3 letters"), ("cbc", b"cbc", "one letter changed"), ("aaaa\\dots{}a", b"a" * 1000000, "1\\,000\\,000 letters")]
    for i, (show, msg, note) in enumerate(data):
        y = 1.0 - i
        d = hashlib.sha512(msg).hexdigest()
        b.append(f"\\node[tag=c-read,anchor=east,minimum width=2.1cm](i{i}) at (-2.0,{y}){{\\textbf{{{show}}}}};\n\\node[tiny,text=c-mute,anchor=north] at ([yshift=.2mm]i{i}.south){{{note}}};\n")
        b.append(f"\\draw[msgread] (i{i}.east)--(-1.27,{y});\n\\draw[msgok] (1.27,{y})--(2.0,{y});\n")
        b.append(f"\\node[tag=c-good,anchor=west](o{i}) at (2.05,{y}){{\\texttt{{{d[:16]}\\dots{{}}{d[-12:]}}}}};\n")
    b.append("\\node[small,text=c-read] at (-3.1,1.75){\\textbf{message}: any length};\n\\node[small,text=c-good] at (4.5,1.75){\\textbf{hash value}: always 512 bits = 128 hex digits};\n")
    return pic("".join(b))


OUT["07_machine"] = machine()


# ------------------------------------------------------------------ 2 the words and the small operations
def sizes():
    b = []
    b.append("\\draw[draw=c-head,fill=c-soft] (0,0) rectangle (16,.55);\n")
    for i in range(16):
        b.append(f"\\draw[draw=c-line] ({i},0)--({i},.55);\n\\node[tiny] at ({i + .5},.275){{$W_{{{i}}}$}};\n")
    b.append("\\draw[draw=c-now,line width=1.2pt,fill=c-nowbg] (0,0) rectangle (1,.55);\\node[tiny] at (.5,.275){$W_0$};\n")
    b.append("\\draw[{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]},c-head] (0,.80)--(16,.80) node[midway,fill=white,small,text=c-head]{\\textbf{1 block} = 1024 bits = 16 words = 128 letters};\n")
    b.append("\\draw[c-now,line width=.6pt] (0,0)--(1.5,-.75) (1,0)--(14.5,-.75);\n")
    for i in range(8):
        x = 1.5 + i * 13 / 8
        b.append(f"\\draw[draw=c-now,fill={'c-nowbg' if i else 'c-goodbg'}] ({x:.3f},-1.3) rectangle ({x + 13 / 8:.3f},-.75);\n\\node[small] at ({x + 13 / 16:.3f},-1.025){{\\texttt{{{'61 62 63 80 00 00 00 00'.split()[i]}}}}};\n")
    b.append("\\node[small,anchor=west] at (14.6,-1.02){\\textbf{1 word}};\n\\node[small,anchor=north,text=c-mute] at (8,-1.32){= 64 bits = 8 bytes = 16 hex digits};\n")
    return pic("".join(b))


OUT["07_sizes"] = sizes()


def hextable():
    g = Grid(1.02, .44, "\\footnotesize\\ttfamily")
    for i in range(16):
        g.cell(0, i, f"{i:X}", "c-readbg", None, True)
        g.cell(1, i, f"{i:04b}")
    g.text(0, -.75, "hex", "c-mute", True, "\\footnotesize", "east")
    g.text(1, -.75, "bits", "c-mute", True, "\\footnotesize", "east")
    return g.tex()


OUT["07_hex"] = hextable()

X8, Y8 = "10110010", "01101100"


def op2(sym, f):
    r = "".join(f(a, b) for a, b in zip(X8, Y8))
    return bitrow(X8, left="$x$") + "\\\\[.6mm]" + bitrow(Y8, left=f"{sym}\\enspace$y$") + "\\\\[.6mm]" + bitrow(r, {i: "c-goodbg" for i, c in enumerate(r) if c == "1"}, left="$=$")


def move(kind, n):
    x = X8
    if kind == "rotr":
        r = x[-n:] + x[:-n]
        fills = {i: "c-nowbg" for i in range(n)}
    else:
        r = "0" * n + x[:-n]
        fills = {i: "c-badbg" for i in range(n)}
    top = bitrow(x, {i: "c-nowbg" if kind == "rotr" else "c-badbg" for i in range(8 - n, 8)}, left="$x$")
    return top + "\\\\[.6mm]" + bitrow(r, fills, left="$=$")


def addition():
    a, b = int(X8, 2), int(Y8, 2)
    s = (a + b) % 256
    return bitrow(X8, left="$x$") + "\\\\[.6mm]" + bitrow(Y8, left="$+$\\enspace$y$") + "\\\\[.6mm]" + bitrow(f"{s:08b}", {i: "c-goodbg" for i, c in enumerate(f"{s:08b}") if c == "1"}, left="$=$")


assert (int(X8, 2) + int(Y8, 2)) % 256 == 30
OUT["07_ops"] = steps(3, [
    ("AND: both must be 1", op2("AND", lambda a, b: "1" if a == b == "1" else "0")),
    ("XOR $\\xor$: 1 if they are different", op2("$\\xor$", lambda a, b: "1" if a != b else "0")),
    ("NOT: turn every bit around", bitrow(X8, left="$x$") + "\\\\[.6mm]" + bitrow("".join("10"[int(c)] for c in X8), left="$=$")),
    ("ROTR$^3(x)$: rotate right by 3", move("rotr", 3) + "\\capt{What falls out on the right \\now{comes back} on the left.}"),
    ("SHR$^3(x)$: shift right by 3", move("shr", 3) + "\\capt{What falls out on the right is \\bad{lost}. Zeros come in.}"),
    ("$+$ with a limit (here 8 bits)", addition() + "\\capt{$178+108=286$, and $286-256=\\mathbf{30}$: the carry on the left is thrown away.}"),
])


# ------------------------------------------------------------------ 4 the whole picture
def whole():
    b = []
    b.append("\\draw[draw=c-read,fill=c-readbg] (0,3.0) rectangle (8.2,3.6);\\node[small] at (4.1,3.3){\\textbf{message}, $L$ bits};\n")
    b.append("\\draw[draw=c-now,fill=c-nowbg] (8.2,3.0) rectangle (11.4,3.6);\\node[small] at (9.8,3.3){\\texttt{1000\\dots{}0}};\n")
    b.append("\\draw[draw=c-good,fill=c-goodbg] (11.4,3.0) rectangle (13.2,3.6);\\node[small] at (12.3,3.3){$L$};\n")
    b.append("\\node[lab] at (9.8,3.95){\\textbf{1} padding};\\node[lab] at (12.3,3.95){\\textbf{2} length, 128 bits};\n")
    xs = [0, 4.4, 8.8]
    for i, x in enumerate(xs):
        nm = ["$M_1$", "$M_2$", "$M_N$"][i]
        b.append(f"\\draw[draw=c-head,fill=c-soft] ({x},1.75) rectangle ({x + 4.4},2.35);\\node[small] at ({x + 2.2},2.05){{{nm}\\enspace 1024 bits}};\n")
        b.append(f"\\draw[msgold] ({x + 2.2},1.75)--({x + 2.2},1.13);\n")
        b.append(f"\\node[draw=c-head,fill=c-head,text=white,font=\\bfseries,minimum width=1.5cm,minimum height=.75cm,rounded corners=.8mm](F{i}) at ({x + 2.2},.72){{F}};\n")
        b.append(f"\\node[circle,draw=c-good,fill=c-goodbg,inner sep=1pt,font=\\small](P{i}) at ({x + 3.65},.72){{$+$}};\n\\draw[msgold,draw=c-head] (F{i})--(P{i});\n")
    b.append("\\node[tag=c-read](iv) at (-.75,.72){$H_0$};\n\\draw[msgold,draw=c-head] (iv)--(F0);\n")
    b.append("\\draw[msgold,draw=c-good] (iv.south) |- (3.65,-.12) -- (P0.south);\n")
    for i in (0, 1):
        nx = f"F{i + 1}"
        lab = "$H_1$" if i == 0 else "$\\dots$"
        b.append(f"\\draw[msgold,draw=c-head] (P{i})--({nx});\n\\node[small,fill=white] at ({xs[i + 1] + .45:.2f},.72){{{lab}}};\n")
        b.append(f"\\draw[msgold,draw=c-good] ({xs[i + 1] + .45:.2f},.48) |- ({xs[i + 1] + 3.65},-.12) -- (P{i + 1}.south);\n")
    b.append("\\node[tag=c-good,anchor=west](hn) at (13.35,.72){$H_N$ = \\textbf{hash}};\n\\draw[msgok] (P2)--(hn);\n")
    b.append("\\node[lab] at (-.75,1.35){\\textbf{3} start values};\n\\node[lab,anchor=west] at (3.05,1.35){\\textbf{4} 80 rounds};\n\\node[lab,anchor=west] at (12.35,1.35){\\textbf{5} add, output};\n")
    return pic("".join(b))


OUT["07_whole"] = whole()


# ------------------------------------------------------------------ 5 padding
def pad_bar(L, width=7.2, labels=True):
    """the message to scale: blocks of 1024 bits"""
    p, total, n = al.sha_padding(L)
    s = width / total
    b = []
    a1, a2, a3 = L * s, (L + p) * s, total * s
    b.append(f"\\draw[draw=c-read,fill=c-readbg] (0,0) rectangle ({a1:.3f},.42);\n\\draw[draw=c-now,fill=c-nowbg] ({a1:.3f},0) rectangle ({a2:.3f},.42);\n"
             f"\\draw[draw=c-good,fill=c-goodbg] ({a2:.3f},0) rectangle ({a3:.3f},.42);\n")
    for i in range(n + 1):
        b.append(f"\\draw[draw=c-ink,line width=1pt] ({i * 1024 * s:.3f},-.08)--({i * 1024 * s:.3f},.50);\n")
    if a1 > .9:
        b.append(f"\\node[small] at ({a1 / 2:.3f},.21){{${L}$}};\n")
    else:
        b.append(f"\\node[small,anchor=south] at ({max(a1 / 2, .25):.3f},.46){{${L}$}};\n")
    if a2 - a1 > .9:
        b.append(f"\\node[small] at ({(a1 + a2) / 2:.3f},.21){{\\textbf{{{p}}}}};\n")
    else:
        b.append(f"\\node[small,anchor=south] at ({(a1 + a2) / 2:.3f},.46){{\\textbf{{{p}}}}};\n")
    if a3 - a2 > .6:
        b.append(f"\\node[small] at ({(a2 + a3) / 2:.3f},.21){{128}};\n")
    else:
        b.append(f"\\node[small,anchor=south] at ({(a2 + a3) / 2:.3f},.46){{128}};\n")
    b.append(f"\\path (0,-.12) rectangle ({width},.86);\n")
    return pic("".join(b)), p, total, n


PAD_CASES = [24, 895, 896, 1000, 1024, 3000]
items = []
for L in PAD_CASES:
    fig, p, total, n = pad_bar(L)
    r = L % 1024
    if r < 896:
        work = f"${L}\\bmod1024={r}$,\\enspace $p=896-{r}=\\mathbf{{{p}}}$" if L >= 1024 else f"$p=896-{L}=\\mathbf{{{p}}}$"
    else:
        work = (f"${L}\\bmod1024={r}$,\\enspace " if L >= 1024 else "") + f"$896-{r}={896 - r}$: not possible, $+1024$: $p=\\mathbf{{{p}}}$"
    items.append((f"$L={L}$ bits", fig + f"\\capt{{{work}\\\\ total ${total}$ bits = \\textbf{{{n} block{'s' if n > 1 else ''}}}}}"))
OUT["07_pad_cases"] = steps(2, items)


def block_abc():
    data = ABC["data"].hex()
    g = Grid(4.05, .52, "\\footnotesize")
    for i in range(16):
        w = data[16 * i:16 * i + 16]
        r, c = divmod(i, 4)
        s = " ".join(w[j:j + 4] for j in range(0, 16, 4))
        fill, txt = None, "\\texttt{" + s.replace(" ", "\\,") + "}"
        if i == 0:
            txt = "\\texttt{\\textcolor{c-read}{\\textbf{6162}}\\,\\textcolor{c-read}{\\textbf{63}}\\textcolor{c-now}{\\textbf{80}}\\,0000\\,0000}"
            fill = "c-readbg!55"
        elif i < 14:
            fill = "c-nowbg!40"
        else:
            fill = "c-goodbg!75"
            if i == 15:
                txt = "\\texttt{0000\\,0000\\,0000\\,00\\textcolor{c-good}{\\textbf{18}}}"
        g.cell(r, c, txt, fill)
        g.text(r, c - .5 + .001, "", None)
        g.raw(f"\\node[tiny,text=c-mute,anchor=north west,inner sep=1pt] at ({(c - .5) * 4.05:.3f},{-(r - .5) * .52:.3f}){{{i}}};\n")
    return g.tex()


OUT["07_block_abc"] = block_abc()


# ------------------------------------------------------------------ 6 buffer
rows = [["register", "prime", "square root, written in hex", "start value $H_0$ (the 16 digits after the point)"]]
for i, p in enumerate(al.primes(8)):
    v = al.SHA_H0[i]
    from math import isqrt
    rows.append([f"\\textbf{{{NAMES[i]}}}", f"$\\sqrt{{{p}}}$", f"\\texttt{{{isqrt(p)}.\\textcolor{{c-now}}{{{v:016x}}}\\dots}}", h64(v)])
OUT["07_h0"] = tab(rows, "c@{\\hspace{8mm}}c@{\\hspace{8mm}}l@{\\hspace{8mm}}l")


# ------------------------------------------------------------------ 7 the 80 rounds and the words W_t
def rounds80():
    b = []
    b.append("\\node[tag=c-head,minimum width=2.0cm,minimum height=4.6cm,fill=c-soft](mi) at (0,-1.6){$M_i$\\\\[1mm]1024 bits\\\\[3mm]\\textbf{message}\\\\\\textbf{schedule}\\\\[1mm]makes\\\\80 words};\n")
    b.append("\\node[tag=c-read,minimum width=4.6cm](h) at (7,1.05){$H_{i-1}$ = \\texttt{a b c d e f g h}};\n")
    ys = [0, -1.05, -2.55, -3.6]
    names = [("round 0", "0"), ("round 1", "1"), ("round $t$", "t"), ("round 79", "79")]
    for y, (t, k) in zip(ys, names):
        b.append(f"\\node[draw=c-head,fill=c-head,text=white,font=\\bfseries\\footnotesize,minimum width=4.6cm,minimum height=.55cm,rounded corners=.6mm](r{k}) at (7,{y}){{{t}}};\n")
        b.append(f"\\draw[msg] (1.12,{y})--node[small,above]{{$W_{{{k}}}$}}(4.6,{y});\n\\draw[msgread] (12.3,{y})--node[small,above]{{$K_{{{k}}}$}}(9.4,{y});\n")
    b.append("\\draw[msgold,draw=c-head] (h)--(r0);\\draw[msgold,draw=c-head] (r0)--(r1);\\draw[msgold,draw=c-head,dashed] (r1)--(rt);\\draw[msgold,draw=c-head,dashed] (rt)--(r79);\n")
    b.append("\\node[circle,draw=c-good,fill=c-goodbg,inner sep=1.5pt,font=\\small](p) at (7,-4.45){$+$};\\draw[msgold,draw=c-head] (r79)--(p);\n")
    b.append("\\draw[msgok] (h.east)--(10.4,1.05)--(10.4,.62) (10.4,.62)--(10.4,-4.45)--(p.east);\n")
    b.append("\\node[tag=c-good](o) at (7,-5.25){$H_i$};\\draw[msgok] (p)--(o);\n")
    b.append("\\node[lab,anchor=west] at (12.45,-1.6){80 fixed\\\\numbers};\n\\node[lab,anchor=west] at (10.5,-4.9){add the input\\\\of round 0 again};\n")
    return pic("".join(b))


OUT["07_rounds80"] = rounds80()


def window(t, show=True, cw=.86, generic=False):
    g = Grid(cw, .55, "\\scriptsize")
    off = {16: "c-nowbg", 15: "c-readbg", 7: "c-nowbg", 2: "c-readbg"}
    for j in range(17):
        k = 16 - j
        lab = (f"$W_{{t-{k}}}$" if k else "$W_t$") if generic else f"$W_{{{t - k}}}$"
        fill = off.get(k, "c-goodbg" if k == 0 else None)
        g.cell(0, j + (.4 if k == 0 else 0), lab if (k in off or k == 0 or not generic) else "", fill, None, k in off or k == 0)
    y = -1.05
    g.raw(f"\\node[circle,draw=c-good,fill=c-goodbg,inner sep=1.2pt,font=\\small](p) at ({16.4 * cw:.3f},{y:.3f}){{$+$}};\n")
    g.raw(f"\\draw[msgok] (p)--({16.4 * cw:.3f},-.29);\n")
    for k, op in ((16, None), (15, "$\\sigma_0$"), (7, None), (2, "$\\sigma_1$")):
        x = (16 - k) * cw
        if op:
            g.raw(f"\\node[draw=c-read,fill=white,rounded corners=.5mm,font=\\footnotesize,inner sep=1.4pt](s{k}) at ({x:.3f},-.62){{{op}}};\n\\draw[line width=.7pt,c-read] ({x:.3f},-.28)--(s{k});\n\\draw[line width=.7pt,c-read] (s{k})--({x:.3f},{y:.3f});\n")
        else:
            g.raw(f"\\draw[line width=.7pt,c-now] ({x:.3f},-.28)--({x:.3f},{y:.3f});\n")
    g.raw(f"\\draw[line width=.9pt,-{{Stealth[length=1.8mm]}},c-mute] (0,{y:.3f})--(p);\n")
    return g.tex()


OUT["07_window"] = window(0, generic=True)


def rot_line(name, x, parts, res):
    """one Sigma: rows of the three rotated words and the XOR"""
    rows = [[f"$x$ = {name}", h64(x)]]
    for t, v in parts:
        rows.append([t, h64(v)])
    rows.append(["XOR", f"\\colorbox{{c-goodbg}}{{{h64(res)}}}"])
    return tab(rows, "r@{\\hspace{2mm}}l", head=False, size="\\scriptsize", rules=False, stretch=1.2, lines=(1, len(rows) - 1))


w15, w16 = W[15], W[16]
s1_15 = al.sigma1(w15)
s1_16 = al.sigma1(w16)
assert W[17] == s1_15 and W[16] == W[0] and W[18] == s1_16
OUT["07_w16"] = steps(3, [
    ("$W_{16}$: look 2, 7, 15, 16 places back", tab([["$\\sigma_1(W_{14})$", "0"], ["$W_9$", "0"], ["$\\sigma_0(W_1)$", "0"], ["$W_0$", h64(W[0])], ["$W_{16}$", f"\\colorbox{{c-goodbg}}{{{h64(W[16])}}}"]],
                                                    "r@{\\hspace{3mm}}l", head=False, rules=False, stretch=1.1, lines=(4,)) + "\\capt{Three of the four are 0.}"),
    ("$W_{17}$ needs $\\sigma_1(W_{15})$", rot_line("$W_{15}$", w15, [("ROTR$^{19}$", al.rotr(w15, 19)), ("ROTR$^{61}$", al.rotr(w15, 61)), ("SHR$^6$", al.shr(w15, 6))], s1_15)
     + "\\capt{$W_{10}=0$, $\\sigma_0(W_2)=0$, $W_1=0$. So $W_{17}=\\sigma_1(W_{15})$.}"),
    ("$W_{18}$ needs $\\sigma_1(W_{16})$", rot_line("$W_{16}$", w16, [("ROTR$^{19}$", al.rotr(w16, 19)), ("ROTR$^{61}$", al.rotr(w16, 61)), ("SHR$^6$", al.shr(w16, 6))], s1_16)
     + "\\capt{$W_{11}=0$, $\\sigma_0(W_3)=0$, $W_2=0$. So $W_{18}=\\sigma_1(W_{16})$.}"),
])
OUT["07_wall"] = tab([["$t$", "$W_t$", "", "$t$", "$W_t$", "", "$t$", "$W_t$"]] + [[str(a), h64(W[a]), "", str(b), h64(W[b]), "", str(c), h64(W[c])] for a, b, c in ((16, 19, 22), (17, 20, 23), (18, 21, 79))],
                     "rl@{\\hspace{6mm}}c@{}rl@{\\hspace{6mm}}c@{}rl")


# ------------------------------------------------------------------ 8 one round
def round_fig():
    w, b = 1.75, []
    X = [i * w for i in range(8)]
    for i, n in enumerate(NAMES):
        b.append(f"\\node[draw=c-head,fill=c-readbg,minimum width=1.5cm,minimum height=.6cm,font=\\bfseries](i{n}) at ({X[i]:.2f},0){{{n}}};\n")
        fill = "c-nowbg" if n in "ae" else "c-soft"
        b.append(f"\\node[draw=c-head,fill={fill},minimum width=1.5cm,minimum height=.6cm,font=\\bfseries](o{n}) at ({X[i]:.2f},-4.9){{{n}}};\n")
    # simple moves
    for s, d in (("a", "b"), ("b", "c"), ("c", "d"), ("e", "f"), ("f", "g"), ("g", "h")):
        b.append(f"\\draw[line width=.8pt,draw=c-mute!65,-{{Stealth[length=1.8mm]}}] (i{s}.south) .. controls +(0,-3.0) and +(0,1.3) .. (o{d}.north);\n")
    b.append(f"\\node[draw=c-now,fill=c-nowbg,rounded corners=1mm,minimum width=4.3cm,align=center,font=\\footnotesize](t1) at ({X[6] + .1:.2f},-2.05){{$\\mathbf{{T_1}}=h+\\mathrm{{Ch}}(e,f,g)+\\Sigma_1(e)+W_t+K_t$}};\n")
    b.append(f"\\node[draw=c-now,fill=c-nowbg,rounded corners=1mm,minimum width=3.2cm,align=center,font=\\footnotesize](t2) at ({X[1]:.2f},-2.05){{$\\mathbf{{T_2}}=\\Sigma_0(a)+\\mathrm{{Maj}}(a,b,c)$}};\n")
    b.append(f"\\node[circle,draw=c-good,fill=c-goodbg,inner sep=1.4pt,font=\\small](pa) at ({X[0]:.2f},-3.75){{$+$}};\n\\node[circle,draw=c-good,fill=c-goodbg,inner sep=1.4pt,font=\\small](pe) at ({X[4]:.2f},-3.75){{$+$}};\n")
    b.append(f"\\draw[msg] (t2.south -| {X[0]:.2f},0)--(pa);\n\\draw[msg] (t1.south) -- ({X[6] + .1:.2f},-3.05) -- ({X[0] + .9:.2f},-3.05) -- (pa);\n\\draw[msg] ({X[4] + .9:.2f},-3.05)--(pe);\n")
    b.append("\\draw[msgok] (pa)--(oa);\n\\draw[msgok] (pe)--(oe);\n")
    b.append(f"\\draw[msgread] (id.south)--({X[3]:.2f},-1.3)--(pe);\n")
    b.append(f"\\node[lab] at ({X[0]:.2f},.62){{in}};\n\\node[lab] at ({X[0]:.2f},-5.5){{out: $T_1+T_2$}};\\node[lab] at ({X[4]:.2f},-5.5){{out: $d+T_1$}};\n")
    b.append(f"\\node[small,text=c-mute] at ({(X[1] + X[3]) / 2:.2f},-5.5){{only moved}};\n\\node[small,text=c-mute] at ({(X[5] + X[7]) / 2:.2f},-5.5){{only moved}};\n")
    return pic("".join(b))


OUT["07_round"] = round_fig()


def ch_fig():
    e, f, g = "11001010", "10110100", "01100111"
    r = f"{al.Ch(int(e, 2), int(f, 2), int(g, 2), 255):08b}"
    ff = {i: "c-goodbg" for i in range(8) if e[i] == "1"}
    gg = {i: "c-readbg" for i in range(8) if e[i] == "0"}
    return (bitrow(e, {i: "c-goodbg" if c == "1" else "c-readbg" for i, c in enumerate(e)}, left="$e$") + "\\\\[.6mm]" + bitrow(f, ff, left="$f$") + "\\\\[.6mm]"
            + bitrow(g, gg, left="$g$") + "\\\\[.6mm]" + bitrow(r, {**ff, **gg}, left="Ch"))


def maj_fig():
    a, b, c = "11001010", "10110100", "01100111"
    r = f"{al.Maj(int(a, 2), int(b, 2), int(c, 2)):08b}"
    fa = lambda x: {i: "c-goodbg" for i in range(8) if x[i] == r[i]}
    return "\\\\[.6mm]".join([bitrow(a, fa(a), left="$a$"), bitrow(b, fa(b), left="$b$"), bitrow(c, fa(c), left="$c$"), bitrow(r, {i: "c-goodbg" for i in range(8)}, left="Maj")])


OUT["07_chmaj"] = steps(2, [
    ("Ch = choose: $e$ is the switch", ch_fig() + "\\capt{$e=1$: take the bit of $f$ (\\good{green}).\\\\ $e=0$: take the bit of $g$ (\\rd{blue}).}"),
    ("Maj = majority: the three bits vote", maj_fig() + "\\capt{Two or three ones: 1.\\enspace Two or three zeros: 0.\\\\ (\\good{Green} = voted with the winner.)}"),
])

r0, r1 = R[0], R[1]


def round_numbers(r):
    a, b, c, d, e, f, g, h = r["before"]
    t1 = tab([["$h$", h64(h)], ["$\\mathrm{Ch}(e,f,g)$", h64(r["Ch"])], ["$\\Sigma_1(e)$", h64(r["S1"])], [f"$W_{{{r['t']}}}$", h64(r["W"])], [f"$K_{{{r['t']}}}$", h64(r["K"])],
              ["sum $T_1$", f"\\colorbox{{c-nowbg}}{{{h64(r['T1'])}}}"]], "r@{\\hspace{3mm}}l", head=False, rules=False, stretch=1.12, lines=(5,))
    t2 = tab([["$\\Sigma_0(a)$", h64(r["S0"])], ["$\\mathrm{Maj}(a,b,c)$", h64(r["Maj"])], ["sum $T_2$", f"\\colorbox{{c-nowbg}}{{{h64(r['T2'])}}}"]], "r@{\\hspace{3mm}}l", head=False, rules=False, stretch=1.12, lines=(2,))
    new = r["after"]
    ae = tab([["new $a=T_1+T_2$", f"\\colorbox{{c-goodbg}}{{{h64(new[0])}}}"], ["new $e=d+T_1$", f"\\colorbox{{c-goodbg}}{{{h64(new[4])}}}"]], "r@{\\hspace{3mm}}l", head=False, rules=False, stretch=1.12)
    return t1, t2, ae


def table_abcdefgh(cols, titles):
    rows = [[""] + titles]
    for i, n in enumerate(NAMES):
        line = [f"\\textbf{{{n}}}"]
        for k, col in enumerate(cols):
            s = h64(col[i])
            if k and n in "ae":
                s = f"\\colorbox{{c-nowbg}}{{{s}}}"
            line.append(s)
        rows.append(line)
    return tab(rows, "c" + "@{\\hspace{8mm}}l" * len(cols))


t1, t2, ae = round_numbers(r0)
OUT["07_round0"] = steps(2, [("$T_1$: five numbers, added", t1), ("$T_2$: two numbers, added", t2 + "\\\\[3mm]" + ae)])
t1, t2, ae = round_numbers(r1)
OUT["07_round1"] = steps(2, [("Round 1: $T_1$", t1), ("Round 1: $T_2$ and the two new values", t2 + "\\\\[3mm]" + ae)])
OUT["07_after"] = table_abcdefgh([r0["before"], r0["after"], r1["after"]], ["start $H_0$", "after round 0", "after round 1"])


# ------------------------------------------------------------------ 9 the end
rows = [["", "start $H_0$", "", "after round 79", "", "sum = $H_1$"]]
B0 = ABC["blocks"][0]
for i, n in enumerate(NAMES):
    rows.append([f"\\textbf{{{n}}}", h64(B0["H_in"][i]), "$+$", h64(R[79]["after"][i]), "$=$", f"\\colorbox{{c-goodbg}}{{{h64(B0['H_out'][i])}}}"])
OUT["07_final"] = tab(rows, "c@{\\hspace{6mm}}l@{\\hspace{3mm}}c@{\\hspace{3mm}}l@{\\hspace{3mm}}c@{\\hspace{3mm}}l")


def avalanche():
    a, b = int(ABC["digest"], 16), int(CBC["digest"], 16)
    diff = f"{a ^ b:0512b}"
    n = diff.count("1")
    assert n == 253
    s, cols = .215, 64
    out = []
    for i, c in enumerate(diff):
        r, k = divmod(i, cols)
        out.append(f"\\fill[{'c-now' if c == '1' else 'c-line!55'}] ({k * s:.3f},{-r * s:.3f}) rectangle ({k * s + s * .84:.3f},{-r * s - s * .84:.3f});\n")
    return pic("".join(out))


OUT["07_avalanche"] = avalanche()


def digest_lines(d):
    return "\\texttt{" + "\\,".join(d[i:i + 16] for i in range(0, 64, 16)) + "}\\\\\\texttt{" + "\\,".join(d[i:i + 16] for i in range(64, 128, 16)) + "}"


OUT["07_digest_abc"] = digest_lines(ABC["digest"])
OUT["07_digest_cbc"] = digest_lines(CBC["digest"])


# ------------------------------------------------------------------ picture on the home page
def card():
    b = ["\\node[tag=c-read](m) at (0,0){\\textbf{abc}};\n\\node[draw=c-head,fill=c-head,text=white,rounded corners=1mm,font=\\bfseries\\footnotesize,minimum height=.9cm](s) at (2.1,0){SHA-512};\n"
         "\\node[tag=c-good](o) at (5.35,0){\\texttt{ddaf35a1\\dots{}a54ca49f}};\n\\draw[msgread] (m)--(s);\\draw[msgok] (s)--(o);\n"]
    return pic("".join(b))


OUT["07_card"] = card()
