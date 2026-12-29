"""Pictures of topic 03 (classical encryption: Caesar, substitution, Hill, one-time pad, transposition, steganography)."""
from collections import Counter
from math import factorial, gcd

import algos as al
from figs import Grid, bitrow, pic, steps, tab
from gen_intro import man, shiftgrid
from gen_malware import P

OUT = {}
ABC = al.ABC
UP = ABC.upper()

# ------------------------------------------------------------------ the model, kinds of ciphers, attacks
OUT["03_model"] = pic(r"""
\node[flow](s) at (0,0){sender};\node[flow,draw=c-now,fill=c-nowbg](e) at (4.1,0){\textbf{E}\\encryption algorithm};\node[flow,draw=c-now,fill=c-nowbg](d) at (11.0,0){\textbf{D}\\decryption algorithm};\node[flow](r) at (15.1,0){receiver};
\draw[msg] (s)--node[small,above]{$X$}(e);\draw[msg] (e)--node[small,above,pos=.3]{$Y=E(K,X)$}(d);\draw[msg] (d)--node[small,above]{$X$}(r);
\pic at (4.1,-1.75){key};\node[small,anchor=east] at (3.7,-1.75){secret key $K$};\draw[msg] (4.1,-1.5)--(e.south);
\draw[draw=c-good,fill=c-goodbg,line width=.8pt] (5.0,-1.93) rectangle (10.2,-1.57);\node[small,font=\scriptsize] at (7.6,-1.75){secure channel for the key};\draw[msgok] (4.55,-1.75)--(5.0,-1.75);\draw[msgok] (10.2,-1.75)-|(d.south);
\pic at (8.3,1.35){evil};\draw[msgbad] (8.3,.05)--(8.3,.92);\node[small,anchor=west,text=c-bad,align=left] at (8.75,1.35){attacker: knows $Y$, $E$ and $D$.\\Wants $X$ or, better, $K$.};
\node[lab,anchor=north] at (1.52,-.08){plaintext};\node[lab,anchor=north] at (6.75,-.08){ciphertext};
""")
OUT["03_three"] = steps(3, [
    ("1. Which operation?", P("\\node[tag=c-line](a) at (0,.35){cab};\\node[tag=c-now](b) at (1.9,.35){fde};\\draw[msg] (a)--(b);\\node[tag=c-line](c) at (0,-.35){cab};\\node[tag=c-now](d) at (1.9,-.35){abc};\\draw[msg] (c)--(d);\n",
                              "\\textbf{Substitution}: replace letters. \\textbf{Transposition}: same letters, other places. Nothing may get lost.")),
    ("2. How many keys?", P("\\pic at (0,.3){key};\\node[small,anchor=west] at (.5,.3){one key: symmetric, secret-key};\\pic at (0,-.35){key};\\pic at (.0,-.6){key=c-good};\\node[small,anchor=west] at (.5,-.45){two keys: asymmetric, public-key};\n",
                            "This topic: always \\textbf{one} secret key.")),
    ("3. How much at a time?", P("\\foreach\\i in{0,1,2,3}{\\draw[draw=c-mute,fill=k1] (\\i*.62,.18) rectangle (\\i*.62+.56,.52);}\\foreach\\i in{0,...,7}{\\draw[draw=c-mute,fill=k4] (\\i*.31,-.52) rectangle (\\i*.31+.25,-.22);}\\node[small,anchor=west] at (2.6,.35){block};\\node[small,anchor=west] at (2.6,-.37){stream};\n",
                                 "\\textbf{Block cipher}: 64 bits or more. \\textbf{Stream cipher}: one byte (8 bits) after the other.")),
])
YES, NO = "\\good{yes}", "\\leavevmode\\muted{--}"
OUT["03_attacks"] = tab([["Attack", "ciphertext", "some pairs (plaintext, ciphertext)", "ciphertext of an own plaintext", "plaintext of an own ciphertext"],
                         ["Ciphertext only", YES, NO, NO, NO], ["Known plaintext", YES, YES, NO, NO], ["Chosen plaintext", YES, NO, YES, NO], ["Chosen ciphertext", YES, NO, NO, YES], ["Chosen text", YES, NO, YES, YES]],
                        "@{}l>{\\centering\\arraybackslash}p{1.9cm}>{\\centering\\arraybackslash}p{3.6cm}>{\\centering\\arraybackslash}p{3.4cm}>{\\centering\\arraybackslash}p{3.4cm}@{}", size="\\footnotesize")
OUT["03_secure"] = steps(2, [
    ("Unconditionally secure", P("\\pic at (0,0){doc};\\draw[msgbad,dashed] (.5,0)--(1.7,0);\\pic at (2.2,0){evil};\\node[small,anchor=west] at (2.7,0){even with \\textbf{endless} time};\n", "The ciphertext does not contain enough information. Only the \\textbf{one-time pad} can do this.")),
    ("Computationally secure", P("\\pic at (0,0){clock};\\node[small,anchor=west,align=left] at (.5,0){breaking \\textbf{costs more} than the information is worth, or\\\\it \\textbf{takes longer} than the information is useful};\n", "One of the two is enough. All other good ciphers.")),
])
YEAR = 365 * 24 * 3600


def power(v):
    e = len(str(int(v))) - 1
    return f"${v / 10 ** e:.1f}\\cdot10^{{{e}}}$"


def span(s):
    if s < 1:
        return f"{s * 1000:.2f} ms"
    if s < 3600:
        return f"{s / 60:.1f} minutes"
    if s < 86400:
        return f"{s / 3600:.0f} hours"
    y = s / YEAR
    return f"{y:.0f} years" if y < 1e5 else power(y) + " years"


KEYS = [("32 bits", 2 ** 32, "$2^{32}$", ""), ("56 bits", 2 ** 56, "$2^{56}$", "DES"), ("128 bits", 2 ** 128, "$2^{128}$", "AES"), ("168 bits", 2 ** 168, "$2^{168}$", "triple DES"), ("26 letters in any order", factorial(26), "$26!$", "substitution")]
OUT["03_time"] = tab([["Key", "used in", "number of keys", "1 try per $\\mathbf{\\mu}$s", "$\\mathbf{10^6}$ tries per $\\mathbf{\\mu}$s"]] + [[n, u, f"{t} $=$ {power(k)}", span(k / 2 * 1e-6), span(k / 2 * 1e-12)] for n, k, t, u in KEYS], "llrrr", size="\\small")
assert span(2 ** 55 * 1e-6) == "1142 years" and span(2 ** 31 * 1e-6) == "35.8 minutes" and span(2 ** 55 * 1e-12) == "10 hours"


# ------------------------------------------------------------------ Caesar
def wheel(k, r=1.62):
    out = [f"\\draw[draw=c-mute,fill=c-soft] (0,0) circle ({r});\\draw[draw=c-mute,fill=c-nowbg] (0,0) circle ({r - .42});\\draw[draw=c-mute,fill=white] (0,0) circle ({r - .84});\n"]
    for i in range(26):
        a = 90 - 360 / 26 * i
        out.append(f"\\node[font=\\scriptsize\\ttfamily,inner sep=0pt] at ({a:.2f}:{r - .21:.2f}){{{ABC[i]}}};\\node[font=\\scriptsize\\ttfamily\\bfseries,inner sep=0pt] at ({a:.2f}:{r - .63:.2f}){{{UP[(i + k) % 26]}}};\n")
    return "".join(out)


OUT["03_wheel"] = pic(wheel(3, 2.0) + "\\draw[c-now,line width=1.2pt] (0,1.79) circle (.18)(0,1.37) circle (.18);\\node[lab,anchor=west] (p) at (2.7,1.45){outside: plaintext};\\draw[labar] (p.west)--(1.35,1.25);\\node[lab,anchor=west] (c) at (2.7,.4){inside: ciphertext,\\\\turned by 3 places};\\draw[labar] (c.west)--(1.36,.3);\\node[small,anchor=west] at (2.7,-.85){a $\\to$ D,\\enspace b $\\to$ E,\\enspace \\dots,\\enspace z $\\to$ C};\n")
assert al.caesar("plain", 3) == "sodlq" and al.caesar("meet me after the toga party", 3) == "phhw ph diwhu wkh wrjd sdu" + "wb"
OUT["03_plain"] = shiftgrid("PLAIN", 3)
OUT["03_plainback"] = shiftgrid("SODLQ", -3)
rows = [[f"{k}", al.caesar("sodlq", -k)] for k in range(1, 26)]
assert [k for k, t in rows if t == "plain"] == ["3"]


def brute():
    g = Grid(3.2, .43, "\\footnotesize")
    for i, (k, t) in enumerate(rows):
        c, r = divmod(i, 5)
        hit = t == "plain"
        g.cell(r, c, f"$k={k}$:\\enspace\\texttt{{{t}}}", "c-goodbg" if hit else None, "c-good" if hit else None, hit)
    return g.tex()


OUT["03_brute"] = brute()

# ------------------------------------------------------------------ letter frequencies: figure 3.5 and the ciphertext of the handout
ENG = dict(zip(UP, (8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.996, 0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987, 6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074)))
CT = "UZQSOVUOHXMOPVGPOZPEVSGZWSZOPFPESXUDBMETSXAIZVUEPHZHMDZSHZOWSFPAPPDTSVPQUZWYMXUZUHSXEPYEPOPDZSZUFPOMBZWPFUPZHMDJUDTMOHMQ"
PT = "itwasdisclosedyesterdaythatseveralinformalbutdirectcontactshavebeenmadewithpoliticalrepresentativesofthevietconginmoscow"
MAP = {}
assert len(CT) == len(PT) == 120 and all(MAP.setdefault(c, p) == p for c, p in zip(CT, PT))
CNT = Counter(CT)
PCT = {c: 100 * CNT[c] / 120 for c in UP}
assert (round(PCT["P"], 2), round(PCT["Z"], 2), round(PCT["M"], 2), CNT["C"]) == (13.33, 11.67, 6.67, 0)
assert (round(PCT["S"], 2), round(PCT["U"], 2), round(PCT["O"], 2), round(PCT["H"], 2), round(PCT["I"], 2)) == (8.33, 8.33, 7.5, 5.83, .83)


def bars(val, hot, lab):
    w, h = .29, .19
    out = [f"\\draw[line width=.3pt,draw=c-line] (-.15,{v * h:.2f})--({26 * w:.2f},{v * h:.2f}) node[font=\\tiny,text=c-mute,at start,anchor=east,inner sep=1pt]{{{v}\\,\\%}};\n" for v in (5, 10)]
    for i, c in enumerate(UP):
        v, x = val[c], i * w
        if v:
            out.append(f"\\fill[{'c-now' if c in hot else 'c-read!55'}] ({x + .03:.2f},0) rectangle ({x + w - .03:.2f},{v * h:.3f});\n")
        out.append(f"\\node[font=\\tiny{chr(92) + 'bfseries' if c in hot else ''},inner sep=0pt{',text=c-now' if c in hot else ''}] at ({x + w / 2:.2f},-.14){{{c}}};\n")
        if c in lab:
            out.append(f"\\node[font=\\tiny,inner sep=0pt,anchor=south] at ({x + w / 2:.2f},{v * h + .04:.2f}){{{v:.1f}}};\n")
    return pic("".join(out) + f"\\draw[line width=.6pt,draw=c-mute] (0,0)--({26 * w:.2f},0);\n")


OUT["03_freq"] = steps(2, [
    ("English texts (figure 3.5 of the handout)", bars(ENG, "ET", "ETAO") + "\\capt{The two most frequent letters: \\now{E} and \\now{T}.}"),
    ("Our ciphertext: 120 letters", bars(PCT, "PZ", "PZSU") + f"\\capt{{\\now{{P}} {CNT['P']} times, \\now{{Z}} {CNT['Z']} times. So P and Z are probably e and t. Never: C, K, L, N, R.}}"),
])
LINES = (41, 78, 120)


def partly(known):
    """the ciphertext with the letters we know below it"""
    out, a = [], 0
    for b in LINES:
        g = Grid(.375, .36, "\\scriptsize\\ttfamily")
        for i, c in enumerate(CT[a:b]):
            g.cell(0, i, c, None, "c-mute", line="c-line!60", lw=.3)
            g.cell(1, i, MAP[c] if c in known else "", "c-goodbg" if c in known else None, bold=True, line="c-line!60", lw=.3)
        out.append(g.tex())
        a = b
    return "\\\\[1mm]".join(out)


assert CT.count("ZWP") >= 1 and "ZWSZ" in CT and MAP["W"] == "h" and MAP["S"] == "a"
OUT["03_guess"] = steps(3, [
    ("1. The word ``the''", f"\\texttt{{ZWP}} stands in the text. With Z\\,=\\,t and P\\,=\\,e this is \\texttt{{t?e}}.\\\\[1mm]So \\now{{W\\,=\\,h}}."),
    ("2. The word ``that''", "\\texttt{ZWSZ} is now \\texttt{th?t}.\\\\[1mm]So \\now{S\\,=\\,a}."),
    ("3. And so on", "Every new letter shows new words: \\texttt{ha?e} $\\to$ have, \\dots\\\\[1mm]After some tries all letters are clear."),
])
OUT["03_part"] = partly("PZWS")
WORDS = "it was disclosed yesterday that several informal but direct contacts have been made with political representatives of the viet cong in moscow"
assert WORDS.replace(" ", "") == PT


# ------------------------------------------------------------------ keyword alphabets
def phrase(t, stop=99):
    """taken letters orange, repeated letters gray"""
    seen, out = set(), []
    for c in t.lower():
        if c not in ABC:
            out.append("\\hspace{.55em}" if c == " " else "\\textcolor{c-line}{" + c.replace("'", "\\textquotesingle{}") + "}")
        elif c in seen:
            out.append(f"\\textcolor{{c-mute!55}}{{{c}}}")
        else:
            seen.add(c)
            out.append(f"\\textcolor{{c-now}}{{\\textbf{{{c}}}}}")
    return "{\\large\\ttfamily " + "".join(out) + "}"


def subst(table, use=(), top="plaintext", bottom="ciphertext", nkey=0):
    """the two alphabets; nkey letters come from the key phrase; `use` = columns that this message needs"""
    g = Grid(.575, .48, "\\small\\ttfamily")
    g.text(0, -.8, top, "c-mute", anchor="east", font="\\footnotesize")
    g.text(1, -.8, bottom, "c-mute", anchor="east", font="\\footnotesize")
    for i in range(26):
        u = ABC[i] in use
        g.cell(0, i, ABC[i], "c-readbg" if u else "c-soft", bold=u)
        g.cell(1, i, table[i], "c-goodbg" if u else "c-nowbg" if i < nkey else None, bold=u or i < nkey)
    return g.tex()


def work(plain, cipher, back=True, w=.62):
    g = Grid(w, .5, "\\small\\ttfamily")
    g.text(0, -.85, "plaintext", "c-mute", anchor="east", font="\\footnotesize")
    g.text(1, -.85, "ciphertext", "c-mute", anchor="east", font="\\footnotesize")
    for i, (a, b) in enumerate(zip(plain, cipher)):
        if a == " ":
            continue
        g.cell(0, i, a, "c-readbg")
        g.cell(1, i, b, "c-goodbg", bold=True)
    return g.tex()


def keyletters(t):
    return len({c for c in t.lower() if c in ABC})


OUT["03_zebras"] = subst(al.keyword_alphabet("zebras"), nkey=6)
assert al.substitute("flee at once. we are discovered!", al.keyword_alphabet("zebras")) == "siaa zq lkba. va zoa rfpbluaoar!"
for name, ph, msg, want in (("pierre", "Pierre discusses weeks with an artificial intelligence and ends his life", "pierre", "lwdbbd"),
                            ("nov", "What are the computer virus phases for execution", "november", "sfkrihrb"),
                            ("soft", "MPs to vote on May's Brexit deal on 11 December", "software security", "gdvhqmfo gosjfahw")):
    t = al.keyword_alphabet(ph)
    c = al.substitute(msg, t)
    assert c == want and al.unsubstitute(c, t) == msg, (name, c)
    OUT[f"03_{name}_ph"] = phrase(ph.replace("11 ", "") if name == "soft" else ph)
    OUT[f"03_{name}_tab"] = subst(t, set(msg) - {" "}, nkey=keyletters(ph))
    OUT[f"03_{name}_enc"] = work(msg, c)
assert al.keyword_alphabet("Pierre discusses weeks with an artificial intelligence and ends his life") == "pierdscuwkthanflgbjmoqvxyz"

SNOW = "The snow lay thick on the steps and the snowflakes driven by the wind looked black in the highlights of the cars"
CIPH = "SIDKHKDM AF HCRKIABIE SHIMC KD LFEAILA"
KA = al.keyword_alphabet(SNOW)
ANS = "".join(KA[UP.index(c)] if c in UP else c for c in CIPH)
WRONG = "".join(ABC[KA.index(c.lower())] if c in UP else c for c in CIPH)
assert ANS == "basilisk to leviathan blake is contact" and KA[:20] == "thesnowlayickpdfrvbg"
OUT["03_snow_ph"] = phrase(SNOW)


def snowtab():
    g = Grid(.575, .48, "\\small\\ttfamily")
    g.text(0, -.8, "ciphertext", "c-mute", anchor="east", font="\\footnotesize")
    g.text(1, -.8, "plaintext", "c-mute", anchor="east", font="\\footnotesize")
    for i in range(26):
        u = UP[i] in CIPH
        g.cell(0, i, UP[i], "c-readbg" if u else "c-soft", bold=u)
        g.cell(1, i, KA[i], "c-goodbg" if u else "c-nowbg" if i < 20 else None, bold=u or i < 20)
    return g.tex()


OUT["03_snow_tab"] = snowtab()


def snowdec():
    g = Grid(.435, .46, "\\footnotesize\\ttfamily")
    for i, (a, b) in enumerate(zip(CIPH, ANS)):
        if a != " ":
            g.cell(0, i, a, "c-readbg")
            g.cell(1, i, b, "c-goodbg", bold=True)
    return g.tex()


OUT["03_snow_dec"] = snowdec()
OUT["03_snow_wrong"] = f"\\texttt{{{WRONG}}}"


# ------------------------------------------------------------------ Hill
def mat(M, hot=()):
    return "\\begin{pmatrix}" + "\\\\".join("&".join((f"\\mathbf{{{v}}}" if (r, c) in hot else str(v)) for c, v in enumerate(row)) for r, row in enumerate(M)) + "\\end{pmatrix}"


vec = lambda v: mat([[x] for x in v])
mul = lambda A, B: [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
mod = lambda M, n: [[v % n for v in r] for r in M]
det2 = lambda K: K[0][0] * K[1][1] - K[0][1] * K[1][0]


def inv2(K, n):
    di = pow(det2(K), -1, n)
    return di, [[di * K[1][1] % n, -di * K[0][1] % n], [-di * K[1][0] % n, di * K[0][0] % n]]


def minor(K, i, j):
    m = [[v for c, v in enumerate(r) if c != j] for x, r in enumerate(K) if x != i]
    return det2(m)


det3 = lambda K: sum((-1) ** j * K[0][j] * minor(K, 0, j) for j in range(3))


def inv3(K, n):
    di = pow(det3(K), -1, n)
    adj = [[(-1) ** (i + j) * minor(K, j, i) for j in range(3)] for i in range(3)]
    return di, adj, [[di * v % n for v in r] for r in adj]


neg = lambda v: f"({v})" if v < 0 else str(v)


def line(K, r, p, n):
    s = sum(a * b for a, b in zip(K[r], p))
    return f"${'+'.join(f'{a}{chr(92)}cdot{b}' for a, b in zip(K[r], p))}={s}$"


def hill2(K, n, sym, text, first="1"):
    """eight panels: encrypt one block of two symbols, make the inverse key, decrypt"""
    p = [sym.index(c) for c in text]
    raw = [sum(a * b for a, b in zip(r, p)) for r in K]
    c = [v % n for v in raw]
    d = det2(K)
    di, Ki = inv2(K, n)
    chk = mul(K, Ki)
    assert mod(chk, n) == [[1, 0], [0, 1]]
    back = [sum(a * b for a, b in zip(r, c)) for r in Ki]
    assert [v % n for v in back] == p
    show = lambda ch: "\\textvisiblespace" if ch == " " else ch
    ct = "".join(sym[v] for v in c)
    adj = [[K[1][1], -K[0][1]], [-K[1][0], K[0][0]]]
    return [
        ("1. Letters to numbers", f"\\small ``\\texttt{{{show(text[0])}{show(text[1])}}}'' $\\to\\ {vec(p)}$"),
        ("2. Multiply: row $\\times$ column", f"$ {mat(K)}{vec(p)}={vec(raw)}$\\capt{{{line(K, 0, p, n)}\\\\{line(K, 1, p, n)}}}"),
        (f"3. Take mod {n}", f"${vec(raw)}\\to{vec(c)}$\\\\[1.2mm]\\small ciphertext \\good{{``\\texttt{{{show(ct[0])}{show(ct[1])}}}''}}"),
        ("4. Is the key allowed?", f"$\\det K={K[0][0]}\\cdot{K[1][1]}-{K[0][1]}\\cdot{K[1][0]}={d}$\\\\[1mm]${d}\\bmod {n}={d % n}$\\\\[1mm]$\\gcd({d % n},{n})=1$: \\good{{yes}}"),
        (f"5. Inverse of {d % n} mod {n}", f"${d % n}\\cdot{di}={d % n * di}={d % n * di // n}\\cdot{n}+1$\\\\[1.2mm]so $\\det^{{-1}}=\\mathbf{{{di}}}$"),
        ("6. Inverse key", f"${di}\\cdot{mat(adj)}$\\\\[1mm]$\\to K^{{-1}}={mat(Ki)}$"),
        ("7. Check $K\\cdot K^{-1}$", f"${mat(chk)}$\\\\[1mm]$\\to{mat([[1, 0], [0, 1]])}$ \\good{{right}}"),
        ("8. Decrypt", f"${mat(Ki)}{vec(c)}={vec(back)}$\\\\[1mm]$\\to{vec(p)}=$ \\good{{``\\texttt{{{show(text[0])}{show(text[1])}}}''}}"),
    ], ct


KA2 = [[5, 8], [17, 3]]
di, KI2 = inv2(KA2, 26)
assert (det2(KA2), det2(KA2) % 26, di, KI2) == (-121, 9, 3, [[9, 2], [1, 15]]) and mul(KA2, KI2) == [[53, 130], [156, 79]]
OUT["03_inv2"] = steps(4, [
    ("1. Determinant", "$5\\cdot3-8\\cdot17=-121$\\\\[1mm]$-121+5\\cdot26=\\mathbf{9}$"),
    ("2. Inverse of 9 mod 26", "$9\\cdot3=27=26+1$\\\\[1mm]so $9^{-1}=\\mathbf{3}$"),
    ("3. Swap, change signs, times 3", f"$3\\cdot{mat([[3, -8], [-17, 5]])}={mat([[9, -24], [-51, 15]])}$\\\\[1mm]$\\to{mat(KI2)}$"),
    ("4. Check", f"${mat(KA2)}{mat(KI2)}$\\\\[1mm]$={mat(mul(KA2, KI2))}\\to{mat([[1, 0], [0, 1]])}$"),
])
K3 = [[17, 17, 5], [21, 18, 21], [2, 2, 19]]
d3, adj3, KI3 = inv3(K3, 26)
assert (det3(K3) % 26, d3, KI3) == (23, 17, [[4, 9, 15], [15, 17, 6], [24, 0, 17]]) and det3(K3) == -939
assert al.hill("paymoremoney", K3) == "lnshdlewmtrw" and al.hill("key", K3) == "ugq"
num = lambda t: [ABC.index(c) for c in t]
pay = num("pay")
rawp = [sum(a * b for a, b in zip(r, pay)) for r in K3]
assert rawp == [375, 819, 486]
OUT["03_pay1"] = steps(3, [
    ("1. Letters to numbers", f"\\small ``pay'' $\\to\\ {vec(pay)}$"),
    ("2. Multiply: row $\\times$ column", "\\\\[.6mm]".join(line(K3, r, pay, 26) for r in range(3))),
    ("3. Take mod 26", "\\\\[.6mm]".join(f"${v}={v // 26}\\cdot26+\\mathbf{{{v % 26}}}\\ \\to$ \\good{{{UP[v % 26]}}}" for v in rawp)),
])
BL = [("pay", "LNS"), ("mor", "HDL"), ("emo", "EWM"), ("ney", "TRW")]
assert all(al.hill(a, K3).upper() == b for a, b in BL)
OUT["03_pay4"] = steps(4, [(f"``{a}''", f"$K{vec(num(a))}={vec([sum(x * y for x, y in zip(r, num(a))) for r in K3])}\\to{vec(num(b.lower()))}$\\\\[1mm]\\good{{{b}}}") for a, b in BL])
mins = [[minor(K3, i, j) for j in range(3)] for i in range(3)]
OUT["03_pay3inv"] = steps(3, [
    ("Determinant", f"$17\\cdot{mins[0][0]}-17\\cdot{mins[0][1]}+5\\cdot{mins[0][2]}$\\\\[1mm]$={17 * mins[0][0]}-{17 * mins[0][1]}+{5 * mins[0][2]}={det3(K3)}$\\\\[1mm]${det3(K3)}\\bmod26=\\mathbf{{23}}$,\\enspace $23^{{-1}}=\\mathbf{{17}}$"),
    ("All small determinants, turned, with signs", f"$\\text{{adj}}\\,K={mat(adj3)}$"),
    ("Times 17, mod 26", f"$K^{{-1}}={mat(KI3)}$"),
])
bk = [sum(a * b for a, b in zip(r, num("lns"))) for r in KI3]
assert [v % 26 for v in bk] == pay
OUT["03_pay3dec"] = f"$ {mat(KI3)}{vec(num('lns'))}={vec(bk)}\\to{vec(pay)}=$ \\good{{pay}}"

X, Y = [[5, 8], [17, 3]], [[15, 2], [16, 5]]
KF = mod(mul(Y, KI2), 26)
assert KF == [[7, 8], [19, 3]] and al.hill("friday", KF) == "pqcfku" and mul(Y, KI2) == [[137, 60], [149, 107]]
OUT["03_friday"] = steps(4, [
    ("1. What we know", f"\\small fr $\\to$ PQ,\\enspace id $\\to$ CF\\\\[1mm]$X={mat(X)}$\\\\[1mm]$Y={mat(Y)}$\\capt{{one pair = one column}}"),
    ("2. Turn the formula around", "\\small $Y=K\\cdot X$\\\\[1mm]so \\enspace $\\mathbf{K=Y\\cdot X^{-1}}$"),
    ("3. Inverse of $X$ (Problem 3.7)", f"$X^{{-1}}={mat(KI2)}$"),
    ("4. Multiply, mod 26", f"${mat(mul(Y, KI2))}$\\\\[1mm]$\\to K={mat(KF)}$"),
])
OUT["03_fridaychk"] = steps(3, [(f"``{a}'' $\\to$ {al.hill(a, KF).upper()}", f"${mat(KF)}{vec(num(a))}={vec([sum(x * y for x, y in zip(r, num(a))) for r in KF])}\\to{vec(num(al.hill(a, KF)))}$") for a in ("fr", "id", "ay")])
S27, S29, S30 = ABC + " ", ABC + " ,!", ABC + " ,!."
p18, c18 = hill2([[1, 2], [3, 4]], 27, S27, "pl")
q18, c18b = hill2([[1, 2], [3, 4]], 27, S27, "a ")
assert (c18, c18b) == ("ki", "zx")
OUT["03_f2018"] = steps(4, p18)
OUT["03_f2018b"] = steps(4, [(f"Second block, {t[0].lower()}{t[1:]}", b) for t, b in ((q18[0][0][3:], q18[0][1]), (q18[1][0][3:], q18[1][1]), (q18[2][0][3:], q18[2][1]), (q18[7][0][3:], q18[7][1]))])
m18, c = hill2([[1, 2], [3, 4]], 29, S29, "he")
assert c == "pi"
OUT["03_m2018"] = steps(4, m18)
m19, c = hill2([[1, 2], [3, 5]], 30, S30, "go")
assert c == "e!"
OUT["03_m2019"] = steps(4, m19)
key3 = [sum(a * b for a, b in zip(r, num("key"))) for r in K3]
assert key3 == [358, 786, 484]
OUT["03_f2019"] = steps(3, [
    ("1. Letters to numbers", f"\\small ``key'' $\\to\\ {vec(num('key'))}$"),
    ("2. Multiply", "\\\\[.6mm]".join(line(K3, r, num("key"), 26) for r in range(3))),
    ("3. Take mod 26", "\\\\[.6mm]".join(f"${v}={v // 26}\\cdot26+\\mathbf{{{v % 26}}}\\ \\to$ \\good{{{ABC[v % 26]}}}" for v in key3)),
])
OUT["03_rowcol"] = pic("\\node[inner sep=1pt](m) at (0,0){$\\begin{pmatrix}\\colorbox{c-nowbg}{$k_{11}$}&\\colorbox{c-nowbg}{$k_{12}$}\\\\ \\colorbox{k1}{$k_{21}$}&\\colorbox{k1}{$k_{22}$}\\end{pmatrix}\\begin{pmatrix}p_1\\\\[1mm]p_2\\end{pmatrix}=\\begin{pmatrix}\\colorbox{c-nowbg}{$k_{11}p_1+k_{12}p_2$}\\\\ \\colorbox{k1}{$k_{21}p_1+k_{22}p_2$}\\end{pmatrix}$};\n")

# ------------------------------------------------------------------ one-time pad
S27u = S27
OTC = "ankyodkyurepfjbyojdsplreyiunofdoiuerfpluyts"
OK1, OK2 = "pxlmvmsydofuyrvzwc tnlebnecvgdupahfzzlmnyih", "pftgpmiydgaxgoufhklllmhsqdqogtewbqfgyovuhwt"
dec = lambda k: "".join(S27u[(S27u.index(c) - S27u.index(x)) % 27] for c, x in zip(OTC, k))
assert dec(OK1) == "mr mustard with the candlestick in the hall" and dec(OK2) == "miss scarlet with the knife in the library "
HK1, HK2 = "pxlmvmsydoftyrvzwc tnlebnecvgdupahfzzlmnyih", "mfugpmiydgaxgoufhklllmhsqdqogtewbqfqyovuhwt"      # as printed in the handout
assert [i + 1 for i, (a, b) in enumerate(zip(OK1, HK1)) if a != b] == [12] and [i + 1 for i, (a, b) in enumerate(zip(OK2, HK2)) if a != b] == [1, 3, 36]
OUT["03_hwrong"] = f"\\texttt{{{dec(HK1)}}} and \\texttt{{{dec(HK2).strip()}}}"


def otp():
    g = Grid(.355, .44, "\\scriptsize\\ttfamily")
    sp = lambda c: "\\textvisiblespace" if c == " " else c
    for r, (row, f, t) in enumerate(((OTC.upper(), "c-readbg", "ciphertext"), (OK1, None, "key 1"), (dec(OK1), "c-goodbg", "plaintext 1"), (OK2, None, "key 2"), (dec(OK2), "k4", "plaintext 2"))):
        y = r + (.5 if r > 0 else 0) + (.5 if r > 2 else 0)
        g.text(y, -.8, t, "c-mute", anchor="east", font="\\scriptsize")
        for i, c in enumerate(row):
            g.cell(y, i, sp(c), f, bold=r in (2, 4), line="c-line!70", lw=.3)
    return g.tex()


OUT["03_otp"] = otp()
OUT["03_otp1"] = steps(4, [
    ("The code", "\\small a\\,=\\,0, \\dots, z\\,=\\,25,\\\\space\\,=\\,26\\capt{27 symbols, so mod 27.}"),
    ("Encrypt: plus", "\\small $C=(P+K)\\bmod27$\\\\[1mm]m\\,+\\,p: $12+15=27\\to0$ = \\good{A}"),
    ("Decrypt: minus, key 1", "\\small $P=(C-K)\\bmod27$\\\\[1mm]A\\,$-$\\,p: $0-15+27=12$ = \\good{m}"),
    ("The same with key 2", "\\small second letter N\\,=\\,13:\\\\[1mm]key 1: $13-23+27=17$ = \\good{r}\\\\key 2: $13-5=8$ = \\good{i}"),
])

# ------------------------------------------------------------------ transposition
RF = "meetmeafterthetogaparty"
assert al.rail_fence(RF).upper() == "MEMATRHTGPRYETEFETEOAAT"


def rail(n=len(RF)):
    g = Grid(.6, .56, "\\small\\ttfamily")
    for i, c in enumerate(RF):
        g.cell(i % 2, i, c, "k1" if i % 2 == 0 else "k4", bold=True)
        if i:
            g.raw(f"\\draw[c-now,line width=.7pt] ({(i - 1) * .6 + .17:.2f},{-(i - 1) % 2 * 0 - ((i - 1) % 2) * .56 + (-.2 if (i - 1) % 2 == 0 else .2):.2f})--({i * .6 - .17:.2f},{-(i % 2) * .56 + (.2 if i % 2 else -.2):.2f});\n")
    return g.tex()


OUT["03_rail"] = rail()
r1, r2 = al.rail_fence(RF).upper()[:12], al.rail_fence(RF).upper()[12:]
OUT["03_railout"] = f"\\colorbox{{k1}}{{\\texttt{{{r1}}}}}\\colorbox{{k4}}{{\\texttt{{{r2}}}}}"
MSG = "attackpostponeduntiltwoamxyz"
CK = [4, 3, 1, 2, 5, 6, 7]
cc, crows, order = al.columnar(MSG, CK)
assert cc.upper() == "TTNAAPTMTSUOAODWCOIXKNLYPETZ" and order == [2, 3, 1, 0, 4, 5, 6]
KCOL = {1: "k1", 2: "k2", 3: "k3", 4: "k4", 5: "k5", 6: "k6", 7: "k7"}


def cols(show, fill=True):
    g = Grid(.52, .46, "\\small\\ttfamily")
    for c, k in enumerate(CK):
        g.cell(0, c, str(k), KCOL[k] if k in show else "c-soft", bold=True, line="c-mute", font="\\small")
        for r in range(4):
            t = crows[r][c] if fill else ""
            pad = r == 3 and c > 3
            g.cell(r + 1.15, c, t, KCOL[k] if k in show else None, "c-mute" if pad and k not in show else None, bold=k in show)
    return g.tex()


part = lambda n: "".join(f"\\colorbox{{{KCOL[k]}}}{{\\texttt{{{cc.upper()[4 * (k - 1):4 * k]}}}}}" for k in range(1, n + 1))
OUT["03_col"] = steps(4, [
    ("1. Write it row by row", cols(()) + "\\capt{under the key. Fill the last row with any letters (x y z).}"),
    ("2. Read the column with key 1", cols((1,)) + f"\\\\[1mm]{part(1)}"),
    ("3. Then key 2, 3, 4", cols((1, 2, 3, 4)) + f"\\\\[1mm]{part(4)}"),
    ("4. Then 5, 6, 7", cols(range(1, 8)) + "\\capt{All letters are out.}"),
])
OUT["03_colout"] = part(7)

# ------------------------------------------------------------------ steganography
OUT["03_steg"] = steps(4, [
    ("Mark letters", P("\\node[font=\\ttfamily,inner sep=1pt] at (0,0){th\\textcolor{c-now}{\\textbf{\\.{e}}} cat s\\textcolor{c-now}{\\textbf{\\.{a}}}\\textcolor{c-now}{\\textbf{\\.{t}}}};\n", "Go over some printed letters with a pencil.")),
    ("Invisible ink", P("\\pic at (0,0){doc=c-dim};\\draw[line width=1.4pt,draw=c-now] (.75,-.3)..controls(.55,-.05)and(.95,.0)..(.75,.3);\\draw[msg] (1.1,0)--(1.7,0);\\pic at (2.1,0){doc};\n", "Nothing to see. Warm the paper and the text appears.")),
    ("Correction ribbon", P("\\node[font=\\ttfamily,inner sep=1pt] at (0,.15){typed line};\\node[font=\\ttfamily,inner sep=1pt,text=c-line] at (0,-.2){hidden line};\n", "Type between the lines with white ribbon. Visible only in strong light.")),
    ("First letters", P("\\node[font=\\small,inner sep=1pt,align=left] at (0,0){\\now{H}ot \\now{e}ggs, \\now{l}ittle \\now{p}epper};\\path (0,.35)(0,-.3);\n", "The first letters of the words are the message.")),
])
STEG = "Apparently neutral's protest is thoroughly discounted and ignored. Isman hard hit. Blockade issue affects pretext for embargo on by-products, ejecting suets and vegetable oils."
second = "".join(w.lstrip("(")[1] for w in STEG.split()).upper()
assert second == "PERSHINGSAILSFROMNYJUNEI"
OUT["03_apparent"] = "\\setlength{\\fboxsep}{.7pt}" + " ".join(f"{w[0]}\\colorbox{{c-nowbg}}{{\\textbf{{{w[1]}}}}}{w[2:]}" for w in STEG.split())
FILE = ["00011101", "00111101", "00010100", "00111001", "00011100", "00010001", "11011101", "11111101"]
HID = f"{ord('A'):08b}"
NEW = [b[:7] + h for b, h in zip(FILE, HID)]
assert HID == "01000001" and NEW == ["00011100", "00111101", "00010100", "00111000", "00011100", "00010000", "11011100", "11111101"]


def lsb():
    g = Grid(.235, .44, "\\scriptsize\\ttfamily")
    g.text(0, -1.0, "file", "c-mute", anchor="east", font="\\footnotesize")
    g.text(1.6, -1.0, "bits of ``A''", "c-mute", anchor="east", font="\\footnotesize")
    g.text(3.2, -1.0, "new file", "c-mute", anchor="east", font="\\footnotesize")
    for j, (a, h, b) in enumerate(zip(FILE, HID, NEW)):
        o = j * 8.8
        for i in range(8):
            last = i == 7
            g.cell(0, o + i, a[i], "c-readbg" if last else None, line="c-line!70", lw=.3, bold=last)
            g.cell(3.2, o + i, b[i], ("c-nowbg" if a[i] != b[i] else "c-goodbg") if last else None, line="c-line!70", lw=.3, bold=last)
        g.cell(1.6, o + 7, h, "k5", bold=True, line="c-mute")
        g.arrow((2.05, o + 7), (2.72, o + 7), "c-now", .8, shrink=0)
    return g.tex()


OUT["03_lsb"] = lsb()
OUT["03_pixel"] = pic("\\definecolor{pa}{RGB}{90,140,201}\\definecolor{pb}{RGB}{90,140,200}\\fill[pa] (0,0) rectangle (1.5,.8);\\fill[pb] (4.6,0) rectangle (6.1,.8);\\draw[msg] (1.8,.4)--(4.3,.4);\n"
                      "\\node[small,anchor=north] at (.75,-.05){red 90, green 140, blue 20\\textbf{1}};\\node[small,anchor=north] at (5.35,-.05){red 90, green 140, blue 20\\textbf{0}};\\node[small,anchor=south] at (3.05,.42){change the last bit};\\node[small,anchor=west] at (6.6,.4){No eye can see the difference.};\n")
OUT["03_card"] = pic("\\begin{scope}[scale=.8,transform shape]" + wheel(3) + "\\end{scope}\\node[font=\\large\\ttfamily,anchor=west] at (1.7,.45){plain};\\draw[msg] (2.45,.2)--(2.45,-.25);\\node[font=\\large\\ttfamily\\bfseries,anchor=west,text=c-good] at (1.7,-.5){SODLQ};\n")
