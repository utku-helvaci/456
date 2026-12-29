"""Pictures of topic 06 (RSA): two keys, key generation, encryption and decryption with every step."""
from math import gcd, lcm

import algos as al
from figs import Grid, eea_abc, eea_tex, pic, power_box, steps, tab, talk

OUT = {}

# ------------------------------------------------------------------ two keys
OUT["06_symasym"] = steps(2, [
    ("Symmetric (Caesar, DES, AES): \\textbf{one} key", pic(
        "\\pic at (0,0){person};\\node[who] at (0,-.6){Bob};\\pic at (6.2,0){person};\\node[who] at (6.2,-.6){Alice};\\draw[msg] (.7,0)--node[small,above]{ciphertext}(5.5,0);"
        "\\pic at (0,-1.25){key};\\pic at (6.2,-1.25){key};\\draw[labar,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (.6,-1.25)--node[lab,above]{the same secret key}(5.6,-1.25);\n")
     + "\\capt{Problem: how do both get the key without anybody else seeing it?}"),
    ("Asymmetric (RSA): \\textbf{two} keys", pic(
        "\\pic at (0,0){person};\\node[who] at (0,-.6){Bob};\\pic at (6.2,0){person};\\node[who] at (6.2,-.6){Alice};\\draw[msg] (.7,0)--node[small,above]{ciphertext}(5.5,0);"
        "\\pic at (0,-1.25){key=c-read};\\node[small,anchor=west,text=c-read] at (.45,-1.25){\\textbf{public} key of Alice};\\pic at (6.2,-1.25){key=c-bad};\\node[small,anchor=east,text=c-bad] at (5.75,-1.25){\\textbf{private} key};\n")
     + "\\capt{The public key may be known to everybody. The private key never leaves Alice.}"),
])
b = []
for i, (t, u, f) in enumerate((("plaintext", "the message", "k2"), ("encryption\\\\algorithm", "changes it", "c-soft"), ("ciphertext", "looks like noise", "k4"), ("decryption\\\\algorithm", "changes it back", "c-soft"), ("plaintext", "the message", "k2"))):
    b.append(f"\\node[flow,fill={f},minimum height=1cm,text width=2cm] (a{i}) at ({i * 3.6:.1f},0){{{t}}};\\node[tiny,text=c-mute] at ({i * 3.6:.1f},-.78){{{u}}};\n")
    if i:
        b.append(f"\\draw[msg] (a{i - 1})--(a{i});\n")
b.append("\\pic at (3.6,1.25){key=c-read};\\draw[msgread] (3.6,1.02)--(a1);\\node[small,anchor=west,text=c-read] at (4.05,1.25){one key};\\pic at (10.8,1.25){key=c-bad};\\draw[msgbad] (10.8,1.02)--(a3);\\node[small,anchor=west,text=c-bad] at (11.25,1.25){the other key};\n")
for n, x, y in ((1, -.95, .5), (2, 2.65, .5), (3, 3.05, 1.25), (4, 6.25, .5), (5, 9.85, .5), (6, 10.25, 1.25)):
    b.append(f"\\node[circle,fill=c-now,text=white,font=\\bfseries\\scriptsize,inner sep=1pt,minimum size=3.6mm] at ({x},{y}){{{n}}};\n")
OUT["06_six"] = pic("".join(b))

A, BO, E = ("A", "Alice", "person"), ("B", "Bob", "person"), ("E", "Eve", "evil")
OUT["06_twouses"] = steps(2, [
    ("Lock with the \\rd{public} key of the receiver", talk([BO, E, A], [("B", "A", "$Y=E(PU_A,X)$", "msg")],
                                                          {"B": [("\\rd{$PU_A$}: public key of Alice", "read")], "E": [], "A": [("\\bad{$PR_A$}: private key", "bad")]}, gap=3.4)
     + "\\capt{Only Alice can open it: \\good{confidentiality} (nobody else can read it). But everybody can send this: Alice does not know who wrote it.}"),
    ("Lock with your own \\bad{private} key", talk([BO, E, A], [("B", "A", "$Y=E(PR_B,X)$", "msg")],
                                                 {"B": [("\\bad{$PR_B$}: private key", "bad")], "E": [], "A": [("\\rd{$PU_B$}: public key of Bob", "read")]}, gap=3.4)
     + "\\capt{Everybody can open it: \\bad{no} confidentiality. But only Bob can have made it: \\good{authentication}, \\good{digital signature} (topic 8).}"),
])
OUT["06_table"] = tab([
    ["", "Conventional encryption", "Public-key encryption"],
    ["Keys", "the same key for both directions", "one key to encrypt, the other to decrypt"],
    ["Who has them", "sender and receiver share the key", "each has one key of the pair"],
    ["What is secret", "the key", "one of the two keys"],
    ["Based on", "substitution and permutation", "mathematics (numbers)"],
    ["Examples", "DES, AES", "RSA, elliptic curves"],
], "lll", size="\\small")

# ------------------------------------------------------------------ the ingredients
OUT["06_ingr"] = tab([
    ["", "What", "Who knows it?", "Where from?"],
    ["$p,q$", "two different prime numbers", "\\bad{private}", "chosen"],
    ["$N$", "$N=p\\cdot q$, the \\textbf{modulus}", "\\rd{public}", "calculated"],
    ["$\\varphi(N)$", "$(p-1)(q-1)$, Euler's totient", "\\bad{private}", "calculated"],
    ["$e$", "$1<e<\\varphi(N)$ and $\\gcd(e,\\varphi(N))=1$", "\\rd{public}", "chosen"],
    ["$d$", "$d=e^{-1}\\bmod\\varphi(N)$, so $e\\cdot d\\bmod\\varphi(N)=1$", "\\bad{private}", "calculated"],
], "llll", size="\\small")


def choose_e(phi, upto=15):
    """which small numbers may be e?"""
    g = Grid(1.02, .5, "\\footnotesize")
    for i, e in enumerate(range(2, upto + 1)):
        ok = gcd(e, phi) == 1
        g.cell(0, i, str(e), "c-goodbg" if ok else "c-badbg", "c-good" if ok else "c-bad", True)
        g.text(1, i, "1" if ok else str(gcd(e, phi)), "c-good" if ok else "c-bad")
    g.text(0, -.7, "$e$", "c-mute", anchor="east")
    g.text(1, -.7, f"$\\gcd(e,{phi})$", "c-mute", anchor="east")
    return g.tex()


OUT["06_e40"] = choose_e(40)
OUT["06_e72"] = choose_e(72)


# ------------------------------------------------------------------ one RSA problem with every step
def rsa_problem(p, q, e, M, form="table", back=True):
    k = al.rsa_keys(p, q, e)
    N, phi, d = k["N"], k["phi"], k["d"]
    C = pow(M, e, N)
    assert pow(C, d, N) == M and M < N
    table = eea_tex(k["rows"], phi, e, d) if form == "table" else eea_abc(phi, e)
    raw = [r for r in k["rows"] if r[2] == 1][0][5]
    fix = f"${raw}\\bmod {phi}={raw}+{phi}=\\mathbf{{{d}}}$" if raw < 0 else f"$d=\\mathbf{{{d}}}$"
    items = [
        ("1. The numbers", f"\\small $N={p}\\cdot{q}=\\mathbf{{{N}}}$\\\\[1.2mm]$\\varphi(N)={p - 1}\\cdot{q - 1}=\\mathbf{{{phi}}}$\\\\[1.2mm]choose $e=\\mathbf{{{e}}}$:\\\\$\\gcd({e},{phi})=1$ \\good{{ok}}", "raster multicolumn=4"),
        (f"2. $d={e}^{{-1}}\\bmod{phi}$ with extended Euclid", f"{table}\\\\[1mm]{fix}.\\enspace Check: ${e}\\cdot{d}={e * d}={e * d // phi}\\cdot{phi}+1$ \\good{{ok}}\\\\[.8mm]"
         f"\\rd{{public key $\\mathbf{{({e},{N})}}$}},\\enspace \\bad{{private key $\\mathbf{{({d},{N})}}$}}", "raster multicolumn=8"),
        (f"3. Encrypt $M={M}$ with the \\rd{{public}} key", power_box(M, e, N), "raster multicolumn=6"),
        (f"4. Decrypt $C={C}$ with the \\bad{{private}} key", power_box(C, d, N), "raster multicolumn=6"),
    ]
    return steps(12, items if back else items[:3]), C, d


OUT["06_p1"], C1, d1 = rsa_problem(7, 13, 5, 2)
OUT["06_p17"], C17, d17 = rsa_problem(17, 11, 7, 88, "abc")
OUT["06_p55"], C55, d55 = rsa_problem(11, 5, 3, 16)
OUT["06_p77"], C77, d77 = rsa_problem(11, 7, 7, 2, "abc")
OUT["06_p323"], C323, d323 = rsa_problem(17, 19, 173, 11)
assert (C1, d1) == (32, 29) and (C17, d17) == (11, 23) and (C55, d55) == (26, 27) and (C77, d77) == (51, 43) and (C323, d323) == (7, 5)
k = al.rsa_keys(17, 19, 5)
assert k["d"] == 173 and 5 * 173 == 865 == 3 * 288 + 1
OUT["06_p323"] = steps(12, [
    ("1. The numbers", "\\small primes in $[15,20]$:\\\\only $p=17$ and $q=19$\\\\[1.2mm]$N=17\\cdot19=\\mathbf{323}$\\\\[1.2mm]$\\varphi(N)=16\\cdot18=\\mathbf{288}$\\\\[1.2mm]choose \\textbf{5}: $\\gcd(5,288)=1$", "raster multicolumn=4"),
    ("2. $5^{-1}\\bmod288$ with extended Euclid", eea_abc(288, 5) + "\\\\[1mm]$-115\\bmod288=-115+288=\\mathbf{173}$.\\enspace Check: $5\\cdot173=865=3\\cdot288+1$ \\good{ok}\\\\[.8mm]\\rd{public key $\\mathbf{(173,323)}$},\\enspace \\bad{private key $\\mathbf{(5,323)}$}", "raster multicolumn=8"),
    ("3. Encrypt $M=11$ with the \\rd{public} key", power_box(11, 173, 323), "raster multicolumn=6"),
    ("4. Decrypt $C=7$ with the \\bad{private} key", power_box(7, 5, 323), "raster multicolumn=6"),
])
k = al.rsa_keys(11, 5, 7)
assert k["d"] == 23 and 7 * 23 == 161 == 4 * 40 + 1
OUT["06_k55"] = steps(12, [
    ("1. The numbers", "\\small $N=11\\cdot5=\\mathbf{55}$\\\\[1.2mm]$\\varphi(N)=10\\cdot4=\\mathbf{40}$\\\\[1.2mm]choose $e=\\mathbf7$", "raster multicolumn=4"),
    ("2. $d=7^{-1}\\bmod40$ with extended Euclid", eea_tex(k["rows"], 40, 7, 23) + "\\\\[1mm]$-17\\bmod40=-17+40=\\mathbf{23}$.\\enspace Check: $7\\cdot23=161=4\\cdot40+1$ \\good{ok}", "raster multicolumn=8"),
])
OUT["06_p5"] = steps(2, [("Encrypt $M=5$ with the \\rd{public} key $(5,91)$", power_box(5, 5, 91)), ("Decrypt $C=31$ with the \\bad{private} key $(29,91)$", power_box(31, 29, 91))])
OUT["06_rev"] = steps(2, [("$M=5$: lock with the \\bad{private} key 29", power_box(5, 29, 91)), ("Open with the \\rd{public} key 5", power_box(31, 5, 91)),
                          ("$M=2$: lock with the \\bad{private} key 29", power_box(2, 29, 91)), ("Open with the \\rd{public} key 5", power_box(32, 5, 91))])
assert pow(5, 5, 91) == 31 == pow(5, 29, 91) and pow(31, 29, 91) == 5 == pow(31, 5, 91) and pow(2, 29, 91) == 32 == pow(2, 5, 91) and pow(32, 5, 91) == 2
# the two keys of the first class example do the same thing for every message
assert all(pow(m, 5, 91) == pow(m, 29, 91) for m in range(91)) and lcm(6, 12) == 12 and 29 % 12 == 5
for p, q, e in ((17, 11, 7), (11, 5, 3), (11, 5, 7), (11, 7, 7), (17, 19, 5)):
    kk = al.rsa_keys(p, q, e)
    assert any(pow(m, e, kk["N"]) != pow(m, kk["d"], kk["N"]) for m in range(kk["N"]))

# ------------------------------------------------------------------ why it works, how it is attacked
assert pow(2, 72, 91) == 1 and 5 * 29 == 145 == 2 * 72 + 1
OUT["06_why"] = pic("\\node[flow] (a) at (0,0){$(M^e)^d$};\\node[flow] (b) at (3.1,0){$M^{e\\cdot d}$};\\node[flow] (c) at (6.6,0){$M^{\\,k\\cdot\\varphi(N)+1}$};\\node[flow] (d) at (10.9,0){$(M^{\\varphi(N)})^k\\cdot M$};\\node[flow,fill=c-goodbg,draw=c-good] (e) at (14.6,0){$1\\cdot M=M$};"
                    "\\draw[msg] (a)--(b);\\draw[msg] (b)--(c);\\draw[msg] (c)--(d);\\draw[msg] (d)--(e);"
                    "\\node[lab,anchor=north] (l1) at (5.0,-.75){because $e\\cdot d\\bmod\\varphi(N)=1$};\\draw[labar] (l1.north)--(4.75,-.08);\\node[lab,anchor=north] (l2) at (12.4,-.75){Euler: $M^{\\varphi(N)}\\bmod N=1$};\\draw[labar] (l2.north)--(12.85,-.08);\n")
OUT["06_attack"] = pic("\\pic[scale=1.2] at (0,0){evil};\\node[small,anchor=north] at (0,-.55){knows $e=5$,\\\\$N=91$, $C=32$};\\node[flow] (a) at (3.9,0){$91=7\\cdot13$};\\node[flow] (b) at (7.4,0){$\\varphi=6\\cdot12=72$};\\node[flow] (c) at (11.1,0){$d=5^{-1}\\bmod72=29$};\\node[flow,fill=c-badbg,draw=c-bad] (d) at (15.0,0){$32^{29}\\bmod91=2$};"
                       "\\draw[msgbad] (.6,0)--(a);\\draw[msgbad] (a)--(b);\\draw[msgbad] (b)--(c);\\draw[msgbad] (c)--(d);\\node[lab,anchor=north] (l) at (3.9,-.6){only this step is hard:\\\\impossible for very large $N$};\\draw[labar] (l.north)--(a);\n")

# ------------------------------------------------------------------ the picture for the home page
OUT["06_card"] = pic("\\pic[scale=1.15] at (0,.1){mail};\\pic[scale=1.3] at (0,-1.0){key=c-read};\\draw[msg] (.8,.1)--(2.0,.1);\\pic[scale=1.5] at (2.8,.1){lock};\\draw[msg] (3.5,.1)--(4.7,.1);\\pic[scale=1.15] at (5.4,.1){mail};\\pic[scale=1.3] at (5.4,-1.0){key=c-bad};\\node[small] at (2.7,-1.0){$88^7\\bmod187=11$};\n")
