"""Pictures of topic 08 (digital signatures, certificates, SSL/TLS, Diffie-Hellman, DSA)."""
from math import cos, pi, sin

import algos as al
from figs import eea_abc, eea_tex, ladder, pic, power_box, steps, tab, talk

OUT = {}


# ------------------------------------------------------------------ RSA signatures, every step
def rsa_signature(p, q, priv, pub, M, htext, h, form="table", chosen="priv", bad=None):
    N, phi = p * q, (p - 1) * (q - 1)
    first, second = (priv, pub) if chosen == "priv" else (pub, priv)
    g, inv, rows = al.eea_table(phi, first)
    assert inv == second and first * second % phi == 1
    S = pow(h, priv, N)
    assert pow(S, pub, N) == h
    table = eea_tex(rows, phi, first, inv) if form == "table" else eea_abc(phi, first)
    raw = rows[-1][5]
    fix = f"${raw}\\bmod {phi}=\\mathbf{{{inv}}}$" if raw < 0 else f"$\\mathbf{{{inv}}}$"
    n1, n2 = ("private", "public") if chosen == "priv" else ("public", "private")
    out = steps(3, [
        ("1. The keys", f"\\small $N={N}={p}\\cdot{q}$\\\\[1mm]$\\varphi(N)={p - 1}\\cdot{q - 1}={phi}$\\\\[1mm]Choose \\textbf{{{first}}} for one key:\\\\$\\gcd({phi},{first})=1$ \\good{{ok}}"),
        (f"2. The partner of {first}: extended Euclid", f"\\footnotesize {table}\\\\[1mm]{fix}. Check: ${first}\\cdot{second}={first * second}={first * second // phi}\\cdot{phi}+1$ \\good{{ok}}\\\\[.5mm]"
         f"\\textbf{{{first} = {n1} key,\\enspace {second} = {n2} key}}", "raster multicolumn=2"),
        ("3. Hash the message", f"\\small {htext}\\capt{{The hash is short, so signing is fast.}}"),
        (f"4. Sign with the \\bad{{private}} key {priv}", power_box(h, priv, N)),
        (f"5. Check with the \\rd{{public}} key {pub}", power_box(S, pub, N)),
    ])
    return out, S


OUT["08_sig1"], S1 = rsa_signature(11, 5, 3, 27, 16, "$M=16$\\\\[1mm]$h(16)=16\\bmod11=\\mathbf{5}$", 5)
assert S1 == 15
OUT["08_sig2"], S2 = rsa_signature(13, 5, 29, 5, 4, "$M=4$\\\\[1mm]$h(4)=(3\\cdot4+7)\\bmod11$\\\\[1mm]$=19\\bmod11=\\mathbf{8}$", 8, form="abc", chosen="pub")
assert S2 == 8
OUT["08_sig3"], S3 = rsa_signature(17, 19, 5, 173, 28, "$M=28$\\\\[1mm]$h(28)=28\\bmod5=\\mathbf{3}$", 3)
assert S3 == 243


def sent(M, S, h, htext, pub, N, M2, h2):
    """what the receiver compares: the right message and a changed one"""
    def one(m, hh, ok):
        col = "c-good" if ok else "c-bad"
        t = "\\good{equal: valid}" if ok else "\\bad{different: not valid}"
        return pic(f"\\node[tag=c-read](m) at (0,.62){{message ${m}$}};\n\\node[tag=c-now](s) at (0,-.62){{signature ${S}$}};\n"
                   f"\\node[tag={col}](a) at (3.7,.62){{$h({m})=\\mathbf{{{hh}}}$}};\n\\node[tag=c-good](b) at (3.7,-.62){{${S}^{{{pub}}}\\bmod{N}=\\mathbf{{{h}}}$}};\n"
                   f"\\draw[msgread] (m)--node[tiny,above]{{hash}}(a);\\draw[msg] (s)--node[tiny,above]{{public key}}(b);\n\\draw[line width=1pt,{col},{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (a)--(b);\n\\node[small,anchor=west] at (3.85,0){{{t}}};\n")
    return steps(2, [("The receiver gets the right message", one(M, h, True)), (f"Somebody changed the message to {M2}", one(M2, h2, False))])


OUT["08_compare1"] = sent(16, 15, 5, "", 27, 55, 17, 6)

# ------------------------------------------------------------------ SSL
B, S = ("C", "C: browser", "pc"), ("S", "S: server", "server")
OUT["08_ssl"] = steps(2, [
    ("Before: what each side has", talk([B, S], [], {"C": [("public keys of the CAs", "old")], "S": [("$P_S$, $R_S$, its certificate", "old")]}, gap=5.2)
     + "\\capt{The keys of the CAs came with the browser.}"),
    ("Step 1: the certificate, not hidden", talk([B, S], [("S", "C", "certificate: ``S has key $P_S$''", "msg")], {"C": [("certificate of S", "now")], "S": [("$P_S$, $R_S$, its certificate", "old")]}, gap=5.2)
     + "\\capt{Everybody may read it. It is signed by the CA.}"),
    ("Step 2: C checks the certificate", talk([B, S], [], {"C": [("signature of the CA: \\good{ok}", "good"), ("date: \\good{ok}", "good"), ("not cancelled: \\good{ok}", "good")], "S": []}, gap=5.2)
     + "\\capt{Now C knows: $P_S$ really belongs to S.}"),
    ("Step 3: C makes a session key $K$", talk([B, S], [("C", "S", "$E_{P_S}[K]$", "msg")], {"C": [("$K$", "now")], "S": [("$D_{R_S}$ gives $K$", "now")]}, gap=5.2)
     + "\\capt{Locked with the \\rd{public} key of S. Only S has the private key $R_S$.}"),
    ("After: both talk with $K$", talk([B, S], [("C", "S", "$E_K$[ password, card number, \\dots{} ]", "msgok"), ("S", "C", "$E_K$[ page ]", "msgok")], {"C": [("$K$", "good")], "S": [("$K$", "good")]}, gap=5.2)
     + "\\capt{Fast symmetric encryption. S can now ask C for a password.}", "raster multicolumn=2"),
])

g, inv, rows = al.eea_table(40, 7)
assert inv == 23 and pow(12, 23, 55) == 23 and pow(23, 7, 55) == 12
OUT["08_session"] = steps(3, [
    ("1. The keys of the server", "\\small $N=55=11\\cdot5$, $\\varphi(N)=40$\\\\[1mm]" + eea_tex(rows, 40, 7, inv) + "\\\\[1mm]$-17\\bmod40=\\mathbf{23}$. Check: $7\\cdot23=161=4\\cdot40+1$ \\good{ok}\\\\[.5mm]\\textbf{7 = private key of S,\\enspace 23 = public key of S}",
     "raster multicolumn=2"),
    ("2. C takes a random $K=12$", "\\small $0<K<55$\\\\[1mm]C has the public key 23 from the certificate of S.\\\\[1mm]The CA signed the certificate, C checked it."),
    ("3. C locks $K$ with the \\rd{public} key", power_box(12, 23, 55)),
    ("4. The message on the wire", "\\vspace{3mm}" + talk([("C", "C", "pc"), ("S", "S", "server")], [("C", "S", "$K'=\\mathbf{23}$", "msg")], {}, gap=3.4) + "\\capt{Who listens sees 23, but does not know the private key 7.}"),
    ("5. S opens it with the \\bad{private} key", power_box(23, 7, 55, tail="\\enspace$=K$ \\good{ok}")),
])


# ------------------------------------------------------------------ primitive roots as a walk
def walk(a, q=11):
    n = q - 1
    pos = {i: (1.45 * sin(2 * pi * (i - 1) / n), 1.45 * cos(2 * pi * (i - 1) / n)) for i in range(1, q)}
    path, x = [1], a % q
    while x != 1:
        path.append(x)
        x = x * a % q
    out = []
    for i, (x, y) in pos.items():
        sty = "gT" if i in path else "gR"
        out.append(f"\\node[{sty},minimum size=6.4mm](n{i}) at ({x:.2f},{y:.2f}){{{i}}};\n")
    for u, v in zip(path, path[1:] + [1]):
        out.append(f"\\draw[gdnow,line width=1.1pt] (n{u})--(n{v});\n")
    return pic("".join(out))


OUT["08_root2"], OUT["08_root3"] = walk(2), walk(3)
rows = [["$x$"] + [str(i) for i in range(1, 11)]]
for a in (2, 3):
    pw = al.powers(a, 11)
    rows.append([f"${a}^x\\bmod11$"] + [f"\\good{{{v}}}" if v not in pw[:i] else f"\\bad{{{v}}}" for i, v in enumerate(pw)])
OUT["08_root_table"] = tab(rows, "l" + "@{\\hspace{5mm}}r" * 10, size="\\small")

# ------------------------------------------------------------------ Diffie-Hellman
A, BB = ("A", "A", "person"), ("B", "B", "person")
OUT["08_dh"] = steps(2, [
    ("1. Public numbers", talk([A, BB], [], {"A": [("$q,\\ \\alpha$", "now")], "B": [("$q,\\ \\alpha$", "now")]}, gap=5) + "\\capt{A prime number $q$ and a primitive root $\\alpha$. Everybody may know them.}"),
    ("2. Each one chooses a secret number", talk([A, BB], [], {"A": [("$q,\\ \\alpha$", "old"), ("$X_A<q$ \\enspace secret", "now")], "B": [("$q,\\ \\alpha$", "old"), ("$X_B<q$ \\enspace secret", "now")]}, gap=5)),
    ("3. Compute the public key and send it", talk([A, BB], [("A", "B", "$Y_A=\\alpha^{X_A}\\bmod q$", "msg"), ("B", "A", "$Y_B=\\alpha^{X_B}\\bmod q$", "msg")],
                                                  {"A": [("$X_A$ \\enspace secret", "old"), ("$Y_B$", "now")], "B": [("$X_B$ \\enspace secret", "old"), ("$Y_A$", "now")]}, gap=5)),
    ("4. Both get the same key $K$", talk([A, BB], [], {"A": [("$K=(Y_B)^{X_A}\\bmod q$", "good")], "B": [("$K=(Y_A)^{X_B}\\bmod q$", "good")]}, gap=5)
     + "\\capt{Same number, because $(\\alpha^{X_B})^{X_A}=\\alpha^{X_A\\cdot X_B}=(\\alpha^{X_A})^{X_B}$.}"),
])
q, a, XA, XB = 353, 3, 97, 233
YA, YB = pow(a, XA, q), pow(a, XB, q)
assert (YA, YB, pow(YB, XA, q), pow(YA, XB, q)) == (40, 248, 160, 160)
OUT["08_dh353"] = steps(2, [
    ("A: public key $Y_A$", power_box(a, XA, q)),
    ("B: public key $Y_B$", power_box(a, XB, q)),
    ("A: the key $K$ from $Y_B$", power_box(YB, XA, q)),
    ("B: the key $K$ from $Y_A$", power_box(YA, XB, q)),
])
q2, a2, x1, x2 = 11, 2, 4, 7
y1, y2 = pow(a2, x1, q2), pow(a2, x2, q2)
k2 = pow(y2, x1, q2)
assert k2 == pow(y1, x2, q2)
OUT["08_dh11"] = steps(2, [
    (f"A chooses $X_A={x1}$", power_box(a2, x1, q2, what=f"$Y_A={a2}^{{{x1}}}\\bmod{q2}$")),
    (f"B chooses $X_B={x2}$", power_box(a2, x2, q2, what=f"$Y_B={a2}^{{{x2}}}\\bmod{q2}$")),
    (f"A gets $Y_B={y2}$", power_box(y2, x1, q2, what=f"$K=(Y_B)^{{X_A}}={y2}^{{{x1}}}\\bmod{q2}$")),
    (f"B gets $Y_A={y1}$", power_box(y1, x2, q2, what=f"$K=(Y_A)^{{X_B}}={y1}^{{{x2}}}\\bmod{q2}$")),
])
OUT["08_dh11_ans"] = f"$Y_A={y1}$,\\enspace $Y_B={y2}$,\\enspace $K={k2}$"

AL, DA, BO = ("A", "Alice", "person"), ("D", "Darth", "evil"), ("B", "Bob", "person")
gp = 2.75
OUT["08_mitm"] = steps(2, [
    ("1. Darth prepares two keys", talk([AL, DA, BO], [], {"A": [("$X_A$, $Y_A$", "old")], "D": [("$X_{D1}$, $Y_{D1}$", "bad"), ("$X_{D2}$, $Y_{D2}$", "bad")], "B": [("$X_B$, $Y_B$", "old")]}, gap=gp)),
    ("2--3. Darth catches $Y_A$ and sends $Y_{D1}$", talk([AL, DA, BO], [("A", "D", "$Y_A$", "msg"), ("D", "B", "$Y_{D1}$", "msgbad")], {"A": [("$X_A$", "old")], "D": [("$K_2=(Y_A)^{X_{D2}}$", "bad")], "B": [("$Y_{D1}$", "bad")]}, gap=gp, lift=0)),
    ("4. Bob computes a key", talk([AL, DA, BO], [], {"A": [("$X_A$", "old")], "D": [("$K_2$", "bad")], "B": [("$K_1=(Y_{D1})^{X_B}$", "now")]}, gap=gp) + "\\capt{Bob thinks that $Y_{D1}$ came from Alice.}"),
    ("5--6. Darth catches $Y_B$ and sends $Y_{D2}$", talk([AL, DA, BO], [("B", "D", "$Y_B$", "msg"), ("D", "A", "$Y_{D2}$", "msgbad")], {"A": [("$Y_{D2}$", "bad")], "D": [("$K_1=(Y_B)^{X_{D1}}$", "bad"), ("$K_2$", "bad")], "B": [("$K_1$", "old")]}, gap=gp, lift=0)),
    ("7. Alice computes a key", talk([AL, DA, BO], [], {"A": [("$K_2=(Y_{D2})^{X_A}$", "now")], "D": [("$K_1$ and $K_2$", "bad")], "B": [("$K_1$", "old")]}, gap=gp) + "\\capt{Alice and Bob have \\bad{different} keys. Darth has both.}"),
    ("Later: Darth reads everything", talk([AL, DA, BO], [("A", "D", "$E(K_2,M)$", "msg"), ("D", "B", "$E(K_1,M')$", "msgbad")], {"A": [("$K_2$", "old")], "D": [("reads $M$", "bad"), ("may send $M'$", "bad")], "B": [("$K_1$", "old")]}, gap=gp, lift=0)),
])

# ------------------------------------------------------------------ DSA
p, qq, h, x, k, H = 11, 5, 3, 3, 2, 4
g = pow(h, (p - 1) // qq, p)
y = pow(g, x, p)
r, kinv, s = al.dsa_sign(p, qq, g, x, H, k)
w, u1, u2, v = al.dsa_verify(p, qq, g, y, H, r, s)
assert (g, y, r, kinv, s, w, u1, u2, v) == (9, 3, 4, 3, 3, 2, 3, 3, 4)
OUT["08_dsa"] = steps(3, [
    ("1. Public numbers", f"\\small $p={p}$,\\enspace $q={qq}$\\\\5 divides $11-1=10$ \\good{{ok}}\\\\[1mm]$g=h^{{(p-1)/q}}\\bmod p$\\\\$=3^{{2}}\\bmod11=\\mathbf{{9}}$"),
    ("2. The keys", f"\\small private: $x={x}$\\quad(1 to $q-1$)\\\\[1mm]public: $y=g^x\\bmod p$\\\\$=9^3\\bmod11=729\\bmod11=\\mathbf{{3}}$\\capt{{$66\\cdot11=726$, rest 3}}"),
    ("3. Sign: number $r$", f"\\small random secret $k={k}$, hash $H(M)={H}$\\\\[1mm]$r=(g^k\\bmod p)\\bmod q$\\\\$=(9^2\\bmod11)\\bmod5$\\\\$=(81\\bmod11)\\bmod5$\\\\$=4\\bmod5=\\mathbf{{4}}$"),
    ("4. Sign: number $s$", "\\small $k^{-1}=2^{-1}\\bmod5=3$\\quad($2\\cdot3=6=5+1$)\\\\[1mm]$s=k^{-1}\\,(H(M)+x\\,r)\\bmod q$\\\\$=3\\,(4+3\\cdot4)\\bmod5$\\\\$=48\\bmod5=\\mathbf{3}$\\capt{Send $M$ and the signature $(r,s)=(4,3)$.}"),
    ("5. Check: $w$, $u_1$, $u_2$", "\\small $w=s^{-1}\\bmod q=3^{-1}\\bmod5=\\mathbf2$\\\\[1mm]$u_1=H(M)\\,w\\bmod q=8\\bmod5=\\mathbf3$\\\\[1mm]$u_2=r\\,w\\bmod q=8\\bmod5=\\mathbf3$"),
    ("6. Check: $v$", "\\small $v=(g^{u_1}\\,y^{u_2}\\bmod p)\\bmod q$\\\\$=(9^3\\cdot3^3\\bmod11)\\bmod5$\\\\$=(3\\cdot5\\bmod11)\\bmod5$\\\\$=4\\bmod5=\\mathbf4$\\\\[1mm]\\good{$v=r$: the signature is valid}"),
])
# a second one with other numbers (own example)
p, qq, h, x, k, H = 23, 11, 2, 6, 3, 9
g = pow(h, (p - 1) // qq, p)
y = pow(g, x, p)
r, kinv, s = al.dsa_sign(p, qq, g, x, H, k)
w, u1, u2, v = al.dsa_verify(p, qq, g, y, H, r, s)
assert v == r and r and s and g > 1
OUT["08_dsa2"] = steps(3, [
    ("1. Public numbers", f"\\small $p={p}$,\\enspace $q={qq}$\\quad ($11$ divides $22$)\\\\[1mm]$g=2^{{22/11}}\\bmod23=2^2=\\mathbf{{{g}}}$"),
    ("2. The keys", f"\\small private: $x={x}$\\\\[1mm]public: $y={g}^{{{x}}}\\bmod23$\\\\$={g ** x}\\bmod23=\\mathbf{{{y}}}$"),
    ("3. Sign: number $r$", f"\\small random $k={k}$, hash $H(M)={H}$\\\\[1mm]$r=({g}^{{{k}}}\\bmod23)\\bmod11$\\\\$=({g ** k}\\bmod23)\\bmod11$\\\\$={pow(g, k, p)}\\bmod11=\\mathbf{{{r}}}$"),
    ("4. Sign: number $s$", f"\\small $k^{{-1}}={k}^{{-1}}\\bmod11={kinv}$\\quad(${k}\\cdot{kinv}={k * kinv}=11+1$)\\\\[1mm]$s={kinv}\\,({H}+{x}\\cdot{r})\\bmod11$\\\\$={kinv * (H + x * r)}\\bmod11=\\mathbf{{{s}}}$\\capt{{Signature $(r,s)=({r},{s})$.}}"),
    ("5. Check: $w$, $u_1$, $u_2$", f"\\small $w={s}^{{-1}}\\bmod11=\\mathbf{{{w}}}$\\quad(${s}\\cdot{w}={s * w}={s * w // 11}\\cdot11+1$)\\\\[1mm]$u_1={H}\\cdot{w}\\bmod11=\\mathbf{{{u1}}}$\\\\[1mm]$u_2={r}\\cdot{w}\\bmod11=\\mathbf{{{u2}}}$"),
    ("6. Check: $v$", f"\\small $v=({g}^{{{u1}}}\\cdot{y}^{{{u2}}}\\bmod23)\\bmod11$\\\\$=({pow(g, u1, p)}\\cdot{pow(y, u2, p)}\\bmod23)\\bmod11$\\\\$={pow(g, u1, p) * pow(y, u2, p) % p}\\bmod11=\\mathbf{{{v}}}$\\\\[1mm]\\good{{$v=r$: valid}}"),
])
OUT["08_dsa2_ans"] = f"$(r,s)=({r},{s})$, and the check gives $v={v}=r$"

# ------------------------------------------------------------------ Kerberos
C, K, SS, I = ("C", "C: client", "pc"), ("K", "KDS", "server"), ("S", "S: server", "server"), ("I", "I: intruder", "evil")
OUT["08_kerb"] = steps(2, [
    ("Before: one secret key with the KDS each", talk([C, K, SS], [], {"C": [("$K_{C,KDS}$", "old")], "K": [("$K_{C,KDS}$", "old"), ("$K_{S,KDS}$", "old")], "S": [("$K_{S,KDS}$", "old")]}, gap=gp)
     + "\\capt{KDS = key distribution server. Everybody trusts it.}"),
    ("M1: ``I want to talk to S''", talk([C, K, SS], [("C", "K", "$(C,S)$", "msg")], {"C": [("$K_{C,KDS}$", "old")], "K": [("makes $K_{sess}$", "now")], "S": [("$K_{S,KDS}$", "old")]}, gap=gp) + "\\capt{M1 is not encrypted.}"),
    ("M2: a session key and a ticket", talk([C, K, SS], [("K", "C", "two items", "msg")], {"C": [("$E_{K_{C,KDS}}[K_{sess},S,LT]$", "now"), ("ticket", "now")], "K": [], "S": [("$K_{S,KDS}$", "old")]}, gap=gp)
     + "\\capt{Ticket = $E_{K_{S,KDS}}[K_{sess},C,LT]$. C cannot open it. LT = life time.}"),
    ("M3: request, ticket, authenticator", talk([C, K, SS], [("C", "S", "request + ticket + $E_{K_{sess}}[C,TS]$", "msg")], {"C": [("$K_{sess}$", "old")], "K": [], "S": [("ticket $\\to K_{sess},C$", "now"), ("both say C: \\good{ok}", "good")]}, gap=gp, base=.62)
     + "\\capt{Authenticator = $E_{K_{sess}}[C,TS]$, made new for every request. TS = time stamp.}"),
])

# ------------------------------------------------------------------ hand-made pictures
OUT["08_whydsa"] = pic(r"""
\node[flow,anchor=west](a) at (0,0){$s=k^{-1}(H+x\,r)$};\node[flow,anchor=west](b) at (4.5,0){$k=s^{-1}(H+x\,r)$};\node[flow,anchor=west](c) at (9.0,0){$k=w\,H+w\,r\,x=u_1+x\,u_2$};
\node[small,text=c-mute] at (1.5,-.62){how $s$ was made};\node[small,text=c-mute] at (6.0,-.62){times $k$, times $s^{-1}$};\node[small,text=c-mute] at (11.6,-.62){$w=s^{-1}$};
\node[flow,anchor=west](d) at (0,-1.45){$g^k=g^{u_1+x\,u_2}=g^{u_1}\cdot(g^{x})^{u_2}=g^{u_1}\cdot y^{u_2}$};\node[flow,draw=c-good,fill=c-goodbg,anchor=west](e) at (9.0,-1.45){$\bmod\ p$, then $\bmod\ q$:\enspace $r=v$};
\draw[msg,draw=c-head] (a)--(b);\draw[msg,draw=c-head] (b)--(c);\draw[msg,draw=c-head] (d)--(e);
\draw[msg,draw=c-head] (c.east)--++(.5,0)|-([yshift=.30cm]d.north)-|([xshift=-2cm]d.north);""")
OUT["08_twouses"] = steps(2, [
    ("Secret message: lock with the \\rd{public} key of the receiver", pic(r"""
\pic at (0,0){doc};\node[small] at (0,-.6){message};\draw[msg] (.45,0)--node[tiny,above]{\rd{public} key of B}(3.1,0);\pic at (3.6,-.02){lock};\node[small] at (3.6,-.6){secret};
\draw[msg] (4.05,0)--node[tiny,above]{\bad{private} key of B}(6.7,0);\pic at (7.2,0){doc};\node[small] at (7.2,-.6){message};""") + "\\capt{Everybody can lock. Only B can open. This gives \\textbf{confidentiality}.}"),
    ("Signature: lock with the \\bad{private} key of the sender", pic(r"""
\pic at (0,0){doc};\node[small] at (0,-.6){hash};\draw[msg] (.45,0)--node[tiny,above]{\bad{private} key of C}(3.1,0);\pic at (3.6,-.02){key=c-bad};\node[small] at (3.6,-.6){signature};
\draw[msg] (4.05,0)--node[tiny,above]{\rd{public} key of C}(6.7,0);\pic at (7.2,0){doc};\node[small] at (7.2,-.6){hash};""") + "\\capt{Only C can make it. Everybody can check it. This gives \\textbf{authentication}.}"),
])
OUT["08_overview"] = pic(r"""
\node[who] at (2.2,1.55){Sender C};\node[who] at (12.0,1.55){Receiver};
\draw[draw=c-line,fill=c-soft,rounded corners=1mm] (-1.0,-2.0) rectangle (5.6,1.25);\draw[draw=c-line,fill=c-soft,rounded corners=1mm] (8.2,-2.0) rectangle (16.35,1.25);
\node[tag=c-read,fill=white](m) at (0,.6){message $M$};\node[flow](f) at (0,-.45){hash $f$};\node[tag=c-good,fill=white](h) at (0,-1.45){$f(M)$};
\node[draw=c-bad,fill=c-badbg,rounded corners=.8mm,align=center,font=\footnotesize,inner sep=1.4mm](e) at (3.0,-1.45){encrypt with\\private key $R_C$};
\draw[msgold,draw=c-head] (m)--(f);\draw[msgold,draw=c-head] (f)--(h);\draw[msgold,draw=c-head] (h)--(e);
\node[tag=c-read,fill=white](m2) at (7.0,.6){$M$};\node[tag=c-now,fill=c-nowbg](s) at (7.0,-1.45){$S$};
\draw[msgread] (m)--(m2);\draw[msg] (e)--(s);
\node[flow](f2) at (9.6,.6){hash $f$};\node[tag=c-good,fill=white](h2) at (12.0,.6){$f(M)$};
\node[draw=c-read,fill=c-readbg,rounded corners=.8mm,align=center,font=\footnotesize,inner sep=1.4mm](d) at (9.75,-1.45){decrypt with\\public key $P_C$};\node[tag=c-good,fill=white](h3) at (12.3,-1.45){$f(M)$};
\draw[msgread] (m2)--(f2);\draw[msgold,draw=c-head] (f2)--(h2);\draw[msg] (s)--(d);\draw[msgold,draw=c-head] (d)--(h3);
\node[draw=c-good,fill=white,diamond,aspect=1.6,font=\footnotesize,inner sep=1pt](q) at (13.6,-.42){equal?};\draw[msgold,draw=c-good] (h2)-|(q);\draw[msgold,draw=c-good] (h3)-|(q);
\node[small,text=c-good,anchor=west] at (14.6,-.12){\textbf{yes}: valid};\node[small,text=c-bad,anchor=west] at (14.6,-.72){\textbf{no}: reject};
\node[lab] at (7.0,1.2){sent};""")
OUT["08_fakekey"] = steps(2, [
    ("\\bad{Without a certificate}", pic(r"""
\pic at (0,0){pc};\node[who,anchor=north] at (0,-.42){client C};\pic at (3.6,0){evil};\node[who,text=c-bad,anchor=north] at (3.6,-.42){Eve};\pic at (6.2,0){bank=c-mute};\node[who,text=c-mute,anchor=north] at (6.2,-.42){bank};
\node[small] at (1.8,.78){``I am the bank. My key is $P_E$''};\draw[msgbad] (3.0,.30)--(.6,.30);\draw[msg] (.6,-.05)--node[small,below]{$E_{P_E}$[card number]}(3.0,-.05);""") + "\\capt{C cannot see that the key is Eve's. Eve reads the card number.}"),
    ("\\good{With a certificate}", pic(r"""
\pic at (0,0){pc};\node[who,anchor=north] at (0,-.42){client C};\pic at (4.4,0){bank};\node[who,anchor=north] at (4.4,-.42){bank};
\draw[msgok] (3.8,.30)--(.6,.30);\pic[scale=.8] at (2.2,.68){cert};\draw[msgok] (.6,-.05)--node[small,below]{$E_{P_B}$[card number]}(3.8,-.05);\path (0,1.02);""") + "\\capt{The CA signed ``the bank has the key $P_B$''. Eve cannot make this signature.}"),
])
OUT["08_getcert"] = steps(4, [
    ("1. S makes a key pair", pic(r"""\pic at (0,0){server};\node[who,anchor=north] at (0,-.42){S};\pic at (1.3,.2){key=c-read};\node[small,anchor=west] at (1.75,.2){$P_S$};\pic at (1.3,-.25){key=c-bad};\node[small,anchor=west] at (1.75,-.25){$R_S$};""") + "\\capt{public and private}"),
    ("2. S sends the public key", pic(r"""\pic at (0,0){server};\node[who,anchor=north] at (0,-.42){S};\pic at (2.9,0){bank=c-now};\node[who,anchor=north] at (2.9,-.42){CA};\draw[msg] (.5,.05)--node[small,above]{name, $P_S$}(2.3,.05);""") + "\\capt{$R_S$ stays secret at S.}"),
    ("3. The CA checks S", pic(r"""\pic at (0,0){bank=c-now};\node[who,anchor=north] at (0,-.42){CA};\pic at (2.6,0){person};\draw[msgread] (.6,.05)--node[small,above]{phone, letter}(2.1,.05);""") + "\\capt{Is it really Macy's?}"),
    ("4. The CA signs", pic(r"""\pic at (0,0){bank=c-now};\node[who,anchor=north] at (0,-.42){CA};\pic at (2.9,0){server};\node[who,anchor=north] at (2.9,-.42){S};\draw[msgok] (.6,-.12)--(2.4,-.12);\pic[scale=.8] at (1.45,.27){cert};""") + "\\capt{Signed with the \\bad{private} key of the CA. S shows it to everybody.}"),
])
_f = [("1", "Version", "1, 2 or 3"), ("2", "Serial number", "a number, unique at this CA"), ("3", "Signature algorithm", "with which algorithm the CA signs"), ("4", "Issuer name", "name of the CA"),
      ("5", "Period of validity", "first and last day"), ("6", "Subject name", "whose certificate it is"), ("7", "Subject's public key", "the key and its algorithm"),
      ("8", "Issuer unique identifier", "only if the name was used twice"), ("9", "Subject unique identifier", "only if the name was used twice"), ("10", "Extensions", "more fields"),
      ("11", "Signature of the CA", "hash of all fields above, encrypted with the CA's private key")]
_b = []
for _i, (_n, _t, _w) in enumerate(_f):
    _y = -.44 * _i
    _hot = _n in ("4", "5", "6", "7", "11")
    _fill = "c-goodbg" if _n == "11" else ("c-nowbg" if _hot else ("c-soft" if _i < 7 else "white"))
    _b.append(f"\\draw[draw=c-line,fill={_fill}] (0,{_y:.2f}) rectangle (5.2,{_y - .44:.2f});\n\\node[small,anchor=west] at (.1,{_y - .22:.2f}){{{_n}\\enspace \\textbf{{{_t}}}}};\n\\node[small,anchor=west,text=c-mute] at (5.35,{_y - .22:.2f}){{{_w}}};\n")
for _k, (_a, _z, _t) in enumerate((("0", "7", "version 1"), ("0", "9", "version 2"), ("0", "10", "version 3"))):
    _x = -.25 - .62 * _k
    _b.append(f"\\draw[decorate,decoration={{brace,amplitude=1.4mm,mirror}},c-name,line width=.7pt] ({_x:.2f},{-.44 * int(_a) - .03:.2f})--({_x:.2f},{-.44 * int(_z) + .03:.2f}) node[midway,left=1.2mm,lab,rotate=90,anchor=south]{{{_t}}};\n")
_b.append("\\node[small,anchor=west,text=c-mute] at (11.6,-1.98){\\now{orange}: learn these.};\n")
OUT["08_x509"] = pic("".join(_b))
OUT["08_threechecks"] = steps(3, [
    ("1. The signature of the CA is right", pic(r"""\pic at (0,0){cert};\draw[msgread] (.55,0)--node[tiny,above]{public key of CA}(2.6,0);\node[small,text=c-good] at (3.1,0){\large\checkmark};""") + "\\capt{Hash of the fields = opened signature. Nobody changed the certificate.}"),
    ("2. Today is inside the dates", pic(r"""\draw[line width=1pt,c-mute] (0,0)--(4,0);\draw[line width=3pt,c-good] (.7,0)--(3.2,0);\node[tiny,above=1mm] at (.7,0){first day};\node[tiny,above=1mm] at (3.2,0){last day};\draw[msg] (2.1,-.55)--(2.1,-.06);\node[tiny,below] at (2.1,-.5){today};""") + "\\capt{Period of validity.}"),
    ("3. It is not cancelled", pic(r"""\pic at (0,0){doc=c-bad};\node[small,anchor=west] at (.45,.12){\textbf{CRL}: list of cancelled};\node[small,anchor=west] at (.45,-.2){certificates of the CA};""") + "\\capt{CRL = certificate revocation list. For example when a private key was stolen.}"),
])
OUT["08_dsaflow"] = pic(r"""
\pic at (0,0){person};\node[who,anchor=north] at (0,-.42){Signer};\pic at (10.6,0){person};\node[who,anchor=north] at (10.6,-.42){Checker};
\node[tag=c-bad,anchor=west] at (.6,.55){private $x$, secret $k$ (new for every message)};\draw[msg] (.7,-.05)--node[small,below]{message $M$ and signature $(r,s)$}(9.9,-.05);
\node[tag=c-read,anchor=east] at (10.0,.55){public $p,q,g,y$};\node[tag=c-good,anchor=west] at (11.2,.0){computes $v$. Is $v=r$?};""")

# ------------------------------------------------------------------ card
OUT["08_card"] = pic("\\pic[scale=1.25] at (0,0){doc};\\pic[scale=1.25] at (1.55,-.05){key=c-bad};\\pic[scale=1.25] at (3.3,0){cert};\\pic[scale=1.25] at (5.0,-.05){key=c-read};\\pic[scale=1.25] at (6.5,0){lock=c-good};\n"
                     "\\draw[msg] (.5,0)--(1.0,0);\\draw[msg] (2.15,0)--(2.65,0);\\draw[msg] (4.0,0)--(4.5,0);\\draw[msgok] (5.6,0)--(6.05,0);\n"
                     "\\node[small] at (1.55,-.55){sign};\\node[small] at (5.0,-.55){check};\n")
