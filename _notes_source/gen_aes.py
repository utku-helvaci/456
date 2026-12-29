"""Pictures of topic 12 (AES). Every number comes from the functions in algos.py."""
import algos as al
from algos import INV_SBOX, SBOX, bits2p, gmul, state, xtime
from figs import Grid, beside, bitrow, hexm, hx, matrix, pic, shade, steps, tab
from gen_ff import eeapoly, longdiv, longmul, m

OUT = {}
SUB, SHI, MXC, KEY = "k1", "k2", "k5", "k4"          # one colour for each of the four steps
COLS = ["k1", "k2", "k5", "k4"]                      # the four columns of a state
H = "0123456789ABCDEF"


def b8(v):
    return f"{v:08b}"


def bits(v, left=None, fills=None, **kw):
    return bitrow(b8(v), fills, group=4, left=left, cw=kw.pop("cw", .3), ch=.38, lw=kw.pop("lw", 1.35), **kw)


def green(v):
    return {i: "c-goodbg" for i in range(8)}


def st(s, fills=None, **kw):
    return matrix(hexm(s), fills, **kw)


# ------------------------------------------------------------------ the numbers of the lecture notes (round 9)
S0 = state("EA835CF0 0445332D 655D98AD 8596B0C5")
S1 = al.sub_bytes(S0)
S2 = al.shift_rows(S1)
S3 = al.mix_columns(S2)
K8 = "EAD27321 B58DBAD2 312BF560 7F8D292F"
w8 = [list(bytes.fromhex(x)) for x in K8.split()]
rot, sub, rc, g9 = al.g_steps(w8[3], 36)
w9 = []
for i in range(4):
    prev = g9 if i == 0 else w9[-1]
    w9.append([a ^ c for a, c in zip(w8[i], prev)])
KEY9 = [[w9[c][r] for c in range(4)] for r in range(4)]
S4 = al.add_key(S3, KEY9)
assert hexm(S1) == [x.split() for x in ("87 F2 4D 97", "EC 6E 4C 90", "4A C3 46 E7", "8C D8 95 A6")]
assert hexm(S2) == [x.split() for x in ("87 F2 4D 97", "6E 4C 90 EC", "46 E7 4A C3", "A6 8C D8 95")]
assert hexm(S3) == [x.split() for x in ("47 40 A3 4C", "37 D4 70 9F", "94 E4 3A 42", "ED A5 A6 BC")]
assert [bytes(x).hex() for x in (rot, sub, g9)] == ["8d292f7f", "5da515d2", "46a515d2"]
assert [bytes(x).hex() for x in w9] == ["ac7766f3", "19fadc21", "28d12941", "575c006e"]

# ------------------------------------------------------------------ what AES is
OUT["12_idea"] = pic(
    "\\pic at (0,0) {doc};\\node[who,anchor=north] at (0,-.45){plaintext};\\node[tiny,anchor=north] at (0,-.85){16 bytes = 128 bits};\n"
    "\\node[draw=c-head,fill=c-head!8,line width=1pt,rounded corners=1mm,minimum width=2.6cm,minimum height=1.1cm,font=\\bfseries] (A) at (4.1,0){AES};\n"
    "\\pic at (8.2,0) {lock=c-good};\\node[who,anchor=north] at (8.2,-.45){ciphertext};\\node[tiny,anchor=north] at (8.2,-.85){16 bytes = 128 bits};\n"
    "\\node[draw=c-head,fill=c-head!8,line width=1pt,rounded corners=1mm,minimum width=2.6cm,minimum height=1.1cm,font=\\bfseries] (D) at (12.3,0){AES backwards};\n"
    "\\pic at (16.2,0) {doc};\\node[who,anchor=north] at (16.2,-.45){plaintext};\n"
    "\\pic at (4.1,1.5) {key};\\pic at (12.3,1.5) {key};\\node[tiny,anchor=west] at (4.65,1.5){secret key};\\node[tiny,anchor=west] at (12.85,1.5){\\textbf{the same} key};\n"
    "\\draw[msg] (.6,0)--(A);\\draw[msg] (A)--(7.7,0);\\draw[msg] (8.7,0)--(D);\\draw[msg] (D)--(15.7,0);\\draw[msg] (4.1,1.2)--(A);\\draw[msg] (12.3,1.2)--(D);\n")

ev = [("1977", "\\textbf{DES}\\\\56-bit key:\\\\too short today"), ("1997", "\\textbf{NIST} asks for\\\\a new cipher:\\\\\\textbf{AES}"),
      ("1999", "\\textbf{3DES} (3 times DES)\\\\168-bit key, but\\\\\\bad{slow}, 64-bit block"), ("round 1", "\\textbf{15}\\\\proposals"), ("round 2", "\\textbf{5}\\\\are left"),
      ("Nov 2001", "\\good{Rijndael} wins:\\\\FIPS PUB 197\\\\(Daemen, Rijmen)")]
b = ["\\draw[line width=1.2pt,draw=c-mute!60,-{Stealth[length=2.4mm]}] (-1.2,0)--(16.1,0);\n"]
for i, (y, t) in enumerate(ev):
    x = [0, 3.2, 6.5, 9.4, 11.6, 14.3][i]
    b.append(f"\\fill[{'c-good' if i == 5 else 'c-now'}] ({x},0) circle (.1);\\node[small,anchor=south] at ({x},.1){{\\textbf{{{y}}}}};\\node[tiny,anchor=north] at ({x},-.14){{{t}}};\n")
OUT["12_history"] = pic("".join(b))

rows = [["", "Key", "Key words", "Rounds", "Round keys", "Words of the long key", "Bytes of the long key"]]
for n, k, r in ((128, 4, 10), (192, 6, 12), (256, 8, 14)):
    rows.append([f"\\textbf{{AES-{n}}}", f"{n} bits = {n // 8} bytes", str(k), f"\\good{{{r}}}", str(r + 1), f"$4\\cdot{r + 1}={4 * (r + 1)}$", str(16 * (r + 1))])
assert [r[-1] for r in rows[1:]] == ["176", "208", "240"]
OUT["12_sizes"] = tab(rows, "lcccccc", size="\\footnotesize")

g = Grid(.98, .52)
for i in range(16):
    g.cell(0, i, f"in\\textsubscript{{{i}}}", COLS[i // 4])
g.raw("\\node[tiny,anchor=south] at (1.47,.3){1st word = 4 bytes = 32 bits};\n")
row16 = g.tex()
g = Grid(1.05, .56)
for i in range(16):
    g.cell(i % 4, i // 4, f"in\\textsubscript{{{i}}}", COLS[i // 4])
for c in range(4):
    g.raw(f"\\draw[msg,line width=.8pt,draw=c-mute] ({(c + .42) * 1.05:.2f},.12)--({(c + .42) * 1.05:.2f},-1.76);\n")
OUT["12_state"] = row16 + "\\par\\vspace{2.5mm}" + beside(g.tex(), "{\\footnotesize\\begin{tabular}{@{}l@{}}\\textbf{Column-major} (AES): fill the \\textbf{first column},\\\\then the second column, \\dots\\\\[1mm]Row-major: fill the first \\emph{row} first.\\\\C stores a two-dimensional array row-major.\\end{tabular}}", sep="\\hspace{8mm}")

# ------------------------------------------------------------------ the whole cipher
b, x, w_ = [], 0.0, .375
for r in range(11):
    x0 = x
    for t, c in ([("K", KEY)] if r == 0 else [("S", SUB), ("R", SHI), ("M", MXC), ("K", KEY)] if r < 10 else [("S", SUB), ("R", SHI), ("K", KEY)]):
        b.append(f"\\draw[draw=c-mute!70,fill={c},line width=.5pt] ({x:.3f},0) rectangle ({x + w_:.3f},.5);\\node[tiny] at ({x + w_ / 2:.3f},.25){{\\textbf{{{t}}}}};\n")
        x += w_
    b.append(f"\\node[tiny,text=c-mute,anchor=north] at ({(x0 + x) / 2:.3f},-.04){{{r}}};\n")
    x += .13
b.append("\\node[tiny,text=c-mute,anchor=east] at (-.1,-.19){round};\n")
OUT["12_train"] = pic("".join(b))

b, y = [], 0.0
L, R, C = 3.2, 12.6, 7.9
enc = [("AddRoundKey", "AddRoundKey", KEY, "$w_0\\dots w_3$", 0), None, ("SubBytes", "InvSubBytes", SUB, "", 1), ("ShiftRows", "InvShiftRows", SHI, "", 1), ("MixColumns", "InvMixColumns", MXC, "", 1),
       ("AddRoundKey", "AddRoundKey", KEY, "$w_4\\dots w_7$,\\enspace\\dots,\\enspace$w_{36}\\dots w_{39}$", 1), None, ("SubBytes", "InvSubBytes", SUB, "", 2), ("ShiftRows", "InvShiftRows", SHI, "", 2),
       ("AddRoundKey", "AddRoundKey", KEY, "$w_{40}\\dots w_{43}$", 2)]
ys, span = [], {}
for e in enc:
    if e is None:
        y -= .42
        continue
    a, d, col, k, grp = e
    span.setdefault(grp, [y, y])[1] = y
    b.append(f"\\node[draw=c-mute,fill={col},line width=.7pt,rounded corners=.6mm,minimum width=3.1cm,minimum height=.56cm,font=\\bfseries\\footnotesize,inner sep=0pt] at ({L},{y:.2f}){{{a}}};\n"
             f"\\node[draw=c-mute,fill={col},line width=.7pt,rounded corners=.6mm,minimum width=3.1cm,minimum height=.56cm,font=\\bfseries\\footnotesize,inner sep=0pt] at ({R},{y:.2f}){{{d}}};\n")
    if k:
        b.append(f"\\node[tag=c-now] (k{len(ys)}) at ({C},{y:.2f}){{{k}}};\\draw[msg] (k{len(ys)})--({L + 1.58},{y:.2f});\\draw[msg] (k{len(ys)})--({R - 1.58},{y:.2f});\n")
    ys.append(y)
    y -= .78
for i in range(len(ys) - 1):
    b.append(f"\\draw[msgold,draw=c-head] ({L},{ys[i] - .28:.2f})--({L},{ys[i + 1] + .28:.2f});\\draw[msgold,draw=c-good] ({R},{ys[i + 1] + .28:.2f})--({R},{ys[i] - .28:.2f});\n")
top, bot = ys[0] + .95, ys[-1] - .95
b.append(f"\\node[small] at ({L},{top + .18:.2f}){{\\textbf{{plaintext}} (16 bytes)}};\\node[small] at ({R},{top + .18:.2f}){{\\textbf{{plaintext}}}};\n"
         f"\\node[small] at ({L},{bot - .16:.2f}){{\\textbf{{ciphertext}}}};\\node[small] at ({R},{bot - .16:.2f}){{\\textbf{{ciphertext}}}};\n"
         f"\\draw[msgold,draw=c-head] ({L},{top:.2f})--({L},{ys[0] + .28:.2f});\\draw[msgold,draw=c-good] ({R},{ys[0] + .28:.2f})--({R},{top:.2f});\n"
         f"\\draw[msgold,draw=c-head] ({L},{ys[-1] - .28:.2f})--({L},{bot:.2f});\\draw[msgold,draw=c-good] ({R},{bot:.2f})--({R},{ys[-1] - .28:.2f});\n"
         f"\\node[who,text=c-head] at ({L},{top + .72:.2f}){{ENCRYPTION, read downwards}};\\node[who,text=c-good] at ({R},{top + .72:.2f}){{DECRYPTION, read upwards}};\\pic at ({C},{top + .1:.2f}){{key}};\\node[tiny] at ({C},{top - .32:.2f}){{long key: 44 words}};\n")
for grp, (a_, z_) in span.items():
    t = ["round 0", "rounds 1--9\\\\(nine times\\\\the same)", "round 10\\\\(\\bad{no Mix-}\\\\\\bad{Columns})"][grp]
    t2 = ["undo\\\\round 0", "undo\\\\rounds 9--1", "undo\\\\round 10"][grp]
    b.append(f"\\draw[draw=c-line,line width=.7pt,rounded corners=1mm,dashed] (-.35,{a_ + .39:.2f}) rectangle (16.2,{z_ - .39:.2f});\n"
             f"\\node[tiny] at (.65,{(a_ + z_) / 2:.2f}){{{t}}};\\node[tiny] at (15.2,{(a_ + z_) / 2:.2f}){{{t2}}};\n")
OUT["12_structure"] = pic("".join(b))
OUT["12_steps4"] = tab([
    ["Step", "What it does", "Kind", "Uses the key?"],
    ["\\colorbox{k1}{\\strut\\textbf{SubBytes}}", "every byte is replaced with the help of a table (S-box)", "substitution", "no"],
    ["\\colorbox{k2}{\\strut\\textbf{ShiftRows}}", "row $i$ is rotated $i$ places to the left", "permutation", "no"],
    ["\\colorbox{k5}{\\strut\\textbf{MixColumns}}", "the four bytes of a column are mixed, with arithmetic in GF($2^8$)", "substitution", "no"],
    ["\\colorbox{k4}{\\strut\\textbf{AddRoundKey}}", "state $\\oplus$ round key", "substitution (XOR)", "\\good{yes}"],
], "llll", size="\\footnotesize", stretch=1.3)

# one complete round with the class numbers
OUT["12_round9"] = steps(5, [
    ("Start", st(S0)), ("1. SubBytes", st(S1, shade([(r, c) for r in range(4) for c in range(4)], SUB))), ("2. ShiftRows", st(S2, shade([(r, c) for r in range(1, 4) for c in range(4)], SHI))),
    ("3. MixColumns", st(S3, shade([(r, c) for r in range(4) for c in range(4)], MXC))), ("4. AddRoundKey", st(S4, shade([(r, c) for r in range(4) for c in range(4)], KEY))),
])

# ------------------------------------------------------------------ SubBytes


def boxtab(box, mark, title):
    g = Grid(.6, .4, "\\scriptsize\\ttfamily")
    mr, mc = mark >> 4, mark & 15
    g.cell(-1, -1, "", "c-head!12")
    for i in range(16):
        g.cell(-1, i, H[i], "c-now" if i == mc else "c-head!8", "white" if i == mc else None, True)
        g.cell(i, -1, H[i], "c-now" if i == mr else "c-head!8", "white" if i == mr else None, True)
        for j in range(16):
            hit = i == mr and j == mc
            g.cell(i, j, f"{box[16 * i + j]:02X}", "c-good" if hit else "c-nowbg" if i == mr or j == mc else None, "white" if hit else None, hit)
    g.raw("\\node[tiny,anchor=south] at (4.5,.68){second hex digit = \\textbf{column}};\\node[tiny,rotate=90,anchor=south] at (-1.0,-3){first hex digit = \\textbf{row}};\n")
    return g.tex()


assert SBOX[0x95] == 0x2A and INV_SBOX[0x2A] == 0x95 and SBOX[0xAB] == 0x62 and INV_SBOX[0xAB] == 0x0E
assert all(SBOX[a] != a for a in range(256)) and sorted(SBOX) == list(range(256))
OUT["12_sbox"] = boxtab(SBOX, 0x95, "")
OUT["12_isbox"] = boxtab(INV_SBOX, 0x2A, "")
OUT["12_sub_state"] = beside(st(S0, {(0, 0): "c-nowbg"}), "$\\xrightarrow{\\text{S-box}}$", st(S1, {(0, 0): "c-goodbg"}), sep="\\hspace{4mm}")

A8 = [[1 if j in (i, (i + 4) % 8, (i + 5) % 8, (i + 6) % 8, (i + 7) % 8) else 0 for j in range(8)] for i in range(8)]
I8 = [[1 if j in ((i + 2) % 8, (i + 5) % 8, (i + 7) % 8) else 0 for j in range(8)] for i in range(8)]
assert ["".join(map(str, r)) for r in A8] == ["10001111", "11000111", "11100011", "11110001", "11111000", "01111100", "00111110", "00011111"]
assert ["".join(map(str, r)) for r in I8] == ["00100101", "10010010", "01001001", "10100100", "01010010", "00101001", "10010100", "01001010"]


def affpic(v, mat, c, cname="c"):
    """matrix times bits, the way of the board: a 1 of the row over a 1 of b counts"""
    bit = [v >> i & 1 for i in range(8)]
    g, res = Grid(.5, .42, "\\footnotesize\\ttfamily"), 0
    for j in range(8):
        g.cell(-1.35, j, str(bit[j]), "c-readbg" if bit[j] else None, None, bool(bit[j]))
        g.text(-2.3, j, f"$b_{j}$", "c-mute", font="\\scriptsize")
    g.text(-1.35, -.9, f"$b=\\hex{{{v:02X}}}$ backwards", None, True, "\\scriptsize", "east")
    for i in range(8):
        hits = [j for j in range(8) if mat[i][j] and bit[j]]
        for j in range(8):
            g.cell(i, j, str(mat[i][j]), "c-nowbg" if j in hits else None, "c-now" if j in hits else None, j in hits)
        s = len(hits) % 2
        ci = c >> i & 1
        res |= (s ^ ci) << i
        g.text(i, -.9, f"row {i}", "c-mute", font="\\scriptsize", anchor="east")
        g.text(i, 9.8, ("+".join("1" * len(hits)) if hits else "0") + ("" if len(hits) < 2 else f"={s}"), None, False, "\\scriptsize")
        g.cell(i, 12.2, str(s), None)
        g.text(i, 13.1, "$\\oplus$")
        g.cell(i, 14, str(ci), "c-soft")
        g.text(i, 14.9, "$=$")
        g.cell(i, 15.8, str(s ^ ci), "c-goodbg", None, True)
        g.text(i, 16.6, f"$b'_{i}$", "c-mute", font="\\scriptsize", anchor="west")
    g.text(-1.1, 9.8, "count the \\now{1}s", None, False, "\\scriptsize")
    g.text(-1.1, 14, f"${cname}=\\hex{{{c:02X}}}$", None, False, "\\scriptsize")
    g.raw(f"\\draw[msg] (9.35,-3.0)--(9.35,.1);\\node[small,anchor=west] at (9.6,-1.0){{read \\textbf{{upwards}}:}};\\node[small,anchor=west] at (9.6,-1.65){{{b8(res)[:4]} {b8(res)[4:]} $=$ \\colorbox{{c-goodbg}}{{\\textbf{{\\hex{{{res:02X}}}}}}}}};\n")
    return g.tex(), res


p95, t95, i95 = eeapoly(0x11B, 0x95)
assert al.p2bits(i95) == 0x8A
OUT["12_inv95"], OUT["12_inv95_tab"] = steps(3, p95), t95
OUT["12_aff95"], r95 = affpic(0x8A, A8, 0x63)
assert r95 == 0x2A == SBOX[0x95]
OUT["12_aff32"], r32 = affpic(0x32, A8, 0x63)
assert r32 == al.affine(0x32)
AFF32 = r32
OUT["12_aff32_val"] = f"\\hex{{{r32:02X}}}"
OUT["12_iaff2a"], r2a = affpic(0x2A, I8, 0x05, "d")
assert r2a == 0x8A and al.ginv(0x8A) == 0x95

p37, t37, i37 = eeapoly(0x11B, 0x37)
assert al.p2bits(i37) == 0x42
OUT["12_inv37"], OUT["12_inv37_tab"] = steps(3, p37), t37
bi = [0x42 >> i & 1 for i in range(8)]
ci = [0x63 >> i & 1 for i in range(8)]
rows, res = [], 0
for i in range(8):
    idx = [(i + k) % 8 for k in (0, 4, 5, 6, 7)]
    v = (sum(bi[j] for j in idx) + ci[i]) % 2
    res |= v << i
    rows.append([f"$b'_{i}$", "$=$", "$" + "\\oplus ".join(f"b_{j}" for j in idx) + f"\\oplus c_{i}$", "$=$",
                 "$" + "\\oplus ".join([(f"\\mathbf{{{bi[j]}}}" if bi[j] else "0") for j in idx] + [f"\\mathbf{{{ci[i]}}}" if ci[i] else "0"]) + "$", "$=$", f"\\colorbox{{c-goodbg}}{{\\textbf{{{v}}}}}"])
assert res == 0x9A == SBOX[0x37]
OUT["12_aff37"] = beside(tab([["$i$", *map(str, range(7, -1, -1))], ["$b$", *b8(0x42)], ["$c$", *b8(0x63)]], "c|cccccccc", size="\\footnotesize"), tab(rows, "r@{\\,}c@{\\,}l@{\\;}c@{\\;}l@{\\,}c@{\\,}l", head=False, rules=False, size="\\footnotesize", stretch=1.05), sep="\\hspace{8mm}")

# S-box entry (2,2): midterm 2018, Q7
p22, t22, i22 = eeapoly(0x11B, 0x22)
assert al.p2bits(i22) == 0x5A and gmul(0x22, 0x5A) == 1 and len(p22) == 3, len(p22)
OUT["12_inv22"], OUT["12_inv22_tab"] = steps(3, p22), t22
OUT["12_aff22"], r22 = affpic(0x5A, A8, 0x63)
assert r22 == 0x93 == SBOX[0x22]

p25, t25, i25 = eeapoly(0x11B, 0x25)
assert al.p2bits(i25) == 0x4D and gmul(0x25, 0x4D) == 1
OUT["12_inv25"], OUT["12_inv25_tab"] = steps(3 if len(p25) == 3 else 2, p25), t25

# ------------------------------------------------------------------ ShiftRows


def shiftpic(s, back=False):
    t = al.shift_rows(s, -1 if back else 1)
    f1 = {(r, c): COLS[c] for r in range(4) for c in range(4)}
    f2 = {(r, c): COLS[(c + (-r if back else r)) % 4] for r in range(4) for c in range(4)}
    word = "right" if back else "left"
    a = matrix(hexm(s), f1, side=[f"{r} to the {word}" if r else "stays" for r in range(4)] if False else None)
    mid = "{\\footnotesize\\begin{tabular}{@{}c@{}}" + "\\\\[.9mm]".join("stays" if r == 0 else f"{r} to the {word}" for r in range(4)) + "\\end{tabular}}"
    return beside(a, mid, "$\\Rightarrow$", st(t, f2), sep="\\hspace{3mm}"), t


OUT["12_shift"], t_ = shiftpic(S1)
assert t_ == S2
EX = [[0x12, 0x34, 0x56, 0x78], [0x9A, 0xBC, 0xDE, 0xEF], [0x4A, 0x4B, 0x4C, 0x4D], [0x8C, 0xDE, 0xBD, 0x3F]]
OUT["12_shift_exam"], t_ = shiftpic(EX)
assert hexm(t_) == [x.split() for x in ("12 34 56 78", "BC DE EF 9A", "4C 4D 4A 4B", "3F 8C DE BD")]
assert al.shift_rows(t_, -1) == EX

# ------------------------------------------------------------------ MixColumns
MM = [["02", "03", "01", "01"], ["01", "02", "03", "01"], ["01", "01", "02", "03"], ["03", "01", "01", "02"]]
IM = [[f"{v:02X}" for v in r] for r in al.IMIX]
OUT["12_mix"] = beside(matrix(MM, {(0, c): "c-nowbg" for c in range(4)}), "$\\cdot$", st(S2, {(r, 0): "c-readbg" for r in range(4)}), "$=$", st(S3, {(0, 0): "c-goodbg"}), sep="\\hspace{3mm}")


def times2(v):
    """panel body: {02} times a byte with bits"""
    first = v >> 7
    s = v << 1 & 255
    out = bits(v, hx(v), {0: "c-nowbg"} if first else None) + "\\\\[.8mm]" + bits(s, "shift")
    if first:
        out += "\\\\[.8mm]" + bits(0x1B, "$\\oplus$ \\hex{1B}")
    return out + "\\\\[.8mm]" + bits(xtime(v), hx(xtime(v)), green(0))


def times3(v):
    t = xtime(v)
    return bits(t, f"$\\hex{{02}}\\cdot{hx(v)}$", lw=1.8) + "\\\\[.8mm]" + bits(v, f"$\\oplus\\,{hx(v)}$", lw=1.8) + "\\\\[.8mm]" + bits(t ^ v, hx(t ^ v), green(0), lw=1.8)


OUT["12_mixrule"] = steps(3, [
    ("$\\hex{02}\\cdot\\hex{87}$: first bit is \\now{1}", times2(0x87) + "\\capt{A 1 falls out: $\\oplus\\hex{1B}$. Result \\hex{15}.}"),
    ("$\\hex{02}\\cdot\\hex{6E}$: first bit is 0", times2(0x6E) + "\\capt{Only shift. Result \\hex{DC}.}"),
    ("$\\hex{03}\\cdot\\hex{6E}=\\hex{02}\\cdot\\hex{6E}\\oplus\\hex{6E}$", times3(0x6E) + "\\capt{Because $3=2+1$. Result \\hex{B2}.}"),
])
div87, q_, r_ = longdiv(bits2p(0x87 << 1), bits2p(0x11B), 2, "m(x)")
mul6e, s6e = longmul(bits2p(3), bits2p(0x6E), 2, "(x^6+x^5+x^3+x^2+x)")
assert al.p2bits(r_) == 0x15 and al.p2bits(s6e) == 0xB2
OUT["12_mixpoly"] = steps(2, [
    ("$\\hex{02}\\cdot\\hex{87}=x\\,(x^7+x^2+x+1)$", "$=x^8+x^3+x^2+x$. Too long, divide by $m(x)$:\\\\[1mm]" + div87 + "\\capt{$x^4+x^2+1=0001\\,0101=\\hex{15}$}"),
    ("$\\hex{03}\\cdot\\hex{6E}=(x+1)(x^6+x^5+x^3+x^2+x)$", mul6e + "\\capt{$x^7+x^5+x^4+x=1011\\,0010=\\hex{B2}$. Degree 7: no division needed.}"),
])


def prod(k, v):
    return gmul(k, v)


def name(k, v):
    return hx(v) if k == 1 else f"$\\hex{{{k:02X}}}{hx(v)}$"


def mixsum(r, col, mat=al.MIX, cw=.25, lw=1.35, sum_only=False):
    c = [S2[i][col] for i in range(4)] if mat is al.MIX else [S3[i][col] for i in range(4)]
    ps = [prod(mat[r][i], c[i]) for i in range(4)]
    res = ps[0] ^ ps[1] ^ ps[2] ^ ps[3]
    out = "\\\\[.7mm]".join(bits(p, name(mat[r][i], c[i]), cw=cw, lw=lw) for i, p in enumerate(ps))
    return out + "\\\\[1mm]" + bits(res, hx(res), green(0), cw=cw, lw=lw), res


items = []
for r in range(4):
    t, v = mixsum(r, 0)
    assert v == S3[r][0]
    items.append((f"$s'_{{{r}0}}$ = row {r} $\\cdot$ column 0", t))
OUT["12_mix1"] = steps(4, items)
OUT["12_mixprod1"] = tab([["byte $b$", *[hx(S2[i][0]) for i in range(4)]], ["$\\hex{02}\\cdot b$", *[hx(gmul(2, S2[i][0])) for i in range(4)]], ["$\\hex{03}\\cdot b$", *[hx(gmul(3, S2[i][0])) for i in range(4)]]], "lcccc", size="\\footnotesize")
t40, v40 = mixsum(0, 1, cw=.3, lw=1.6)
assert v40 == 0x40
OUT["12_mix40"] = steps(3, [
    ("$\\hex{02}\\cdot\\hex{F2}$", times2(0xF2) + "\\capt{$=\\hex{FF}$}"),
    ("$\\hex{03}\\cdot\\hex{4C}=\\hex{02}\\cdot\\hex{4C}\\oplus\\hex{4C}$", times3(0x4C) + "\\capt{$=\\hex{D4}$ (\\hex{4C} starts with 0: only shift)}"),
    ("Add all four", t40),
])
rows = []
for r in range(4):
    line = []
    for c in range(4):
        ps = [gmul(al.MIX[r][i], S2[i][c]) for i in range(4)]
        assert ps[0] ^ ps[1] ^ ps[2] ^ ps[3] == S3[r][c]
        line.append("$" + "\\oplus".join(f"\\mathtt{{{p:02X}}}" for p in ps) + f"=$ \\colorbox{{c-goodbg}}{{\\texttt{{\\textbf{{{S3[r][c]:02X}}}}}}}")
    rows.append([f"row {r}"] + line)
OUT["12_mix_all"] = tab([["", "column 0", "column 1", "column 2", "column 3"]] + rows, "lcccc", size="\\footnotesize", stretch=1.35)

E4 = [["01" if i == j else "00" for j in range(4)] for i in range(4)]
assert [[gmul(al.IMIX[r][0], al.MIX[0][c]) ^ gmul(al.IMIX[r][1], al.MIX[1][c]) ^ gmul(al.IMIX[r][2], al.MIX[2][c]) ^ gmul(al.IMIX[r][3], al.MIX[3][c]) for c in range(4)] for r in range(4)] == [[int(x, 16) for x in r] for r in E4]
OUT["12_imix"] = beside(matrix(IM, {(0, c): "c-nowbg" for c in range(4)}), "$\\cdot$", matrix(MM, {(r, 0): "c-readbg" for r in range(4)}), "$=$", matrix(E4, {(0, 0): "c-goodbg"}), sep="\\hspace{3mm}")
assert gmul(0xE, 2) == 0x1C and gmul(9, 3) == 0x1B and 0x1C ^ 0x0B ^ 0x0D ^ 0x1B == 1
OUT["12_imixcheck"] = steps(3, [
    ("$\\hex{0E}\\cdot\\hex{02}$", times2(0x0E) + "\\capt{$=\\hex{1C}$}"), ("$\\hex{09}\\cdot\\hex{03}=\\hex{02}\\cdot\\hex{09}\\oplus\\hex{09}$", times3(0x09) + "\\capt{$=\\hex{1B}$}"),
    ("Add", "\\\\[.7mm]".join(bits(v, n) for v, n in ((0x1C, hx(0x1C)), (0x0B, hx(0x0B)), (0x0D, hx(0x0D)), (0x1B, hx(0x1B)))) + "\\\\[1mm]" + bits(1, hx(1), green(0)))])

col = [S3[i][0] for i in range(4)]
need = {0xE: (2, 4, 8), 0xB: (1, 2, 8), 0xD: (1, 4, 8), 9: (1, 8)}
rows, tot = [["factor", "byte $b$", "$b$", "$2b$", "$4b$", "$8b$", "add the green ones"]], []
for k, v in zip((0xE, 0xB, 0xD, 9), col):
    d = {1: v, 2: gmul(2, v), 4: gmul(4, v), 8: gmul(8, v)}
    p_ = 0
    for q in need[k]:
        p_ ^= d[q]
    assert p_ == gmul(k, v)
    tot.append(p_)
    rows.append([f"$\\hex{{{k:02X}}}={'+'.join(map(str, reversed(need[k])))}$", hx(v), *[f"\\colorbox{{c-goodbg}}{{\\texttt{{{d[q]:02X}}}}}" if q in need[k] else f"\\texttt{{{d[q]:02X}}}" for q in (1, 2, 4, 8)], hx(p_)])
assert tot[0] ^ tot[1] ^ tot[2] ^ tot[3] == 0x87
OUT["12_imix87"] = tab(rows, "lcccccc", size="\\footnotesize", stretch=1.35)
OUT["12_imix87_sum"] = "$" + "\\oplus".join(f"\\hex{{{t:02X}}}" for t in tot) + "$"
assert al.mix_columns(S3, al.IMIX) == S2

# diffusion: which bytes change when one bit of the input changes
KX = "2b7e151628aed2a6abf7158809cf4f3c"
PX = "3243f6a8885a308d313198a2e0370734"
W, TR = al.aes_trace(PX, KX)
W2, TR2 = al.aes_trace("3343" + PX[4:], KX)


def diff(a, c):
    return {(r, k): "c-nowbg" for r in range(4) for k in range(4) if a[r][k] != c[r][k]}


def dots(f):
    return matrix([["" for _ in range(4)] for _ in range(4)], f, cw=.42, ch=.42)


items = [("1 bit of the\\\\ plaintext", dots(diff(TR[0]["start"], TR2[0]["start"])))]
for r in (1, 2):
    for k, t in (("shift", "ShiftRows"), ("mix", "MixColumns")):
        f = diff(TR[r][k], TR2[r][k])
        items.append((f"Round {r}:\\\\ {t}", dots(f) + f"\\capt{{{len(f)} byte{'s' if len(f) > 1 else ''}}}"))
assert [len(diff(TR[r][k], TR2[r][k])) for r in (1, 2) for k in ("shift", "mix")] == [1, 4, 4, 16]
items[0] = (items[0][0], items[0][1] + "\\capt{1 byte}")
OUT["12_diffusion"] = steps(5, items)

# ------------------------------------------------------------------ AddRoundKey
OUT["12_addkey"] = beside(st(S3), "$\\oplus$", st(KEY9, shade([(r, c) for r in range(4) for c in range(4)], KEY)), "$=$", st(S4, {(0, 0): "c-goodbg"}), sep="\\hspace{3mm}")
assert 0xAB ^ 0xCD == 0x66
OUT["12_abcd"] = bits(0xAB, hx(0xAB)) + "\\\\[.8mm]" + bits(0xCD, "$\\oplus$ \\hex{CD}") + "\\\\[.8mm]" + bits(0x66, hx(0x66), green(0))

# ------------------------------------------------------------------ key expansion


def word(v, fill=None):
    return matrix([[f"{x:02X}" for x in v]], {(0, c): fill for c in range(4)} if fill else None)


b = []
for i in range(4):
    x = 4.3 * i
    b.append(f"\\node[draw=c-mute,fill=c-readbg,line width=.7pt,minimum width=2.2cm,minimum height=.62cm,font=\\footnotesize] (o{i}) at ({x:.2f},0){{$w_{{{i}}}$}};\n"
             f"\\node[circle,draw=c-now,line width=1pt,inner sep=.4mm,font=\\footnotesize] (x{i}) at ({x:.2f},-1.75){{$\\oplus$}};\n"
             f"\\node[draw=c-good,fill=c-goodbg,line width=.8pt,minimum width=2.2cm,minimum height=.62cm,font=\\footnotesize] (n{i}) at ({x:.2f},-3.0){{$w_{{{i + 4}}}$}};\n"
             f"\\draw[msgread] (o{i})--(x{i});\\draw[msgok] (x{i})--(n{i});\n")
for i in range(1, 4):
    b.append(f"\\draw[msg] (n{i - 1}.east)--++(.42,0)|-(x{i}.west);\n")
b.append("\\node[draw=c-now,fill=c-nowbg,line width=1pt,rounded corners=1mm,minimum width=.8cm,minimum height=.62cm,font=\\bfseries] (g) at (-2.15,-1.75){$g$};\n"
         "\\draw[msg] (o3.south)--++(0,-.45)-|(g.north);\\draw[msg] (g)--(x0);\n"
         "\\node[tiny,anchor=south west] at (.35,-.74){$w_3$ goes through $g$};\n"
         "\\node[tiny,anchor=west] at (14.2,0){old round key};\\node[tiny,anchor=west] at (14.2,-3){next round key};\n")
OUT["12_keyexp"] = pic("".join(b))
OUT["12_g"] = steps(4, [
    ("The word before: $w_{35}$", word(w8[3])), ("1. RotWord", word(rot, SHI) + "\\capt{The first byte goes to the end.}"),
    ("2. SubWord", word(sub, SUB) + "\\capt{Every byte through the S-box.}"), ("3. $\\oplus$ Rcon[9]", word(rc) + "\\\\[.8mm]" + word(g9, "c-goodbg") + "\\capt{Only the first byte changes.}"),
])
xs = ["$x^{%d}$" % i for i in range(10)]
assert [f"{x:02X}" for x in al.RCON] == "01 02 04 08 10 20 40 80 1B 36".split()
OUT["12_rcon"] = tab([["$j$", *map(str, range(1, 11))], ["RC[$j$]", *[f"\\now{{\\texttt{{{x:02X}}}}}" if i >= 8 else f"\\texttt{{{x:02X}}}" for i, x in enumerate(al.RCON)]], ["power", *xs]], "l" + "c" * 10, size="\\footnotesize")
items = []
for i in range(4):
    p_ = g9 if i == 0 else w9[i - 1]
    items.append((f"$w_{{{36 + i}}}=w_{{{32 + i}}}\\oplus " + ("g(w_{35})$" if i == 0 else f"w_{{{35 + i}}}$"),
                  word(w8[i], "c-readbg") + "\\\\[.8mm]" + word(p_, "c-nowbg") + "\\\\[.8mm]" + word(w9[i], "c-goodbg")))
OUT["12_w36"] = steps(4, items)


def wbits(v):
    return " ".join(f"{x >> 4:04b} {x & 15:04b}" for x in v)


OUT["12_w37bits"] = "{\\footnotesize\\ttfamily\\begin{tabular}{@{}r@{\\enspace}l@{}}" + f"\\normalfont\\footnotesize $w_{{33}}$ & {wbits(w8[1])}\\\\ \\normalfont\\footnotesize $\\oplus\\;w_{{36}}$ & {wbits(w9[0])}\\\\\\cmidrule(l){{2-2}} \\normalfont\\footnotesize $w_{{37}}$ & \\textbf{{{wbits(w9[1])}}}" + "\\end{tabular}}"

# ------------------------------------------------------------------ decryption of the same round
assert al.add_key(S4, KEY9) == S3 and al.shift_rows(S2, -1) == S1 and al.sub_bytes(S1, INV_SBOX) == S0
OUT["12_decrypt"] = steps(5, [
    ("Start: after round 9", st(S4)), ("1. AddRoundKey", st(S3, shade([(r, c) for r in range(4) for c in range(4)], KEY)) + "\\capt{$\\oplus$ the same key}"),
    ("2. InvMixColumns", st(S2, shade([(r, c) for r in range(4) for c in range(4)], MXC)) + "\\capt{matrix 0E 0B 0D 09}"),
    ("3. InvShiftRows", st(S1, shade([(r, c) for r in range(1, 4) for c in range(4)], SHI)) + "\\capt{to the right}"),
    ("4. InvSubBytes", st(S0, shade([(r, c) for r in range(4) for c in range(4)], SUB)) + "\\capt{inverse S-box}"),
])

# ------------------------------------------------------------------ the complete example (FIPS 197, Appendix B)
assert TR[9]["start"] == S0 and TR[9]["end"] == S4 and al.round_key(W, 9) == KEY9
cipher = al.unstate(TR[10]["end"])
assert cipher == "3925841d02dc09fbdc118597196a0b32"


def mini(s, fill=None):
    if s is None:
        return ""
    return matrix(hexm(s), {(r, c): fill for r in range(4) for c in range(4)} if fill else None, cw=.47, ch=.335, font="\\scriptsize\\ttfamily")


out = ["{\\setlength{\\tabcolsep}{5pt}\\renewcommand{\\arraystretch}{1}\\begin{tabular}{@{}rccccc@{}}\n\\toprule\n\\footnotesize\\textbf{Round} & \\footnotesize\\textbf{Start} & \\footnotesize\\textbf{SubBytes} & \\footnotesize\\textbf{ShiftRows} & \\footnotesize\\textbf{MixColumns} & \\footnotesize\\textbf{Round key}\\\\\\midrule\n"]
for t in TR:
    r = t["round"]
    mk = "c-goodbg" if r == 9 else None
    out.append(f"{'\\good{9}' if r == 9 else f'\\textbf{{{r}}}'} & {mini(t['start'], mk)} & {mini(t.get('sub'), mk)} & {mini(t.get('shift'), mk)} & {mini(t.get('mix'), mk)} & {mini(t['key'], mk or KEY)}\\\\[7.2mm]\n")
out.append(f"\\textbf{{end}} & {mini(TR[10]['end'], 'c-nowbg')} & \\multicolumn{{4}}{{l}}{{\\footnotesize\\begin{{tabular}}{{@{{}}l@{{}}}}\\textbf{{Ciphertext:}} \\texttt{{{' '.join(cipher[i:i + 8] for i in range(0, 32, 8))}}}\\\\Read it column by column.\\end{{tabular}}}}\\\\\n\\bottomrule\\end{{tabular}}}}")
OUT["12_full"] = "".join(out)
OUT["12_full_in"] = f"\\texttt{{{' '.join(PX[i:i + 8] for i in range(0, 32, 8))}}}"
OUT["12_full_key"] = f"\\texttt{{{' '.join(KX[i:i + 8] for i in range(0, 32, 8))}}}"

# ------------------------------------------------------------------ home page
OUT["12_card"] = beside(st(S0, None), "$\\xrightarrow{\\;S\\;}$", st(S1, {(0, 0): "k1", (1, 0): "k1", (2, 0): "k1", (3, 0): "k1"}), "$\\xrightarrow{\\;R\\;}$", st(S2, {(0, 0): "k1", (1, 3): "k1", (2, 2): "k1", (3, 1): "k1"}), sep="\\hspace{2mm}")
