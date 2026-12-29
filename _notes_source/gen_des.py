"""Pictures of topic 05 (DES): permutation tables, one round with every bit, S-boxes, round keys, decryption, avalanche."""
import algos as al
from algos import DES_E, DES_IP, DES_P, DES_PC1, DES_PC2, DES_S, DES_SHIFTS, b2h, h2b, inverse_perm, perm, sbox, xorb
from figs import Grid, beside, bitrow, pic, steps, tab
from gen_mod import perm_pic

OUT = {}
NUM = "\\fontsize{4.6}{4.6}\\selectfont"          # the small position numbers
CEN = "baseline=(current bounding box.center)"
TT = "\\footnotesize\\ttfamily"


def arr(t, w=1.15, b=""):
    return pic(f"\\draw[msg] (0,0)--node[small,above]{{{t}}}node[small,below]{{{b or '~'}}}({w},0);\n", CEN)


def six(k):
    """48 bits as eight numbers of 6 bits, the way the handout prints round keys"""
    return "".join(f"{int(k[i:i + 6], 2):02x}" for i in range(0, 48, 6))


def bitgrid(bits, cols, fill=None, nums=None, cw=.46, ch=.44, right=None, left=None, top=None, strike=None, bold=None, line="c-mute!55", rules=()):
    """bits row by row in boxes. fill(r,c) = colour, nums = small position numbers, right/left = a text for every row"""
    g = Grid(cw, ch, TT)
    n = (len(bits) + cols - 1) // cols
    for i, b in enumerate(bits):
        r, c = divmod(i, cols)
        f = fill(r, c) if fill else None
        g.cell(r, c, "", f, line=line)
        dead = strike is not None and c == strike
        g.text(r + (.13 if nums else 0), c + (.1 if nums else 0), str(b), "c-line" if dead else None, bool(bold and bold(r, c)))
        if nums:
            g.text(r - .27, c - .24, str(nums[i]), "c-line" if dead else "c-read", font=NUM)
    if strike is not None:
        g.raw(f"\\draw[c-bad,line width=1pt] ({(strike - .4) * cw:.2f},{.42 * ch:.2f})--({(strike + .4) * cw:.2f},{-(n - .58) * ch:.2f});\n")
    for r in rules:
        g.raw(f"\\draw[c-ink,line width=1.1pt] ({-.5 * cw:.2f},{-(r - .5) * ch:.2f})--({(cols - .5) * cw:.2f},{-(r - .5) * ch:.2f});\n")
    for r in range(n):
        if right:
            g.text(r, cols - .35, right[r], None, False, "\\footnotesize", "west")
        if left:
            g.text(r, -.7, left[r], "c-mute", False, "\\scriptsize", "east")
    if top:
        g.text(-1.0, (cols - 1) / 2, top, "c-head", True, "\\footnotesize")
    return g.tex(CEN)


def hexrows(bits, cols=8):
    """the hex digits of every row"""
    return ["\\texttt{" + "\\,".join(f"{int(bits[i + j:i + j + 4], 2):x}" for j in range(0, cols, 4)) + "}" for i in range(0, len(bits), cols)]


def numtable(t, cols, fill=None, cw=.46, ch=.42, top=None, left=None, right=None, bold=None, rules=()):
    return bitgrid([str(v) for v in t], cols, fill, None, cw, ch, right, left, top, bold=bold, rules=rules).replace("\\ttfamily", "")


# ------------------------------------------------------------------ the whole machine
def overview():
    X = {"p": 0, "ip": 2.35, "r1": 4.6, "r2": 7.05, "d": 8.85, "r16": 10.6, "sw": 12.75, "ii": 14.35, "c": 16.6}
    b = ["\\fill[k1!40,rounded corners=1mm] (1.62,-.72) rectangle (3.08,.95);\\fill[k2!45,rounded corners=1mm] (3.55,-.72) rectangle (11.65,.95);\\fill[k4!45,rounded corners=1mm] (11.95,-.72) rectangle (15.1,.95);\n",
         "\\node[tiny,text=c-mute] at (2.35,.72){phase 1};\\node[tiny,text=c-mute] at (7.6,.72){phase 2: 16 equal rounds};\\node[tiny,text=c-mute] at (13.5,.72){phase 3};\n",
         f"\\node[flow,text width=1.35cm] (p) at ({X['p']},0){{plaintext\\\\64 bits}};\\node[flow] (ip) at ({X['ip']},0){{IP}};\\node[flow] (r1) at ({X['r1']},0){{Round 1}};\\node[flow] (r2) at ({X['r2']},0){{Round 2}};\\node[small] (d) at ({X['d']},0){{$\\cdots$}};"
         f"\\node[flow] (r16) at ({X['r16']},0){{Round 16}};\\node[flow] (sw) at ({X['sw']},0){{swap}};\\node[flow] (ii) at ({X['ii']},0){{IP$^{{-1}}$}};\\node[flow,text width=1.4cm] (c) at ({X['c']},0){{ciphertext\\\\64 bits}};\n",
         "\\draw[msg] (p)--(ip);\\draw[msg] (ip)--(r1);\\draw[msg] (r1)--(r2);\\draw[msg] (r2)--(d);\\draw[msg] (d)--(r16);\\draw[msg] (r16)--(sw);\\draw[msg] (sw)--(ii);\\draw[msg] (ii)--(c);\n",
         "\\node[flow,text width=1.35cm,fill=k5!60] (k) at (0,-3.05){key\\\\64 bits};\\node[flow,fill=k5!60] (pc) at (2.35,-3.05){PC-1};\\draw[msgread] (k)--(pc);\n"]
    prev = "pc"
    for n, x, i in (("s1", X["r1"], "1"), ("s2", X["r2"], "2"), ("s16", X["r16"], "16")):
        b.append(f"\\node[flow,fill=k5!60] ({n}) at ({x},-3.05){{shift}};\\node[flow,fill=k5!60] (q{n}) at ({x},-1.95){{PC-2}};\\draw[msgread] ({n})--(q{n});\\draw[msgread] (q{n})--node[small,right,text=c-read]{{$K_{{{i}}}$}}(r{i});\n")
        if n == "s16":
            b.append(f"\\node[small] (dd) at ({X['d']},-3.05){{$\\cdots$}};\\draw[msgread] ({prev})--(dd);\\draw[msgread] (dd)--({n});\n")
        else:
            b.append(f"\\draw[msgread] ({prev})--({n});\n")
        prev = n
    b.append("\\node[small,anchor=south,text=c-read] at (3.42,-3.02){56};\\node[small,anchor=west,text=c-mute] at (11.6,-1.95){every round key has 48 bits};\n")
    return pic("".join(b))


OUT["05_overview"] = overview()

# ------------------------------------------------------------------ permutation tables
x1 = perm("1011", [2, 1, 4, 3])
assert x1 == "0111" and perm("abcd", [3, 4, 2, 1]) == "cdba" and inverse_perm([3, 4, 2, 1]) == [4, 3, 1, 2] and inverse_perm([2, 1, 4, 3]) == [2, 1, 4, 3]
OUT["05_small"] = steps(3, [
    ("$P=(2,1,4,3)$", perm_pic([2, 1, 4, 3], "1011", hot=(1, 2, 3, 4)) + "\\capt{$1011\\to0111$. Here $P^{-1}=P$.}"),
    ("$P_1=(3,4,2,1)$", perm_pic([3, 4, 2, 1], "abcd", names=("$x$", "$P_1$", "$x'$"), hot=(1, 2, 3, 4)) + "\\capt{First place takes number 3: that is c.}"),
    ("Back with $P_1^{-1}=(4,3,1,2)$", perm_pic([4, 3, 1, 2], "cdba", names=("$x'$", "$P_1^{-1}$", "$x$"), hot=(1, 2, 3, 4)) + "\\capt{We get abcd again.}"),
])

PT, KEY, CT = "02468aceeca86420", "0f1571c947d9e859", "da02ce3a89ecac3b"
COL = {1: "k3", 2: "k1", 3: "k6", 4: "k2", 5: "k7", 6: "k5", 7: "c-line!75", 8: "k4"}
IPCOL = [2, 4, 6, 8, 1, 3, 5, 7]
assert all(DES_IP[8 * r + j] == 8 * (7 - j) + IPCOL[r] for r in range(8) for j in range(8))      # every row of IP is one column, read upwards


def ip_pic(hexv):
    b = h2b(hexv)
    o = perm(b, DES_IP)
    left = bitgrid(b, 8, lambda r, c: COL[c + 1], list(range(1, 65)), .52, .47, hexrows(b))
    right = bitgrid(o, 8, lambda r, c: COL[IPCOL[r]], DES_IP, .52, .47, hexrows(o), [f"column {IPCOL[r]}" for r in range(8)], rules=(4,))
    return beside(left, arr("IP", 1.25, "read upwards"), right, sep="\\hspace{2.5mm}"), o


OUT["05_ip"], ip0 = ip_pic(PT)
assert b2h(ip0) == "5a005a003cf03c0f"
OUT["05_iptab"] = beside(numtable(DES_IP, 8, lambda r, c: "c-nowbg" if (r, c) == (0, 0) else None, top="IP", cw=.56, bold=lambda r, c: (r, c) == (0, 0), rules=(4,)),
                         numtable(inverse_perm(DES_IP), 8, lambda r, c: "c-goodbg" if (r, c) == (7, 1) else None, top="IP$^{-1}$", cw=.56, bold=lambda r, c: (r, c) == (7, 1)), sep="\\hspace{16mm}")
assert DES_IP[0] == 58 and inverse_perm(DES_IP)[57] == 1 and divmod(57, 8) == (7, 1)

# ------------------------------------------------------------------ one round
OUT["05_round"] = pic("""
\\node[flow,fill=k1,minimum width=2.7cm] (L) at (0,0){$L_{i-1}$ (32 bits)};\\node[flow,fill=k2,minimum width=2.7cm] (R) at (5,0){$R_{i-1}$ (32 bits)};
\\draw[c-name,dashed,rounded corners=1mm,line width=.9pt] (2.95,-.75) rectangle (7.05,-4.95);\\node[font=\\large\\bfseries,text=c-name] at (3.3,-1.1){$F$};
\\node[flow,minimum width=2.4cm] (E) at (5,-1.3){\\textbf{1.} E: 32 $\\to$ 48};\\node[circle,draw=c-head,line width=.8pt,inner sep=1pt,fill=white] (X) at (5,-2.3){$\\oplus$};\\node[small,anchor=east] at (4.65,-2.3){\\textbf{2.}};
\\node[flow,minimum width=2.4cm] (S) at (5,-3.3){\\textbf{3.} S-boxes: 48 $\\to$ 32};\\node[flow,minimum width=2.4cm] (P) at (5,-4.4){\\textbf{4.} P: 32 $\\to$ 32};
\\node[circle,draw=c-head,line width=.8pt,inner sep=1pt,fill=white] (Y) at (5,-5.55){$\\oplus$};
\\node[flow,fill=k2,minimum width=2.7cm] (L1) at (0,-6.7){$L_i=R_{i-1}$};\\node[flow,fill=k4,minimum width=2.7cm] (R1) at (5,-6.7){$R_i$};
\\draw[msg] (R)--(E);\\draw[msg] (E)--(X);\\draw[msg] (X)--(S);\\draw[msg] (S)--(P);\\draw[msg] (P)--(Y);\\draw[msg] (Y)--(R1);
\\draw[msg] (L.south)--(0,-5.55)--(Y);\\draw[msgok] (4.1,-.36)--(4.1,-.55)--(2.2,-.55)--(2.2,-6.1)--(0,-6.1)--(L1);
\\node[flow,fill=k5!60] (C) at (9.6,0){$C_{i-1}$ (28)};\\node[flow,fill=k5!60] (D) at (12.6,0){$D_{i-1}$ (28)};
\\node[flow] (sc) at (9.6,-1.15){shift left};\\node[flow] (sd) at (12.6,-1.15){shift left};\\node[flow] (pc) at (11.1,-2.3){PC-2: 56 $\\to$ 48};
\\node[flow,fill=k5!60] (C1) at (9.6,-6.7){$C_i$};\\node[flow,fill=k5!60] (D1) at (12.6,-6.7){$D_i$};
\\draw[msgread] (C)--(sc);\\draw[msgread] (D)--(sd);\\draw[msgread] (sc)--(pc);\\draw[msgread] (sd)--(pc);\\draw[msgread] (pc)--(X);\\node[small,text=c-read,anchor=south] at (7.68,-2.3){$K_i$};\\node[small,text=c-read,anchor=north] at (7.68,-2.32){48 bits};
\\draw[msgread] (sc.west)--(8.3,-1.15)--(8.3,-5.8)--(9.6,-5.8)--(C1);\\draw[msgread] (sd.east)--(13.9,-1.15)--(13.9,-5.8)--(12.6,-5.8)--(D1);
""")
OUT["05_xor"] = tab([["$a$", "0", "0", "1", "1"], ["$b$", "0", "1", "0", "1"], ["$a\\oplus b$", "\\textbf{0}", "\\textbf{1}", "\\textbf{1}", "\\textbf{0}"]], "l|cccc", head=False, size="\\small", lines=(2,))
assert xorb("110101010", "101010101") == "011111111"

# E
EC = {0: "k1", 5: "c-nowbg"}
OUT["05_Etab"] = numtable(DES_E, 6, lambda r, c: EC.get(c), cw=.56, right=[f"$\\to$ S$_{r + 1}$" for r in range(8)], bold=lambda r, c: c in EC)


def expand_pic(hexr, nums=True):
    """32 bits in rows of 4, then 48 bits in rows of 6: the outer bits come from the neighbours"""
    R = h2b(hexr)
    e = perm(R, DES_E)
    left = bitgrid(R, 4, lambda r, c: {0: "c-nowbg", 3: "k1"}.get(c), list(range(1, 33)) if nums else None, .56, .47,
                   left=[f"\\normalsize\\texttt{{{hexr[r]}}}" for r in range(8)])
    right = bitgrid(e, 6, lambda r, c: EC.get(c), DES_E if nums else None, .56, .47, [f"$\\to$ S$_{r + 1}$" for r in range(8)])
    return beside(left, arr("E", 1.1), right, sep="\\hspace{4mm}"), e


def hexline(bits, cw=.3):
    """a long bit string in groups of 4 with the hex digit under every group"""
    n = len(bits) // 4
    g = Grid(cw, .42, TT)
    for i, b in enumerate(bits):
        c = i + .55 * (i // 4)
        g.cell(0, c, b, "c-soft", line="c-mute!55")
    for k in range(n):
        g.text(1.05, 4 * k + 1.5 + .55 * k, f"{int(bits[4 * k:4 * k + 4], 2):x}", "c-good", True, "\\small\\ttfamily")
    return g.tex()


OUT["05_Eabc"], e1 = expand_pic("abcdef9a")
assert b2h(e1) == "557e5bf5fcf5"
OUT["05_Eabchex"] = hexline(e1)
R7 = h2b("12345678")
e7 = perm(R7, DES_E)
assert DES_E[26] == 18 and R7[17] == "1" == e7[26]
OUT["05_bit27"] = beside(bitgrid(R7, 8, lambda r, c: "c-goodbg" if 8 * r + c == 17 else None, list(range(1, 33)), .56, .47, hexrows(R7), bold=lambda r, c: 8 * r + c == 17),
                         numtable(DES_E, 6, lambda r, c: "c-goodbg" if 6 * r + c == 26 else None, cw=.56, ch=.4, bold=lambda r, c: 6 * r + c == 26, right=[f"\\scriptsize\\muted{{places {6 * r + 1}--{6 * r + 6}}}" for r in range(8)]), sep="\\hspace{14mm}")
OUT["05_E89"], e5 = expand_pic("89abcdef")
assert [e5[i:i + 6] for i in range(0, 48, 6)] == ["110001", "010011", "110101", "010111", "111001", "011011", "111101", "011111"]


# ------------------------------------------------------------------ S-boxes
def sbox_tab(i, row=None, col=None, cw=.47, ch=.42, font=None):
    g = Grid(cw, ch, font or "\\footnotesize")
    g.cell(-1, -1, f"S$_{i}$", "c-head!12", None, True)
    for c in range(16):
        g.cell(-1, c, str(c), "k1" if c == col else "c-head!6", None if c == col else "c-mute", c == col)
    for r in range(4):
        g.cell(r, -1, str(r), "c-nowbg" if r == row else "c-head!6", None if r == row else "c-mute", r == row)
        for c in range(16):
            hit = (r, c) == (row, col)
            g.cell(r, c, str(DES_S[i - 1][r][c]), "c-goodbg" if hit else "c-nowbg!45" if r == row else "k1!45" if c == col else None, "c-good" if hit else None, hit)
    if row is not None:
        g.frame(row, col, "c-good", 1.5)
    return g.tex(CEN)


def sbox_pic(i, s6):
    """six bits -> row and column -> the number in the table -> four bits"""
    r, c, v, out = sbox(i, s6)
    g = Grid(.46, .5, "\\small\\ttfamily")
    for k, b in enumerate(s6):
        g.cell(0, k, b, "c-nowbg" if k in (0, 5) else "k1", None, True, line="c-mute")
    g.raw(f"\\draw[c-now,line width=.9pt] (0,.3)--(0,.55)--({5 * .46:.2f},.55)--({5 * .46:.2f},.3);\\node[small,anchor=south,text=c-now] at ({2.5 * .46:.2f},.56){{\\textbf{{row}} ${s6[0] + s6[5]}_2=\\mathbf{{{r}}}$}};\n"
          f"\\draw[c-read,line width=.9pt] ({.62 * .46:.2f},-.3)--({.62 * .46:.2f},-.42)--({4.38 * .46:.2f},-.42)--({4.38 * .46:.2f},-.3);\\node[small,anchor=north,text=c-read] at ({2.5 * .46:.2f},-.45){{\\textbf{{column}} ${s6[1:5]}_2=\\mathbf{{{c}}}$}};\n")
    res = pic(f"\\node[small,anchor=west] at (0,0){{$\\to\\ {v}=\\good{{{out}}}$}};\n", CEN).replace("$\\to\\ " + str(v) + "=\\good{" + out + "}$", f"$\\to$ {v} = \\good{{\\texttt{{{out}}}}}")
    return beside(g.tex(CEN), sbox_tab(i, r, c), res, sep="\\hspace{3mm}")


for i, s6, want in ((1, "101110", "1011"), (1, "011001", "1001"), (4, "011001", "0001"), (1, "110001", "0101"), (2, "101101", "0100"), (2, "100010", "1110")):
    assert sbox(i, s6)[3] == want
    OUT[f"05_s{i}_{s6}"] = sbox_pic(i, s6)
OUT["05_allS"] = "\\\\[1.5mm]".join(sbox_tab(a, cw=.44, ch=.35, font="\\scriptsize") + "\\hspace{6mm}" + sbox_tab(a + 1, cw=.44, ch=.35, font="\\scriptsize") for a in (1, 3, 5, 7))


def split6(hexv, mark):
    """48 bits cut into eight groups of six; group `mark` is orange"""
    b = h2b(hexv)
    g = Grid(.31, .44, TT)
    for k in range(12):
        g.text(-1.05, 4 * k + 1.5 + .7 * ((4 * k + 1.5) // 6), hexv[k], "c-read", True, "\\small\\ttfamily")
    for i, v in enumerate(b):
        k = i // 6
        g.cell(0, i + .7 * k, v, "c-nowbg" if k + 1 == mark else "c-soft", None, k + 1 == mark, line="c-mute!55")
    for k in range(8):
        g.text(1.0, 6 * k + 2.5 + .7 * k, f"S$_{k + 1}$", "c-now" if k + 1 == mark else "c-mute", k + 1 == mark, "\\footnotesize")
    return g.tex()


OUT["05_res12"] = split6("12dcbd560abc", 2)
OUT["05_res56"] = split6("56234112abcd", 2)
assert [h2b("12dcbd560abc")[i:i + 6] for i in range(0, 48, 6)] == ["000100", "101101", "110010", "111101", "010101", "100000", "101010", "111100"]


def stable(x):
    """all eight S-boxes for 48 bits"""
    rows = [["S-box", "six bits", "row", "column", "number", "four bits"]]
    for k in range(8):
        s = x[6 * k:6 * k + 6]
        r, c, v, o = sbox(k + 1, s)
        rows.append([f"S$_{k + 1}$", f"\\texttt{{\\now{{{s[0]}}}\\rd{{{s[1:5]}}}\\now{{{s[5]}}}}}", f"\\now{{{r}}}", f"\\rd{{{c}}}", str(v), f"\\good{{\\texttt{{{o}}}}}"])
    return tab(rows, "lccccc", size="\\small", stretch=1.08)


x6 = h2b("12dcbd560abc")
s6out = "".join(sbox(k + 1, x6[6 * k:6 * k + 6])[3] for k in range(8))
assert b2h(s6out) == "d412f935" and b2h(perm(s6out, DES_P)) == "37c4acb2"
OUT["05_res12all"] = stable(x6)


# ------------------------------------------------------------------ permutation P and other tables of numbers
def perm_grid(bits, table, incol, outcol, name, hot=(0,), cw=.5, ch=.47, hexout=True, tabhead=None, inrules=(), hexin=True):
    """input with position numbers, the table, the result; the first places are coloured"""
    out = perm(bits, table)
    src = {table[h] - 1: h for h in hot}
    cs = ["c-nowbg", "k1", "k2", "k5"]
    a = bitgrid(bits, incol, lambda r, c: cs[src[r * incol + c] % 4] if r * incol + c in src else None, list(range(1, len(bits) + 1)), cw, ch, hexrows(bits, incol) if hexin else None, top="before", rules=inrules)
    t = numtable(table, outcol, lambda r, c: cs[(r * outcol + c) % 4] if r * outcol + c in hot else None, cw=cw, ch=ch, top=tabhead or name)
    o = bitgrid(out, outcol, lambda r, c: cs[(r * outcol + c) % 4] if r * outcol + c in hot else None, None, cw, ch, hexrows(out, outcol) if hexout else None, top="after")
    return beside(a, t, "$\\to$", o, sep="\\hspace{2.5mm}"), out


BS = h2b("ACDBFA49")
OUT["05_P1"], pbs = perm_grid(BS, DES_P, 8, 8, "P", (0, 1, 2, 3), .47)
assert b2h(pbs) == "bdfd0bd0"
PI = inverse_perm(DES_P)
OUT["05_P1back"], back = perm_grid(pbs, PI, 8, 8, "P$^{-1}$", (0, 1, 2, 3), .47)
assert back == BS and PI[:4] == [9, 17, 23, 31]
OUT["05_P6"], _ = perm_grid(s6out, DES_P, 8, 8, "P", (0, 1, 2, 3), .47)
assert DES_P[12] == 5       # place 13 takes bit 5, the first bit of S2
OUT["05_P5"] = numtable(DES_P, 8, lambda r, c: "c-goodbg" if 8 * r + c == 12 else None, cw=.56, bold=lambda r, c: 8 * r + c == 12)


# ------------------------------------------------------------------ round 1 of the textbook example with every bit
def f_pic(R, K):
    """E(R), K, the XOR and the S-boxes: eight lines, one for every S-box"""
    f = al.des_f(R, K)
    g = Grid(.36, .46, TT)
    xs = {"E": 0, "K": 7.2, "X": 14.4}
    for r in range(8):
        for nm, bits in (("E", f["E"]), ("K", K), ("X", f["X"])):
            for c in range(6):
                fl = {"E": EC.get(c), "K": "k5!60", "X": "c-nowbg" if c in (0, 5) else "k1"}[nm]
                g.cell(r, xs[nm] + c, bits[6 * r + c], fl, None, nm == "X", line="c-mute!55")
        rr, cc, v, o = f["S"][r]
        g.text(r, 21.6, f"S$_{r + 1}$", "c-head", True, "\\footnotesize")
        g.text(r, 23.6, str(rr), "c-now", True, "\\footnotesize")
        g.text(r, 26.0, str(cc), "c-read", True, "\\footnotesize")
        g.text(r, 28.6, str(v), None, False, "\\footnotesize")
        for c in range(4):
            g.cell(r, 30.6 + c, o[c], "c-goodbg", "c-good", True, line="c-mute!55")
        g.text(r, -.9, str(r + 1), "c-mute", font="\\scriptsize")
    g.text(3.5, 6.1, "$\\oplus$", None, False, "\\large")
    g.text(3.5, 13.3, "$=$", None, False, "\\large")
    for c, t in ((2.5, "E$(R_0)$"), (9.7, "$K_1$"), (16.9, "together"), (23.6, "row"), (26, "col."), (28.6, "number"), (32.1, "output")):
        g.text(-1.05, c, t, "c-head", True, "\\footnotesize")
    return g.tex(), f


L0, R0 = ip0[:32], ip0[32:]
_, keys = al.des_keys(KEY)
K1 = keys[0]["K"]
assert six(K1) == "1e030f03080d2930" and b2h(K1) == "7833c320da70"
OUT["05_r1E"], _e = expand_pic(b2h(R0))
OUT["05_r1F"], F1 = f_pic(R0, K1)
OUT["05_r1P"], fp = perm_grid(F1["Sout"], DES_P, 8, 8, "P", (0, 1, 2, 3), .47)
R1 = xorb(L0, fp)
assert fp == F1["out"] and b2h(R1) == "bad22845" and b2h(fp) == "e0d27245"


def xrows(rows, cw=.36):
    """bit strings below each other with names and hex values; the last one is the result"""
    g = Grid(cw, .46, TT)
    n = len(rows[0][1])
    for r, (nm, bits) in enumerate(rows):
        last = r == len(rows) - 1
        for i, b in enumerate(bits):
            g.cell(r + (.25 if last else 0), i + .4 * (i // 4), b, "c-goodbg" if last else "c-soft", "c-good" if last else None, last, line="c-mute!55")
        g.text(r + (.25 if last else 0), -1, nm, None, True, "\\footnotesize", "east")
        g.text(r + (.25 if last else 0), n + .4 * (n // 4) + .1, f"\\texttt{{{b2h(bits)}}}", "c-good" if last else None, last, "\\footnotesize", "west")
    return g.tex()


OUT["05_r1X"] = xrows([("$L_0$", L0), ("$\\oplus$ F$(R_0,K_1)$", fp), ("$=R_1$", R1)])

# ------------------------------------------------------------------ from S-box to S-box
INVP = inverse_perm(DES_P)


def reach(s):
    """[(output bit, place after P, [S-boxes of the next round])]"""
    return [(b, INVP[b - 1], [j // 6 + 1 for j, v in enumerate(DES_E) if v == INVP[b - 1]]) for b in range(4 * s - 3, 4 * s + 1)]


assert reach(3) == [(9, 24, [6, 7]), (10, 16, [4, 5]), (11, 30, [8]), (12, 6, [2])]
assert reach(1) == [(1, 9, [2, 3]), (2, 17, [4, 5]), (3, 23, [6]), (4, 31, [8])]
assert all(len({x for _, _, l in reach(s) for x in l}) == 6 for s in range(1, 9))      # always six different S-boxes
cs = ["c-nowbg", "k1", "k2", "k5"]
hot = {v[1]: cs[i] for i, v in enumerate(reach(3))}
b = ["\\node[flow,fill=c-head!14] (s) at (0,-1.35){S$_3$};\n"]
for i, (bit, place, l) in enumerate(reach(3)):
    y = -.9 * i
    b.append(f"\\node[flow,fill={cs[i]}] (a{i}) at (2.3,{y}){{bit {bit}}};\\node[flow,fill={cs[i]}] (p{i}) at (5.1,{y}){{place {place}}};\\node[flow,fill={cs[i]}] (e{i}) at (8.1,{y}){{{' and '.join(f'S$_{x}$' for x in l)}}};\n"
             f"\\draw[msg] (s)--(a{i}.west);\\draw[msg] (a{i})--node[small,above]{{P}}(p{i});\\draw[msg] (p{i})--node[small,above]{{E}}(e{i});\n")
OUT["05_reach3"] = beside(pic("".join(b), CEN), numtable(DES_E, 6, lambda r, c: hot.get(DES_E[6 * r + c]), cw=.54, ch=.4, right=[f"S$_{r + 1}$" for r in range(8)], bold=lambda r, c: DES_E[6 * r + c] in hot, top="E table"), sep="\\hspace{8mm}")
rows = [["from"] + [f"output bit {k}" for k in (1, 2, 3, 4)]]
for s in range(1, 9):
    rows.append([f"S$_{s}$"] + [f"{p} $\\to$ " + ", ".join(f"S$_{x}$" for x in l) for _, p, l in reach(s)])
OUT["05_reachall"] = tab(rows, "lllll", size="\\footnotesize", stretch=1.08)
g = Grid(1.75, .55, "\\small")
for k in range(6):
    g.cell(0, k, f"$b_{k + 1}$", "c-line!60" if k in (0, 1, 4, 5) else "k2", None, True)
for a, t, c in ((0, "end bits: shared\\\\with the S-box before", "c-mute"), (2, "middle bits:\\\\only this S-box", "c-good"), (4, "end bits: shared\\\\with the next S-box", "c-mute")):
    x0, x1 = (a - .45) * 1.75, (a + 1.45) * 1.75
    g.raw(f"\\draw[{c},line width=.8pt] ({x0:.2f},-.36)--({x0:.2f},-.48)--({x1:.2f},-.48)--({x1:.2f},-.36);\\node[small,anchor=north,text={'c-good' if a == 2 else 'c-ink'}] at ({(x0 + x1) / 2:.2f},-.5){{{t}}};\n")
# an output bit that reaches two S-boxes is an end bit there (columns 1, 2, 5, 6 of E), one that reaches a single S-box is a middle bit (columns 3, 4)
for sb in range(1, 9):
    kinds = [len(l) for _, _, l in reach(sb)]
    assert sorted(kinds) == [1, 1, 2, 2]
    assert all((len(l) == 1) == all(j % 6 in (2, 3) for j, v in enumerate(DES_E) if v == pl) for _, pl, l in reach(sb))
OUT["05_middle"] = g.tex()

# ------------------------------------------------------------------ round keys
KC = {1: "k1", 2: "k2", 3: "k5", 4: "k4", 5: "k6", 6: "k7", 7: "k3"}
assert all(DES_PC1[i] == v for i, v in enumerate([57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18, 10, 2, 59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36]))


def pc1_pic(hexk, nums=True):
    k = h2b(hexk)
    o = perm(k, DES_PC1)

    def src(i):
        return KC[(DES_PC1[i] - 1) % 8 + 1]
    a = bitgrid(k, 8, lambda r, c: KC.get(c + 1), list(range(1, 65)) if nums else None, .5, .44, hexrows(k), strike=7, top="key: 64 bits")
    z = bitgrid(o, 7, lambda r, c: src(7 * r + c), DES_PC1 if nums else None, .5, .44, ["\\textbf{C$_0$}" if r == 1 else "\\textbf{D$_0$}" if r == 5 else "" for r in range(8)], top="after PC-1: 56 bits", rules=(4,))
    return beside(a, arr("PC-1", 1.15, "read upwards"), z, sep="\\hspace{3mm}"), o


def shift_pic(c0, d0, n=1, i=1):
    """both halves turned to the left"""
    g = Grid(.36, .46, TT)
    y = 0
    out = []
    for nm, h in (("C", c0), ("D", d0)):
        new = h[n:] + h[:n]
        out.append(new)
        for r, (lab, bits) in enumerate(((f"{nm}$_{{{i - 1}}}$", h), (f"{nm}$_{{{i}}}$", new))):
            for j, v in enumerate(bits):
                hot_ = j < n if r == 0 else j >= 28 - n
                g.cell(y + r * 1.35, j + .4 * (j // 7), v, "c-nowbg" if hot_ else "c-soft", "c-now" if hot_ else None, hot_, line="c-mute!55")
            g.text(y + r * 1.35, -1.1, lab, None, True, "\\footnotesize", "east")
        xe = (27 + .4 * 3) * .36
        g.raw(f"\\draw[msg,line width=.8pt] (0,{-(y + .55) * .46:.2f}) to[out=-60,in=180] (.5,{-(y + .68) * .46:.2f})--({xe - .5:.2f},{-(y + .68) * .46:.2f}) to[out=0,in=120] ({xe:.2f},{-(y + .82) * .46:.2f});\n")
        y += 2.75
    return g.tex(), "".join(out)


def pc2_pic(cd, hot=(0, 1, 2, 3)):
    s, out = perm_grid(cd, DES_PC2, 7, 8, "PC-2", hot, .46, .44, inrules=(4,), hexin=False)
    return s, out


KA = "bccee66789992222"
OUT["05_k1pc1"], ka = pc1_pic(KA)
OUT["05_k1shift"], ka1 = shift_pic(ka[:28], ka[28:])
OUT["05_k1pc2"], kk = pc2_pic(ka1)
assert b2h(kk) == "c66ab78da1bb" and h2b(KA)[28] == "0" and ka[48] == "0" and DES_PC1[48] == 29
KB = "12bcde8932781121"
OUT["05_k2pc1"], kb = pc1_pic(KB, False)
OUT["05_k2shift"], kb1 = shift_pic(kb[:28], kb[28:])
OUT["05_k2pc2"], kk2 = pc2_pic(kb1)
assert b2h(kk2) == "0455aaa43478" == b2h(al.des_keys(KB)[1][0]["K"])
KM = "abcdeffedcba0110"
OUT["05_k3pc1"], kc = pc1_pic(KM)
assert b2h(kc) == "3f1e2db2d1e3f8"
OUT["05_k3hex"] = hexline(kc, .27)
v = h2b("12344321acddca")
OUT["05_k4shift"], v1 = shift_pic(v[:28], v[28:])
OUT["05_k4pc2"], kk4 = pc2_pic(v1)
assert b2h(kk4) == "625882f95c85"
OUT["05_k4hex"] = hexline(v, .27)
total, r = 0, [["after round $i$"] + [str(i) for i in range(1, 17)], ["shift"] + [f"\\now{{{s}}}" if s == 1 else str(s) for s in DES_SHIFTS], ["all together"]]
for s in DES_SHIFTS:
    total += s
    r[2].append(str(total))
assert total == 28
OUT["05_shifts"] = tab([["round $i$"] + r[0][1:], r[1], r[2]], "l" + "c" * 16, size="\\small", stretch=1.08, sep="4.2pt")

# ------------------------------------------------------------------ decryption
f1 = b2h(fp)
assert xorb(R1, fp) == L0
OUT["05_dec"] = steps(2, [
    ("Encrypt, round 1", "known: \\hex{" + b2h(L0) + "} $=L_0$, \\hex{" + b2h(R0) + "} $=R_0$\\\\[1mm]$L_1=R_0=$ \\texttt{" + b2h(R0) + "}\\\\[.6mm]$R_1=L_0\\oplus F(R_0,K_1)$\\\\$=$ \\texttt{" + b2h(L0) + "} $\\oplus$ \\now{\\texttt{" + f1 + "}} $=$ \\texttt{" + b2h(R1) + "}"),
    ("Decrypt the same round", "known: \\hex{" + b2h(R0) + "} $=L_1$, \\hex{" + b2h(R1) + "} $=R_1$\\\\[1mm]$R_0=L_1=$ \\texttt{" + b2h(R0) + "}\\\\[.6mm]$L_0=R_1\\oplus F(L_1,K_1)$\\\\$=$ \\texttt{" + b2h(R1) + "} $\\oplus$ \\now{\\texttt{" + f1 + "}} $=$ \\good{\\texttt{" + b2h(L0) + "}}"),
]).replace("\\hex{" + b2h(L0) + "}", "\\texttt{" + b2h(L0) + "}").replace("\\hex{" + b2h(R0) + "}", "\\texttt{" + b2h(R0) + "}").replace("\\hex{" + b2h(R1) + "}", "\\texttt{" + b2h(R1) + "}")
OUT["05_decflow"] = pic(
    "\\node[small,anchor=east] at (-.2,0){encrypt};\\node[flow] (p) at (1.0,0){plaintext};\\node[flow] (a) at (3.2,0){IP};\\node[flow,minimum width=6.4cm] (r) at (7.6,0){round 1 \\enspace round 2 \\enspace$\\cdots$\\enspace round 16};\\node[flow] (s) at (12.2,0){swap, IP$^{-1}$};\\node[flow] (c) at (15,0){ciphertext};"
    "\\foreach\\x/\\t in{5.2/K_1,6.8/K_2,9.9/K_{16}}{\\node[small,text=c-read] at (\\x,-.8){$\\t$};\\draw[msgread,line width=.8pt] (\\x,-.55)--(\\x,-.28);}"
    "\\node[small,anchor=east] at (-.2,-2){decrypt};\\node[flow] (c2) at (1.0,-2){ciphertext};\\node[flow] (a2) at (3.2,-2){IP};\\node[flow,minimum width=6.4cm] (r2) at (7.6,-2){round 1 \\enspace round 2 \\enspace$\\cdots$\\enspace round 16};\\node[flow] (s2) at (12.2,-2){swap, IP$^{-1}$};\\node[flow] (p2) at (15,-2){plaintext};"
    "\\foreach\\x/\\t in{5.2/K_{16},6.8/K_{15},9.9/K_1}{\\node[small,text=c-now] at (\\x,-2.8){$\\mathbf{\\t}$};\\draw[msg,line width=.8pt] (\\x,-2.55)--(\\x,-2.28);}"
    "\\foreach\\a/\\b in{p/a,a/r,r/s,s/c,c2/a2,a2/r2,r2/s2,s2/p2}{\\draw[msgold] (\\a)--(\\b);}\n")
assert al.des_encrypt(CT, KEY, True)[0] == PT

# ------------------------------------------------------------------ the whole example and the avalanche
ct, trace = al.des_encrypt(PT, KEY)
assert ct == CT and trace[1][2] == R0 and trace[1][3] == R1
half = []
for part in (trace[:9], trace[9:]):
    rows = [["round", "$K_i$ (six bits = two digits)", "$L_i$", "$R_i$"]]
    for nm, k, L, R in part:
        rows.append(["IP" if nm == "IP" else str(nm), f"\\texttt{{{six(k)}}}" if k else "", f"\\texttt{{\\rd{{{b2h(L)}}}}}", f"\\texttt{{{b2h(R)}}}"])
    half.append(tab(rows, "llll", size="\\footnotesize", stretch=1.08))
OUT["05_full"] = "\\raisebox{-\\height}{\\hbox{" + half[0] + "}}\\hspace{7mm}\\raisebox{-\\height}{\\hbox{" + half[1] + "}}"
L16, R16 = trace[16][2], trace[16][3]
assert (b2h(L16), b2h(R16)) == ("75e8fd8f", "25896490") and b2h(perm(R16 + L16, inverse_perm(DES_IP))) == CT
OUT["05_last"] = pic(f"\\node[flow,fill=k1] (l) at (0,0){{$L_{{16}}$ \\texttt{{{b2h(L16)}}}}};\\node[flow,fill=k2] (r) at (3.3,0){{$R_{{16}}$ \\texttt{{{b2h(R16)}}}}};\\node[flow,fill=k2] (r2) at (0,-1.3){{\\texttt{{{b2h(R16)}}}}};\\node[flow,fill=k1] (l2) at (3.3,-1.3){{\\texttt{{{b2h(L16)}}}}};"
                      f"\\draw[msg] (l)--(l2);\\draw[msg] (r)--(r2);\\node[small,anchor=west,text=c-now] at (5.0,-.65){{swap}};\\node[flow] (i) at (7.2,-1.3){{IP$^{{-1}}$}};\\node[flow,fill=c-goodbg,draw=c-good] (c) at (10.6,-1.3){{\\texttt{{{CT}}}}};\\draw[msg] (l2)--(i);\\draw[msg] (i)--(c);\n")


def ham(a, b):
    return sum(x != y for x, y in zip(a, b))


cp, tp = al.des_encrypt("12468aceeca86420", KEY)
ck, tk = al.des_encrypt(PT, "1f1571c947d9e859")
dp = [ham(a[2] + a[3], b[2] + b[3]) for a, b in zip(trace, tp)]
dk = [ham(a[2] + a[3], b[2] + b[3]) for a, b in zip(trace, tk)]
assert dp == [1, 1, 5, 18, 34, 37, 33, 32, 33, 32, 34, 37, 31, 29, 33, 31, 32] and dk == [0, 3, 11, 25, 29, 26, 26, 27, 32, 34, 36, 32, 28, 33, 30, 27, 30]
assert (cp, ck) == ("057cde97d7683f2a", "ee92b50606b62b0b") and ham(h2b(ct), h2b(cp)) == 32 and ham(h2b(ct), h2b(ck)) == 30
X, Y = .72, .085
b = ["".join(f"\\draw[c-line,line width=.4pt] (0,{v * Y:.3f})--({16 * X:.2f},{v * Y:.3f});\\node[tiny,anchor=east,text=c-mute] at (-.12,{v * Y:.3f}){{{v}}};\n" for v in (0, 10, 20, 30, 40)),
     f"\\draw[c-mute,dashed,line width=.8pt] (0,{32 * Y:.3f})--({16 * X:.2f},{32 * Y:.3f});\\node[tiny,anchor=west,text=c-mute] at ({16 * X + 1.0:.2f},{41 * Y:.3f}){{dashed: 32 = half of the 64 bits}};\n",
     "".join(f"\\node[tiny,text=c-mute] at ({i * X:.2f},-.22){{{i}}};\n" for i in range(17)), f"\\node[tiny,text=c-mute] at ({8 * X:.2f},-.58){{round}};\\node[tiny,text=c-mute,rotate=90] at (-.75,{20 * Y:.2f}){{different bits}};\n"]
for d, c in ((dp, "c-read"), (dk, "c-now")):
    b.append(f"\\draw[{c},line width=1.4pt,line join=round] " + "--".join(f"({i * X:.2f},{v * Y:.3f})" for i, v in enumerate(d)) + ";\n")
    b.append("".join(f"\\fill[{c},draw=white,line width=.5pt] ({i * X:.2f},{v * Y:.3f}) circle (.075);\n" for i, v in enumerate(d)))
b.append(f"\\node[small,anchor=west,align=left] (t1) at ({16 * X + 1.0:.2f},{33 * Y:.2f}){{one bit of the \\textbf{{plaintext}} changed: 32}};\\draw[c-read,line width=1.4pt] ({16 * X + .15:.2f},{32 * Y:.2f})--({16 * X + 1.0:.2f},{33 * Y:.2f});\n"
         f"\\node[small,anchor=west,align=left] (t2) at ({16 * X + 1.0:.2f},{24 * Y:.2f}){{one bit of the \\textbf{{key}} changed: 30}};\\draw[c-now,line width=1.4pt] ({16 * X + .15:.2f},{29.6 * Y:.2f})--({16 * X + 1.0:.2f},{24 * Y:.2f});\n")
OUT["05_avalanche"] = pic("".join(b))

# ------------------------------------------------------------------ triple DES
assert 2 ** 56 == 72057594037927936
OUT["05_triple"] = pic("\\node[small] (p) at (0,0){plaintext};\\node[flow] (a) at (2.6,0){DES};\\node[flow] (b) at (5.0,0){DES};\\node[flow] (c) at (7.4,0){DES};\\node[small] (q) at (10,0){ciphertext};"
                       "\\foreach\\x/\\n in{2.6/1,5.0/2,7.4/3}{\\pic at (\\x,-1.0){key};\\draw[msgold] (\\x,-.8)--(\\x,-.3);\\node[small,anchor=west] at (\\x+.4,-1.0){key \\n};}"
                       "\\draw[msg] (p)--(a);\\draw[msg] (a)--(b);\\draw[msg] (b)--(c);\\draw[msg] (c)--(q);\n")

# ------------------------------------------------------------------ the picture for the home page
OUT["05_card"] = pic("\\node[flow,fill=k1,minimum width=1.5cm] (l) at (0,0){$L$};\\node[flow,fill=k2,minimum width=1.5cm] (r) at (3.6,0){$R$};\\node[circle,draw=c-head,line width=.8pt,inner sep=1pt] (x) at (0,-1.05){$\\oplus$};\\node[flow] (f) at (1.8,-1.05){$F$};"
                     "\\node[small,text=c-read] (k) at (1.8,-1.95){$K_i$};\\node[flow,fill=k2,minimum width=1.5cm] (l1) at (0,-2.4){$R$};\\node[flow,fill=k4,minimum width=1.5cm] (r1) at (3.6,-2.4){new};"
                     "\\draw[msg] (r.south) |- (f.east);\\draw[msg] (f)--(x);\\draw[msg] (l)--(x);\\draw[msgread] (k)--(f);\\draw[msgold] (x.south)--(3.0,-2.05);\\draw[msgold] (3.6,-1.05)--(.6,-2.05);\n")
