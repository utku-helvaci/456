"""Pictures of topic 02 (physical security: locks, attacks on locks, cards and codes, biometrics, password files, direct attacks, ATMs)."""
import hashlib

from figs import bitrow, pic, steps, tab, talk
from gen_intro import man
from gen_malware import P

OUT = {}

# ------------------------------------------------------------------ a pin tumbler lock, cut open. Same colours as on the slides:
# housing green, plug yellow, key pins red, driver pins blue. The shear line is y = 0
AP = [.42, .58, .34, .62, .48]              # lengths of the five key pins
XP = [.55 + .6 * i for i in range(5)]
DRV, LOW = .5, .74                          # length of a driver pin; how deep the pins hang without a key
KEYCOL = "draw=c-mute,fill=c-gray!60,line width=.6pt,line join=round"


def side(bottoms, drivers=None, key=None, extra="", marks=True, handle=True):
    """bottoms = lower end of every key pin, drivers = lower end of every driver pin (None: they sit on the key pins), key = depth of the five cuts"""
    out = ["\\fill[k2] (0,-1.12) rectangle (3.55,1.45);\\fill[k5] (0,-.95) rectangle (3.55,0);\\draw[ic,draw=c-mute] (0,-1.12) rectangle (3.55,1.45);\\fill[white] (0,-.82) rectangle (3.35,-.27);\n"]
    for x in XP:
        out.append(f"\\fill[white] ({x - .13:.2f},-.3) rectangle ({x + .13:.2f},1.28);\n")
    if key is not None:
        pts = ["(-.08,-.8)", "(-.08,-.27)"]
        for x, d in zip(XP, key):
            pts += [f"({x - .22:.2f},-.27)", f"({x - .08:.2f},{-d:.2f})", f"({x + .08:.2f},{-d:.2f})", f"({x + .22:.2f},-.27)"]
        out.append(f"\\draw[{KEYCOL}] " + "--".join(pts + ["(3.28,-.45)", "(3.1,-.8)"]) + "--cycle;\n")
        if handle:
            out.append(f"\\draw[{KEYCOL}] (-.5,-.52) circle (.44);\\draw[draw=c-mute,fill=white] (-.66,-.52) circle (.1);\n")
    blocked = []
    for i, (x, a, b) in enumerate(zip(XP, AP, bottoms)):
        top = b + a
        d = top if drivers is None else drivers[i]
        out.append(f"\\draw[ic,line width=.5pt,draw=c-bad,fill=c-bad!55] ({x - .11:.2f},{b:.2f})--({x - .11:.2f},{top:.2f})--({x + .11:.2f},{top:.2f})--({x + .11:.2f},{b:.2f})--({x:.2f},{b - .05:.2f})--cycle;\n"
                   f"\\draw[ic,line width=.5pt,draw=c-read,fill=c-read!50] ({x - .11:.2f},{d:.2f}) rectangle ({x + .11:.2f},{d + DRV:.2f});\n"
                   f"\\draw[draw=c-mute,line width=.5pt,decorate,decoration={{zigzag,amplitude=.7mm,segment length={(1.27 - d - DRV) * 1.8:.2f}mm}}] ({x:.2f},{d + DRV:.2f})--({x:.2f},1.27);\n")
        if (b < -.005 and top > .02) or (d < -.02 and d + DRV > 0):
            blocked.append(x)
    out.append("\\draw[draw=c-name,line width=.9pt,dash pattern=on 2pt off 1.2pt] (-.12,0)--(3.7,0);\n")
    if marks:
        out += [f"\\draw[c-bad,line width=1pt] ({x:.2f},0) circle (.17);\n" for x in blocked]
    return "".join(out) + extra, blocked


def turned(ok, x=4.15, y=0):
    """how the lock looks from the front"""
    a = 38 if ok else 0
    return (f"\\draw[ic,draw=c-mute,fill=k2] ({x},{y}) circle (.46);\\draw[ic,draw=c-mute,fill=k5] ({x},{y}) circle (.31);\\draw[line width=2.4pt,draw=c-ink] ([shift={{({x},{y})}}]{90 - a}:.2)--([shift={{({x},{y})}}]{270 - a}:.2);\n"
            + (f"\\draw[msgok,line width=1pt] ([shift={{({x},{y})}}]120:.58) arc (120:40:.58);\n" if ok else ""))


SHEAR = "\\node[lab,anchor=west] at (3.68,.62){shear line};\\draw[labar] (4.3,.5)--(3.72,.05);\n"
none, b0 = side([-LOW] * 5)
right, b1 = side([-a for a in AP], key=AP)
WR = [.55, .42, .5, .45, .6]
wrong, b2 = side([-w for w in WR], key=WR)
assert (len(b0), len(b1), len(b2)) == (5, 0, 5)
OUT["02_pin"] = steps(3, [
    ("1. No key: blocked", P(none + SHEAR + turned(False, y=-.35), "Springs push the pins down. The \\rd{driver pins} stand \\textbf{across} the line, so the plug cannot turn.")),
    ("2. The right key: it turns", P(right + turned(True, 4.15, -.35), "The cuts lift every pin just so far that the gap is \\textbf{on the line}. Nothing crosses it: \\good{turn}.")),
    ("3. A wrong key: blocked", P(wrong + turned(False, 4.15, -.35), "Some pins are too high, others too low. \\textbf{One} wrong pin is enough.")),
])
OUT["02_legend"] = pic("".join(f"\\draw[ic,draw=c-mute,fill={f}] ({x},-.13) rectangle ({x + .32},.13);\\node[small,anchor=west] at ({x + .38},0){{{t}}};\n" for x, f, t in (
    (0, "k2", "housing (fixed)"), (3.4, "k5", "plug (must turn)"), (7.0, "c-bad!55", "key pins"), (9.4, "c-read!50", "driver pins"), (12.2, "c-gray!60", "key"))))


def tools(hook, y):
    """a pick with its tip under pin number `hook`, and the tension tool at the bottom of the keyway"""
    x = XP[hook]
    return (f"\\draw[line width=1.6pt,draw=c-mute,line cap=round] (-1.0,-.62)--({x - .16:.2f},-.62)--({x:.2f},{y:.2f});\\draw[line width=1.6pt,draw=c-ink,line cap=round] (-.35,-1.45)--(-.35,-.76)--(.35,-.76);\n")


D1 = [-LOW + a for a in AP]
one = [D1[0], D1[1], .0, D1[3], D1[4]]
p1, _ = side([-LOW] * 5, extra=tools(2, -.62) + "\\draw[msg] (-.62,-1.38) arc (200:320:.24);\n", marks=False)
p2, _ = side([-LOW, -LOW, -AP[2], -LOW, -LOW], extra=tools(2, -AP[2] - .06), marks=False)
p3, b3 = side([-LOW] * 5, drivers=[0] * 5, extra=tools(4, -.62), marks=False)
assert not b3
OUT["02_pick"] = steps(3, [
    ("1. Turn a little", P(p1 + turned(False, 4.15, -.35), "The \\textbf{tension tool} turns the plug softly. No lock is made perfectly, so \\textbf{one} pin is tighter than the others.")),
    ("2. Lift this one pin", P(p2 + "\\draw[c-now,line width=1.3pt] (1.75,0) circle (.19);" + turned(False, 4.15, -.35), "The \\textbf{pick} (feeler) lifts it until the gap is on the line. The driver pin stays up.")),
    ("3. One pin after the other", P(p3 + turned(True, 4.15, -.35), "All driver pins are above the line: the plug turns. Nothing is broken.")),
])
BK = [.72] * 5
q1, _ = side([-LOW + .04] * 5, key=BK, marks=False)
q2, _ = side([-LOW + .04] * 5, key=BK, marks=False, extra="\\draw[line width=2.2pt,draw=c-plain,line cap=round] (-1.7,.75)--(-1.25,-.35);\\draw[ic,draw=c-ink,fill=c-mute] (-1.42,-.72) rectangle (-1.02,-.3);\\draw[msgbad] (-1.72,-.5)--(-1.44,-.5);\n")
q3, b4 = side([-LOW + .04] * 5, drivers=[.1, .16, .08, .18, .12], key=BK, marks=False)
assert not b4
OUT["02_bump"] = steps(3, [
    ("1. A bump key: every cut is very deep", P(q1 + turned(False, 4.15, -.35), "One bump key for each brand of locks. Push it in, then pull it back a little.")),
    ("2. Turn softly and hit it", P(q2 + turned(False, 4.15, -.35), "The teeth hit the \\bad{key pins}. They give the energy on to the \\rd{driver pins}.")),
    ("3. For a moment all drivers jump", P(q3 + turned(True, 4.15, -.35), "In this moment nothing crosses the line: the plug turns. Fast, and \\textbf{no damage}.")),
])
OUT["02_bypass"] = steps(2, [
    ("Pick: work on the lock", P("\\draw[ic,draw=c-mute,fill=k4!50] (0,-.7) rectangle (1.5,.7);" + turned(True, .95, 0) + "\\draw[line width=1.4pt,draw=c-mute] (-.6,-.35)--(.8,-.05);\n", "Do inside the lock what the right key does.")),
    ("Bypass: go around the lock", P("\\draw[ic,draw=c-mute,fill=k4!50] (0,-.7) rectangle (1.5,.7);\\draw[ic,draw=c-mute,fill=c-soft] (1.6,-.7) rectangle (2.2,.7);\\draw[ic,draw=c-ink,fill=c-mute] (1.3,-.12) rectangle (1.85,.12);\\draw[line width=2pt,draw=c-bad] (2.6,.75)--(1.55,.05);\\node[lab,anchor=west] at (2.7,.6){a thin card pushes the bolt back};\\path (-1.2,0);\n",
                                    "Move the \\textbf{bolt} without using the lock.")),
])


# ------------------------------------------------------------------ other locks, from the front
def disc(x, a, n):
    return (f"\\draw[ic,draw=c-mute,fill=k1] ({x},0) circle (.4);\\fill[white,rotate around={{{a}:({x},0)}}] ({x - .08},.2) rectangle ({x + .08},.43);\\draw[ic,draw=c-mute,rotate around={{{a}:({x},0)}}] ({x - .08},.39)--({x - .08},.2)--({x + .08},.2)--({x + .08},.39);\n"
            f"\\node[small] at ({x},-.02){{\\textbf{{{n}}}}};\n")


def wafer(x, y):
    return (f"\\draw[ic,draw=c-mute,fill=k2] ({x},0) circle (.62);\\draw[ic,draw=c-mute,fill=k5] ({x},0) circle (.42);\\draw[ic,line width=.6pt,draw=c-bad,fill=c-bad!45] ({x - .15},{y - .36}) rectangle ({x + .15},{y + .36});\\fill[white] ({x - .08},{y - .1}) rectangle ({x + .08},{y + .14});\n")


TUB = "\\draw[ic,draw=c-mute,fill=k2] (0,0) circle (.68);\\draw[ic,draw=c-mute,fill=k5] (0,0) circle (.5);\\draw[ic,draw=c-mute,fill=white] (0,0) circle (.27);" + "".join(f"\\draw[ic,line width=.5pt,draw=c-bad,fill=c-bad!55] ({90 + 360 / 7 * i:.1f}:.39) circle (.075);" for i in range(7)) + "\n"
OUT["02_locks"] = steps(4, [
    ("Tubular (radial) lock", P(TUB + f"\\draw[{KEYCOL}] (1.75,0) circle (.4);\\draw[draw=c-mute,fill=white] (1.75,0) circle (.22);" + "".join(f"\\fill[white] ([shift={{(1.75,0)}}]{90 + 360 / 7 * i:.1f}:.41) circle (.065);" for i in range(7)) + "\\node[tiny,anchor=north] at (1.75,-.45){key};\n",
                                "The same idea, but 6--8 pins \\textbf{in a circle}. In car alarms and vending machines. Easy to pick with a special tool, and the tool is then a new key.")),
    ("Wafer lock", P(wafer(0, -.16) + wafer(1.7, 0) + "\\node[tiny,anchor=north] at (0,-.66){no key};\\node[tiny,anchor=north] at (1.7,-.66){right key};\n", "Flat \\bad{plates} (wafers), each in one piece. Without the key they stick out of the plug. In cars and filing cabinets: \\textbf{medium} security.")),
    ("Combination lock", P(disc(0, 0, 9) + disc(1.0, 0, 2) + disc(2.0, 0, 4) + "\\draw[ic,draw=c-ink,fill=c-mute] (-.45,.5) rectangle (2.45,.62);" + "".join(f"\\fill[c-mute] ({x - .05},.24) rectangle ({x + .05},.52);" for x in (0, 1, 2)) + "\n",
                           "No key, only a code. Every ring has a notch. With \\textbf{9--2--4} all three notches stand in one line and the bar can move.")),
    ("Electronic lock", P("".join(f"\\node[draw=c-mute,fill=white,minimum size=.34cm,inner sep=0pt,font=\\tiny] at ({.36 * c},{.36 - .36 * r}){{{t}}};" for r, row in enumerate(("123", "456", "789")) for c, t in enumerate(row)) + "\\draw[msg] (1.05,0)--(1.55,0);\\node[tag=c-now,anchor=west] at (1.6,0){motor or\\\\magnet};\\path (0,-.7);\n",
                          "A keypad and a \\textbf{PIN} (usually 4--6 digits). A current moves the bolt. Also with card or phone.")),
])

# ------------------------------------------------------------------ bar codes (a real UPC-A code) and a real QR code
LC = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"]
NUM = "01234567890"
chk = (10 - (3 * sum(int(v) for v in NUM[::2]) + sum(int(v) for v in NUM[1::2])) % 10) % 10
assert chk == 5
FULL = NUM + str(chk)
bars = "101" + "".join(LC[int(v)] for v in FULL[:6]) + "01010" + "".join("".join("10"[int(b)] for b in LC[int(v)]) for v in FULL[6:]) + "101"
assert len(bars) == 95


def barcode(w=.03, h=1.0):
    out = [f"\\fill[c-ink] ({i * w:.3f},0) rectangle ({(i + 1.04) * w:.3f},{h});" for i, b in enumerate(bars) if b == "1"]
    return "".join(out) + f"\\node[font=\\tiny\\ttfamily,anchor=north,inner sep=1pt] at ({95 * w / 2:.2f},0){{{FULL[0]} {FULL[1:6]} {FULL[6:11]} {FULL[11]}}};\n"


# qrencode -t ASCII -m 0 -l M "CMPE455"
QRROWS = ["111111101110001111111", "100000100101001000001", "101110100001101011101", "101110101111001011101", "101110101110101011101", "100000101011001000001", "111111101010101111111",
          "000000001111100000000", "100010111011011111001", "000000000111100100010", "010111100101001111000", "001001011100011010111", "111010110100111000011", "000000001100111001110",
          "111111101000110001101", "100000100011100101011", "101110101011001110011", "101110100101100001011", "101110100001001111100", "100000100010011010001", "111111101000111100111"]


def qr(w=.062):
    return "".join(f"\\fill[c-ink] ({c * w:.3f},{-r * w:.3f}) rectangle ({(c + 1.03) * w:.3f},{-(r + 1.03) * w:.3f});" for r, row in enumerate(QRROWS) for c, b in enumerate(row) if b == "1") + "\n"


CHIP = "\\draw[ic,draw=c-head,fill=c-read!12,rounded corners=.8mm] (0,0) rectangle (1.75,1.1);\\draw[ic,draw=c-plain,fill=k5] (.22,.42) rectangle (.68,.8);\\draw[line width=.4pt,draw=c-plain] (.22,.61)--(.68,.61)(.45,.42)--(.45,.8);\n"
WAVE = lambda x, y, s=1, col="c-now": "".join(f"\\draw[ic,draw={col}] ({x},{y}) ++({-35 if s > 0 else 145}:{r}) arc ({-35 if s > 0 else 145}:{35 if s > 0 else 215}:{r});" for r in (.18, .32, .46))
TAG = lambda x, y: f"\\draw[ic,draw=c-head,fill=c-soft] ({x - .34},{y - .34}) rectangle ({x + .34},{y + .34});\\draw[line width=.5pt,draw=c-plain] ({x - .27},{y - .27}) rectangle ({x + .27},{y + .27})({x - .2},{y - .2}) rectangle ({x + .2},{y + .2});\\fill[c-ink] ({x - .08},{y - .08}) rectangle ({x + .08},{y + .08});\n"
OUT["02_codes"] = steps(4, [
    ("Barcode (1 dimension)", P(barcode(), "Lines of different width = a number. Made for supermarkets.")),
    ("QR code (2 dimensions)", P(qr(), "Squares = text or a web address. More data, repairs small errors. (Denso Wave, 1994.) Scan it!")),
    ("Smart card", P(CHIP, "A \\textbf{chip}, often a small computer: it can store \\emph{and calculate}.")),
    ("RFID tag", P("\\node[tag=c-head] at (0,0){reader};" + WAVE(.6, 0) + TAG(1.9, 0) + "\\node[tiny,anchor=north] at (1.9,-.36){chip + antenna};\\path (0,.5);\n", "Sends its number by \\textbf{radio}. Most tags have no battery: the reader gives the energy.")),
])
OUT["02_scan"] = steps(4, [
    ("1. Encoding", P("\\node[tag=c-line] at (0,0){text};\\draw[msg] (.5,0)--(1.1,0);\\begin{scope}[xshift=1.3cm,yshift=3.6mm]" + qr(.036) + "\\end{scope}", "Data become black and white squares.")),
    ("2. Scanning", P("\\begin{scope}[yshift=3.6mm]" + qr(.036) + "\\end{scope}\\draw[c-now,line width=1pt] (-.02,.09) rectangle (.27,.38)(.49,.09) rectangle (.78,.38)(-.02,-.42) rectangle (.27,-.13);\\draw[msg] (1.0,0)--(1.6,0);\\pic at (1.95,0){phone};\n", "The three \\now{big squares} show where it is and how it is turned.")),
    ("3. Decoding", P("\\pic at (0,0){phone};\\draw[msg] (.35,0)--(.95,0);\\node[tag=c-line,anchor=west] at (1.0,0){text};\n", "Back to the text.")),
    ("4. Action", P("\\pic at (0,0){phone};\\draw[msg] (.35,0)--(.95,0);\\pic at (1.5,0){cloud};\n", "Open a page, pay, join the Wi-Fi.")),
])
PH, BS = ("P", "phone", "phone"), ("B", "base station", "ap")
OUT["02_gsm"] = steps(4, [
    ("1. ``Here I am''", talk([PH, BS], [("P", "B", "IMSI", "msg")], {"P": [("secret key $K$", "old")], "B": [("finds $K$ of this IMSI", "now")]}, gap=2.7)),
    ("2. Challenge", talk([PH, BS], [("B", "P", "$R$", "msg")], {"P": [("secret key $K$", "old")], "B": [("random $R$, 128 bits", "now")]}, gap=2.7)),
    ("3. Response", talk([PH, BS], [("P", "B", "$E_K(R)$", "msg")], {"P": [("computes $E_K(R)$", "now")], "B": [("key $K$", "old")]}, gap=2.7)),
    ("4. Compare", talk([PH, BS], [("B", "P", "welcome", "msgok")], {"P": [("secret key $K$", "old")], "B": [("own $E_K(R)$: equal", "good")]}, gap=2.7)),
])

# ------------------------------------------------------------------ biometrics
STO, GOOD, OTHER = "1011001011010110", "1011011011010110", "0110100111001011"
same = lambda a, b: sum(x == y for x, y in zip(a, b))
sg, so = same(STO, GOOD), same(STO, OTHER)
assert (sg, so) == (15, 6)


def feature(v):
    return bitrow(v, {i: ("c-goodbg" if x == y else "c-badbg") for i, (x, y) in enumerate(zip(STO, v))}, cw=.32, ch=.4)


OUT["02_bioflow"] = pic("\\pic[scale=1.1] at (0,0){person};\\node[small,anchor=north] at (0,-.45){finger, eye, voice};\\draw[msg] (.6,0)--(1.9,0);\\node[flow](r) at (2.7,0){reader};\\draw[msg] (r)--(4.75,0);\\node[tag=c-now,anchor=west](f) at (4.8,0){\\textbf{feature vector}\\\\\\scriptsize numbers that describe it};\n"
                        "\\draw[msg] (f)--(9.2,0);\\node[flow,anchor=west](c) at (9.25,0){compare};\\node[tag=c-read](v) at (10.05,1.3){\\textbf{reference vector}\\enspace \\scriptsize stored earlier};\\draw[msgread] (v.south -| c.north)--(c.north);\n"
                        "\\draw[msgok] (c)--(12.6,.35);\\draw[msgbad] (c)--(12.6,-.35);\\node[small,anchor=west] at (12.65,.4){similar enough: \\good{match}};\\node[small,anchor=west] at (12.65,-.4){else: \\bad{no match}};\n")
OUT["02_biocmp"] = steps(2, [
    ("The right finger, a little wet", f"{{\\scriptsize stored}}\\enspace {bitrow(STO, {}, cw=.32, ch=.4)}\\\\[1mm]{{\\scriptsize now}}\\enspace\\enspace {feature(GOOD)}\\capt{{{sg} of 16 are equal: \\good{{match}}. It is \\textbf{{never}} exactly the same.}}"),
    ("Another finger", f"{{\\scriptsize stored}}\\enspace {bitrow(STO, {}, cw=.32, ch=.4)}\\\\[1mm]{{\\scriptsize now}}\\enspace\\enspace {feature(OTHER)}\\capt{{{so} of 16 are equal: \\bad{{no match}}.}}"),
])
OUT["02_bioreq"] = steps(4, [
    ("Universality", "Almost \\textbf{every} person has it."),
    ("Distinctiveness", "It is clearly \\textbf{different} from person to person."),
    ("Permanence", "It does \\textbf{not change} much with time."),
    ("Collectability", "It can be \\textbf{measured} easily."),
])
JAIN = [("DNA", "HHHL"), ("Iris", "HHHM"), ("Fingerprint", "MHHM"), ("Retina", "HHML"), ("Face", "HLMH"), ("Voice", "MLLM"), ("Gait (way of walking)", "MLLH"), ("Signature with a pen", "LLLH")]
mark = {"H": "\\cellcolor{c-goodbg}high", "M": "\\cellcolor{k5!55}medium", "L": "\\cellcolor{c-badbg}low"}
OUT["02_biotab"] = tab([["", "universal", "distinct", "permanent", "easy to collect"]] + [[n] + [mark[v] for v in s] for n, s in JAIN], "lcccc", size="\\small")

# ------------------------------------------------------------------ password files: real SHA-256 values
h8 = lambda t: hashlib.sha256(t.encode()).hexdigest()[:8].upper()
USERS = [("alice", "summer", "71"), ("bob", "k9!Tz#4w", "05"), ("carol", "summer", "38")]
DICT = ["apple", "caesar", "dragon", "summer"]
plainf = [["user", "$h(P)$"]] + [[u, f"\\texttt{{{h8(p)}}}"] for u, p, _ in USERS]
assert h8("summer") == plainf[1][1][8:16] and plainf[1][1] == plainf[3][1] != plainf[2][1]
saltf = [["user", "salt $S$", "$h(S||P)$"]] + [[u, s, f"\\texttt{{{h8(s + p)}}}"] for u, p, s in USERS]
assert len({r[2] for r in saltf}) == 4
redf = [[c if i in (0, 2) else f"\\bad{{{c}}}" for c in r] for i, r in enumerate(plainf)]
OUT["02_pwfile"] = steps(3, [
    ("The password file", tab(plainf, "ll", size="\\small") + "\\capt{Not the passwords, only their \\textbf{hash values}. Nobody can calculate back.}"),
    ("Login of alice", P(man(0, "alice") + "\\draw[msg] (.5,.1)--node[small,above]{summer}(1.75,.1);\\node[flow](h) at (2.15,.1){$h$};\\draw[msg] (h)--(3.0,.1);\\node[small,anchor=west] at (3.0,.1){\\texttt{" + h8("summer") + "}};\n", "The same value as in the file: \\good{welcome}.")),
    ("But two equal passwords show", tab(redf, "ll", size="\\small") + "\\capt{\\bad{alice} and \\bad{carol} have the \\textbf{same} password: everybody can see it.}"),
])
OUT["02_dict"] = steps(2, [
    ("1. The attacker prepares a list, once", tab([["word", "$h$(word)"]] + [[w, f"\\texttt{{{h8(w)}}}"] for w in DICT[:-1]] + [["\\now{summer}", f"\\now{{\\texttt{{{h8('summer')}}}}}"]], "ll", size="\\small") + "\\capt{All common words, names, pets, birthdays: fewer than 100\\,000 entries.}"),
    ("2. Compare with the stolen file", tab([r if i != 1 and i != 3 else [f"\\now{{{c}}}" for c in r] for i, r in enumerate(plainf)], "ll", size="\\small") + "\\capt{Found: alice and carol use \\now{summer}. The password of bob is in no list.}"),
])
dsalt = [["word", "$h$(05$||$word)", "$h$(38$||$word)", "$h$(71$||$word)"]] + [[w] + [f"\\texttt{{{h8(s + w)}}}" for s in ("05", "38", "71")] for w in ("dragon", "summer")]
OUT["02_salt"] = steps(2, [
    ("The file with salt", tab(saltf, "lll", size="\\small") + "\\capt{The \\textbf{salt} is a random number, a new one for every user. Same password, but now \\textbf{different} hash values.}"),
    ("The list is not enough any more", "{\\footnotesize\\setlength{\\tabcolsep}{4pt}" + tab(dsalt, "llll") + "}\\capt{The attacker needs every word with every possible salt.}"),
])
SPACE = 2 ** 32 * 500000
assert SPACE == 2147483648000000 and 50000 + 1000 + 1000 + 10000 + 36525 == 98525
OUT["02_words"] = tab([["common English words", "first names", "pet names", "last names", "dates in 100 years", "sum"], ["50\\,000", "1\\,000", "1\\,000", "10\\,000", "36\\,525", "\\textbf{98\\,525}"]], "cccccc", size="\\footnotesize")


# ------------------------------------------------------------------ direct attacks on computers
def keyboard(x, y, s=1.0):
    return f"\\draw[ic,draw=c-head,fill=c-soft,rounded corners=.4mm] ({x},{y}) rectangle ({x + 1.15 * s:.2f},{y + .46 * s:.2f});" + "".join(f"\\fill[c-mute!70] ({x + (.08 + .13 * c) * s:.3f},{y + (.07 + .13 * r) * s:.3f}) rectangle ({x + (.17 + .13 * c) * s:.3f},{y + (.16 + .13 * r) * s:.3f});" for r in range(3) for c in range(8)) + "\n"


CAM = lambda x, y, m=1: f"\\draw[ic,draw=c-mute,fill=c-mute!30] ({x - .22},{y - .14}) rectangle ({x + .22},{y + .14});\\draw[ic,draw=c-mute,fill=c-mute!60] ({x + m * .22},{y - .08})--({x + m * .38},{y - .15})--({x + m * .38},{y + .15})--({x + m * .22},{y + .08})--cycle;\n"
MIC = lambda x, y: f"\\draw[ic,draw=c-bad,fill=c-badbg] ({x - .1},{y}) rectangle ({x + .1},{y + .36});\\draw[ic,draw=c-bad] ({x - .18},{y + .14}) arc (180:360:.18);\\draw[ic,draw=c-bad] ({x},{y - .04})--({x},{y - .2})({x - .14},{y - .2})--({x + .14},{y - .2});\n"
OUT["02_env"] = steps(3, [
    ("Electricity", P("\\pic at (0,0){pc};\\draw[line width=1.4pt,draw=c-now] (.9,.4)--(.72,.05)--(.98,.05)--(.8,-.3);\n", "The computer needs steady power \\textbf{without a break}.")),
    ("Temperature", P("\\pic at (0,0){pc=c-bad};\\node[tag=c-bad,anchor=west] at (.65,.05){too hot};\n", "Chips break when they are much hotter than allowed.")),
    ("Water: limited conductance", P("\\pic at (0,0){pc};\\foreach\\x in{.8,1.0,1.2}{\\draw[line width=1.1pt,draw=c-read] (\\x,.32)--(\\x-.1,0);}\\draw[line width=1.1pt,draw=c-read,decorate,decoration={snake,amplitude=.5mm,segment length=2.4mm}] (.55,-.28)--(1.5,-.28);\n", "Water connects parts that must stay apart: \\textbf{short circuit}. Protect from floods (and from spaghetti water).")),
])
OUT["02_direct"] = steps(4, [
    ("Shoulder surfing", P("\\pic at (0,0){pc};" + man(1.0) + "\\pic at (1.75,.18){evil};\\draw[msgbad,dashed] (1.5,.45)--(.5,.3);\n", "Look over the shoulder, with a small \\textbf{camera}, or with a telescope through the window.\\\\[1mm]\\good{A room without windows.}")),
    ("Wiretapping", P("\\pic at (0,0){pc};\\draw[wire,line width=1.6pt] (.5,0)--(2.4,0);\\pic at (2.9,0){server};\\pic[scale=.9] at (1.45,-.75){evil};\\draw[msgbad] (1.45,-.02)--(1.45,-.38);\n", "Measure the current in a copper cable. \\textbf{Passive}: very hard to notice.\\\\[1mm]\\good{Fiber optic cable.}")),
    ("Acoustic emissions", P(keyboard(0, -.2) + "\\foreach\\r in{.2,.35,.5}{\\draw[ic,draw=c-now] (1.2,.05) ++(-35:\\r) arc (-35:35:\\r);}" + MIC(2.2, -.05) + "\\path (0,-.75);\n", "Every key sounds a little different. A program (2004) recognized \\textbf{79\\,\\%} of the keys.\\\\[1mm]\\good{Sound-damping walls.}")),
    ("Hardware keylogger", P(keyboard(0, -.2, .9) + "\\draw[wire] (1.04,0)--(1.4,0);\\node[draw=c-bad,fill=c-badbg,minimum width=.5cm,minimum height=.26cm,font=\\tiny,inner sep=1pt] at (1.7,0){USB};\\draw[wire] (1.98,0)--(2.35,0);\\pic at (2.8,0){pc};\\path (0,-.75);\n", "A small plug between keyboard and computer. It records every key, passwords too.\\\\[1mm]\\good{Look at the back of the PC.}")),
])
OUT["02_faraday"] = pic("\\pic at (0,0){server};" + WAVE(.4, 0) + "\\draw[c-good,line width=1.2pt,dash pattern=on 1.4pt off 1.4pt] (-.62,-.62) rectangle (1.35,.62);\\draw[msgbad,dashed] (1.45,0)--(2.45,0);\\draw[c-bad,line width=1.3pt] (1.75,-.18)--(2.05,.18)(1.75,.18)--(2.05,-.18);\\pic at (2.95,0){evil};\n"
                        "\\node[lab,anchor=west,align=left] at (3.9,0){A net or plates of metal. The holes must be \\textbf{smaller}\\\\than the wavelength of the radiation.};\n")
OUT["02_intr"] = steps(3, [
    ("Physical intrusion detection", P(CAM(0, .2, 1) + "\\draw[c-now,dashed] (.4,.2)--(1.3,.35)(.4,.2)--(1.3,-.3);\\pic at (1.75,0){evil};\\draw[msg] (-.0,-.05)|-(2.6,-.75);\\pic at (3.05,-.6){pc};\n", "Camera $\\to$ monitor $\\to$ guard. The guard sees who comes in.")),
    ("Social engineering at the door", P(man(0, "guard") + man(3.4, "visitor", 0, "evil") + "\\draw[msgbad] (2.85,.12)--node[small,above,align=center]{``Thanks for\\\\understanding!''}(.55,.12);\n", "``I left my ID card at home.'' The guard is friendly and opens the door.")),
    ("Computer forensics", P("\\draw[ic,draw=c-mute,fill=white] (0,0) circle (.45);\\draw[ic,draw=c-mute] (0,0) circle (.28);\\fill[c-mute] (0,0) circle (.07);\\draw[ic,draw=c-now,line width=1.2pt] (.75,.12) circle (.26);\\draw[line width=2pt,draw=c-now,line cap=round] (.94,-.07)--(1.2,-.35);\\draw[msg] (1.5,0)--(2.1,0);\\pic at (2.6,0){doc};\\path (0,-.55);\n",
                              "Get data back from disks, even with a microscope, as \\textbf{evidence} for the court. Attackers can use the same methods.")),
])


# ------------------------------------------------------------------ ATM
def atm(x, y=0, col="c-head", slot=""):
    return (f"\\draw[ic,draw={col},fill={col}!10,rounded corners=.5mm] ({x - .55},{y - .75}) rectangle ({x + .55},{y + .7});\\draw[ic,draw={col},fill=c-readbg] ({x - .38},{y + .15}) rectangle ({x + .38},{y + .55});"
            + "".join(f"\\fill[{col}] ({x - .36 + .14 * c:.2f},{y - .1 - .14 * r:.2f}) circle (.045);" for r in range(3) for c in range(3)) + f"\\draw[line width=1.6pt,draw=c-ink] ({x + .1},{y - .08})--({x + .42},{y - .08});\n" + slot)


OUT["02_atm"] = pic(man(0) + "\\pic at (.05,-.95){card};\\draw[msg] (.6,0)--node[small,above]{card, PIN}(2.6,0);" + atm(3.3) + "\\draw[msg] (4.0,0)--node[small,above]{encrypted PIN (3DES, AES)}(8.2,0);\\pic at (8.8,0){bank};\\draw[msg] (9.3,0)--(10.1,0);\\pic at (10.6,0){db};\\node[small,anchor=west] at (11.0,0){compare with the PIN stored there};\n")
OUT["02_atmbad"] = steps(3, [
    ("Lebanese loop", P(atm(0, slot="\\draw[line width=2.6pt,draw=c-bad] (.06,-.08)--(.46,-.08);\n") + "\\draw[labar] (1.4,.3)--(.52,-.04);\\node[lab,anchor=west] at (1.4,.35){a thin sleeve\\\\in the slot};\n", "The card is stuck. The customer thinks the machine is broken and leaves. The attacker pulls out sleeve \\textbf{and card}.")),
    ("Skimmer", P(atm(0, slot="\\draw[ic,draw=c-bad,fill=c-badbg] (.04,-.2) rectangle (.5,.02);\\draw[line width=1.6pt,draw=c-ink] (.1,-.08)--(.42,-.08);\n") + "\\draw[labar] (1.4,.3)--(.55,-.05);\\node[lab,anchor=west] at (1.4,.35){a second reader\\\\over the slot};\n", "It copies the \\textbf{magnetic stripe} when the card goes in. Later the attacker makes a copy of the card.")),
    ("Fake ATM", P(atm(0, col="c-bad") + "\\draw[labar] (1.4,.3)--(.62,.2);\\node[lab,anchor=west] at (1.4,.35){the whole machine\\\\is false};\n", "It takes the \\textbf{card and the PIN} at the same time.")),
])
OUT["02_card"] = pic("\\begin{scope}[scale=.72,transform shape]" + right + "\\end{scope}\\begin{scope}[xshift=3.4cm,yshift=5.5mm]" + qr(.055) + "\\end{scope}\\begin{scope}[xshift=5.1cm,yshift=-6mm]" + CHIP + "\\end{scope}\n")
