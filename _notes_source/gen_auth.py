"""Pictures of topic 14 (authentication: simple, one-, two-, three-way, one-time password, small number attacks, MD5)."""
from math import gcd

import algos as al
from figs import beside, bitrow, eea_tex, ladder, pic, steps, tab, talk

OUT = {}
A, B, C = ("A", "A", "person"), ("B", "B", "server"), ("C", "C", "evil")
OK, NO = "\\good{ok}", "\\bad{no}"

# ------------------------------------------------------------------ what it is about
OUT["14_kinds"] = steps(2, [
    ("Simple: ``I know the password''", talk([A, B], [("A", "B", "name + password (maybe hashed)", "msg")], {"A": [("password", "old")], "B": [("password of A", "old")]}, gap=5.4)
     + "\\capt{Both know the same secret.}"),
    ("Strong: ``I can sign''", talk([A, B], [("A", "B", "message signed with $R_A$", "msgok")], {"A": [("private key $R_A$", "old")], "B": [("public key $P_A$", "old")]}, gap=5.4)
     + "\\capt{B never learns the secret of A. B finds $P_A$ in the certificate of A.}"),
])
OUT["14_replay"] = steps(2, [
    ("Monday: C listens", talk([A, C, B], [("A", "B", "login of A", "msg")], {"C": [("copy of the message", "bad")]}, gap=2.7)),
    ("Tuesday: C sends the copy", talk([A, C, B], [("C", "B", "login of A", "msgbad")], {"C": [("copy of the message", "bad")], "B": [("``hello A''", "bad")]}, gap=2.7)
     + "\\capt{C does not even need to understand it.}"),
])


def helper(title, body, words):
    return title, pic(body) + f"\\capt{{{words}}}"


OUT["14_helpers"] = steps(4, [
    helper("Timestamp $t$", "\\pic[scale=1.3] at (0,0){clock};\\node[tag=c-now,anchor=west] at (.6,0){valid until 10:05};\n", "Says how long the message is good. Stops \\textbf{late} messages. Needs equal clocks."),
    helper("Nonce $r$ (random number)", "\\node[tag=c-now] at (0,0){7051};\\node[tag=c-line] at (1.35,0){2288};\\node[tag=c-line] at (2.7,0){9134};\n", "\\textbf{N}umber used \\textbf{once}. B remembers it. The same number again: \\textbf{replay}!"),
    helper("One-way function", "\\node[tag=c-good](x) at (0,0){$x$};\\node[tag=c-good](y) at (2.4,0){$F(x)$};\\draw[msgok] ([yshift=.9mm]x.east)--node[tiny,above]{easy}([yshift=.9mm]y.west);\\draw[msgbad,dashed] ([yshift=-.9mm]y.west)--node[tiny,below]{not possible}([yshift=-.9mm]x.east);\n",
           "A hash function. It hides the password."),
    helper("Signature A$\\{\\dots\\}$", "\\pic at (0,0){doc};\\draw[msg] (.4,0)--(1.1,0);\\pic at (1.6,0){key=c-bad};\\draw[msg] (2.15,0)--(2.75,0);\\pic at (3.25,0){cert};\n", "Made with the \\bad{private} key of A. Nobody else can make it."),
])

# ------------------------------------------------------------------ simple, unprotected (figure 1 of the handout)
D = ("D", "Directory", "db")
OUT["14_unprot"] = steps(4, [
    ("1. Name and password", talk([A, B], [("A", "B", "A, password", "msg")], {"A": [("password", "old")]}, gap=2.9)),
    ("2. B asks the directory", talk([B, D], [("B", "D", "A, password?", "msg")], {"D": [("list of users", "old")]}, gap=2.9)),
    ("3. The directory compares", talk([B, D], [("D", "B", "right / wrong", "msg")], {"D": [("list of users", "read")]}, gap=2.9)),
    ("4. B tells A", talk([A, B], [("B", "A", "yes / no", "msg")], {"B": [("A is A", "good")]}, gap=2.9)),
])
OUT["14_unprotbad"] = pic("\\pic at (0,0){person};\\node[who,anchor=north] at (0,-.42){A};\\pic at (12.6,0){server};\\node[who,anchor=north] at (12.6,-.42){B};\n"
                          "\\draw[msg] (.6,.1)--node[small,above,pos=.25]{A, password \\texttt{12}}(12.0,.1);\\pic at (3.8,-.62){evil};\\draw[msgbad] (3.8,.05)--(3.8,-.12);\n"
                          "\\node[small,anchor=west,text=c-bad] at (4.3,-.62){C reads the password \\texttt{12} and can use it every day.};\n")

# ------------------------------------------------------------------ simple, protected (figure 2)
OUT["14_boxes"] = pic(r"""
\draw[draw=c-line,fill=c-soft,rounded corners=1mm] (1.7,-3.05) rectangle (9.4,.55);
\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.3cm,minimum height=2.2cm,font=\bfseries](f) at (3.2,-.75){$f_1$};
\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.3cm,minimum height=1.7cm,font=\bfseries](g) at (7.2,-1.95){$f_2$};
\foreach \y/\t/\w/\c in {0/$A$/name of the user/c-head,-.5/$passw_A$/password/c-bad,-1/$t1_A$/timestamp/c-head,-1.5/$q1_A$/random number/c-head}{
  \node[small,anchor=east,text=\c](a) at (1.1,\y){\textbf{\t}};\draw[msgold,draw=\c] (1.15,\y)--(2.55,\y);\node[small,anchor=east,text=c-mute] at (-.2,\y){\w};}
\foreach \y/\t/\w in {-2.1/$t2_A$/second timestamp,-2.6/$q2_A$/second random number}{
  \node[small,anchor=east,text=c-head] at (1.1,\y){\textbf{\t}};\draw[msgold,draw=c-head] (1.15,\y)--(6.55,\y);\node[small,anchor=east,text=c-mute] at (-.2,\y){\w};}
\draw[msg] (3.85,-.35)--(10.3,-.35);\node[tag=c-good,anchor=west] at (10.35,-.35){Protected1};
\draw[msg] (5.2,-.35)|-(6.55,-1.5);\fill[c-now] (5.2,-.35)circle(.06);
\draw[msg] (7.85,-1.95)--(10.3,-1.95);\node[tag=c-good,anchor=west] at (10.35,-1.95){Protected2};
""")
OUT["14_prot"] = steps(3, [
    ("1. A sends no password", talk([A, B], [("A", "B", "$t1_A,\\,q1_A,\\,A$, Protected1", "msg")], {"A": [("password", "old")], "B": [("password of A", "old")]}, gap=4.3)
     + "\\capt{This message is called Authenticator1.}"),
    ("2. B computes the same thing", talk([A, B], [], {"A": [("password", "old")], "B": [("$f_1(t1_A,q1_A,A,$ stored)", "now")]}, gap=4.3)
     + "\\capt{With the received $t1_A,q1_A,A$ and with \\textbf{its own copy} of the password.}"),
    ("3. B compares and answers", talk([A, B], [("B", "A", "yes / no", "msgok")], {"A": [], "B": [("equal: \\good{yes, it is A}", "good")]}, gap=4.3)
     + "\\capt{Different: no.}"),
])

# final 2019, Q7
STR = lambda s: sum(ord(c) for c in s)
x1 = STR("EMU1213")
p1 = x1 % 256
x2 = STR(f"{p1}24")
p2 = (2 * x2 + 1) % 256
assert (STR("USER12"), STR("USER12") % 256) == (418, 162) and (x1, p1, x2, p2) == (430, 174, 258, 5)


def codes(s, fills=None):
    return bitrow(s, fills, cw=.52, ch=.46, bottom=[str(ord(c)) for c in s])


w1 = STR("EMU1313") % 256
w2 = (2 * STR(f"{w1}24") + 1) % 256
assert w2 != p2
OUT["14_prot2019"] = steps(2, [
    ("1. Put the strings together for $f_1$", "\\small A + password + $t1$ + $q1$\\\\[1mm]" + codes("EMU1213", {3: "c-badbg", 4: "c-badbg"}) + "\\\\[3mm]ASCII code under every letter. \\bad{12} is the password."),
    ("2. Protected1", f"\\small $x=69+77+85+49+50+49+51=\\mathbf{{{x1}}}$\\\\[1.5mm]Protected1 $={x1}\\bmod256={x1}-256=\\mathbf{{{p1}}}$"),
    ("3. Put the strings together for $f_2$", "\\small Protected1 + $t2$ + $q2$\\\\[1mm]" + codes("17424", {0: "c-nowbg", 1: "c-nowbg", 2: "c-nowbg"}) + "\\\\[3mm]The number 174 becomes the text \\now{``174''}."),
    ("4. Protected2", f"\\small $x=49+55+52+50+52=\\mathbf{{{x2}}}$\\\\[1.5mm]$2x+1=2\\cdot{x2}+1={2 * x2 + 1}$\\\\[1mm]Protected2 $={2 * x2 + 1}\\bmod256={2 * x2 + 1}-512=\\mathbf{{{p2}}}$"),
    ("5. What A sends", talk([("A", "EMU", "person"), ("B", "B", "server")], [("A", "B", "\\texttt{EMU}, $t1$=\\texttt{1}, $t2$=\\texttt{2}, $q1$=\\texttt{3}, $q2$=\\texttt{4}, \\textbf{5}", "msg")], {}, gap=6.2) + "\\capt{Not the password!}"),
    ("6. What B does", f"\\small B takes its stored password 12 and gets the same: 174, then \\textbf{{5}}. $5=5$ \\good{{accept}}\\\\[1mm]A wrong password 13 gives {w1}, then {w2}. ${w2}\\neq5$ \\bad{{reject}}"),
])

# ------------------------------------------------------------------ X.509 strong authentication (figure 14.5)
def packet(owner, parts, left, right, note):
    """a signed message as a row of boxes; parts = [(text, width, colour, what it is)]"""
    out, x = [], 0.0
    total = sum(p[1] for p in parts)
    out.append(f"\\draw[draw=c-bad,line width=1pt,rounded corners=1mm,fill=white] (-.12,-.44) rectangle ({total + .12:.2f},.92);\n\\node[small,anchor=south west,text=c-bad] at (-.1,.40) {{{owner}\\{{\\dots\\}} = {note}}};\n")
    for t, w, fill, what in parts:
        out.append(f"\\draw[draw=c-line,fill={fill}] ({x:.2f},-.31) rectangle ({x + w:.2f},.33);\n\\node[font=\\small] at ({x + w / 2:.2f},.01) {{{t}}};\n"
                   f"\\node[lab,anchor=north,text width={w - .12:.2f}cm,font=\\scriptsize] at ({x + w / 2:.2f},-.62) {{\\hyphenpenalty=10000 {what}}};\n")
        x += w
    out.append(f"\\pic at (-1.75,0) {{{left[1]}}};\n\\node[who,anchor=north] at (-1.75,-.42) {{{left[0]}}};\n\\pic at ({total + 1.75:.2f},0) {{{right[1]}}};\n\\node[who,anchor=north] at ({total + 1.75:.2f},-.42) {{{right[0]}}};\n"
               f"\\draw[msg] (-1.2,0)--(-.2,0);\n\\draw[msg] ({total + .2:.2f},0)--({total + 1.2:.2f},0);\n")
    return pic("".join(out))


OUT["14_oneway"] = packet("A", [
    ("$t_A$", 1.9, "k5", "timestamp: until when the message is valid"), ("$r_A$", 1.9, "k1", "nonce: a new random number"), ("$ID_B$", 1.9, "k2", "for whom: the name of B"),
    ("$sgnData$", 2.2, "c-soft", "any other data (optional)"), ("$E_{P_B}[K_{AB}]$", 2.9, "k4", "a session key, locked with the public key of B (optional)")],
    ("A", "person"), ("B", "server"), "signed with the \\textbf{private} key of A")
OUT["14_reply"] = packet("B", [
    ("$t_B$", 1.6, "k5", "timestamp"), ("$r_B$", 1.6, "k1", "new nonce of B"), ("$ID_A$", 1.6, "k2", "for whom: A"), ("$\\mathbf{r_A}$", 2.1, "c-nowbg", "\\textbf{the nonce of A comes back}: a fresh answer"),
    ("$sgnData$", 1.9, "c-soft", "data (optional)"), ("$E_{P_A}[K_{BA}]$", 2.6, "k4", "key, locked with the public key of A")],
    ("B", "server"), ("A", "person"), "signed with the \\textbf{private} key of B")


OUT["14_twoway"] = ladder([("A", "A", "person"), ("B", "B", "server")], [
    ("A", "B", "A$\\{\\,t_A,\\,r_A,\\,ID_B,\\,sgnData,\\,E_{P_B}[K_{AB}]\\,\\}$", "msgold"),
    ("B", "A", "B$\\{\\,t_B,\\,r_B,\\,ID_A,\\,\\mathbf{r_A},\\,sgnData,\\,E_{P_A}[K_{BA}]\\,\\}$", "msg")], gap=8.2)
OUT["14_threeway"] = ladder([("A", "A", "person"), ("B", "B", "server")], [
    ("A", "B", "A$\\{\\,0,\\,r_A,\\,ID_B,\\,sgnData,\\,E_{P_B}[K_{AB}]\\,\\}$", "msgold"),
    ("B", "A", "B$\\{\\,0,\\,r_B,\\,ID_A,\\,\\mathbf{r_A},\\,sgnData,\\,E_{P_A}[K_{BA}]\\,\\}$", "msgold"),
    ("A", "B", "A$\\{\\,\\mathbf{r_B}\\,\\}$", "msg")], gap=8.2)
OUT["14_fourattacks"] = steps(4, [
    ("C changes the message", pic("\\pic at (0,0){doc=c-bad};\\draw[msgbad] (.45,0)--(1.5,0);\\pic at (2.1,0){server};\n") + "\\capt{The \\textbf{signature} of A does not fit any more.}"),
    ("C sends it to D, not to B", pic("\\pic at (0,0){doc};\\draw[msgbad] (.45,0)--(1.5,0);\\pic at (2.1,0){pc};\\node[small,anchor=west] at (2.5,0){D};\n") + "\\capt{D reads $\\mathbf{ID_B}$: ``not for me''.}"),
    ("C sends a copy tomorrow", pic("\\pic at (0,0){doc};\\pic[scale=.8] at (.95,.32){clock=c-bad};\\draw[msgbad] (.45,0)--(1.5,0);\\pic at (2.1,0){server};\n") + "\\capt{The \\textbf{timestamp} $t_A$ is over.}"),
    ("C sends a copy at once", pic("\\pic at (0,0){doc};\\pic at (.15,-.1){doc=c-bad};\\draw[msgbad] (.55,0)--(1.5,0);\\pic at (2.1,0){server};\n") + "\\capt{B has seen the \\textbf{nonce} $r_A$ already.}"),
])
OUT["14_nonces"] = steps(3, [
    ("10:00\\enspace $r_A=7051$, valid until 10:05", tab([["nonce", "keep until"], ["\\now{7051}", "10:05"]], "ll") + "\\capt{Not in the list: \\good{accept}, write it down.}"),
    ("10:02\\enspace the same message again", tab([["nonce", "keep until"], ["\\bad{7051}", "10:05"]], "ll") + "\\capt{7051 is in the list: \\bad{replay, reject}.}"),
    ("10:06\\enspace the same message again", tab([["nonce", "keep until"], ["\\muted{7051 deleted}", ""]], "ll") + "\\capt{The timestamp 10:05 is over: \\bad{reject}. So the list stays short.}"),
])

# ------------------------------------------------------------------ the flaw of the three-way procedure
g3 = 3.0
P3 = [("A", "A", "person"), ("C", "C", "evil"), ("B", "B", "server")]
OUT["14_flaw"] = steps(2, [
    ("0. Earlier: C recorded an old login of A", talk(P3, [("A", "B", "A$\\{0,\\,I_A,\\,B,\\dots\\}$", "msgold")], {"C": [("copy of the old message", "bad")]}, gap=g3)
     + "\\capt{$I_A$ = nonce of A. The timestamps are 0, so B cannot see that a message is old.}"),
    ("1. C sends the old message to B", talk(P3, [("C", "B", "A$\\{0,I_A,B,\\dots\\}$", "msgbad")], {"C": [("old copy", "bad")], "B": [("``A wants to talk''", "bad")]}, gap=g3, base=.62)),
    ("2. B answers with a new nonce $I_B'$", talk(P3, [("B", "C", "B$\\{0,I_A,B,\\mathbf{I_B'}\\dots\\}$", "msg")], {"C": [("needs A$\\{I_B'\\}$ now", "bad")], "B": [("waits for A$\\{I_B'\\}$", "old")]}, gap=g3, base=.62)
     + "\\capt{C cannot sign as A. So C needs the help of the real A.}"),
    ("3. A starts to talk to C (a normal login)", talk(P3, [("A", "C", "A$\\{0,I_A',C,\\dots\\}$", "msg")], {"A": [("wants to talk to C", "old")], "C": [("has $I_B'$ from B", "bad")], "B": [("waits for A$\\{I_B'\\}$", "old")]}, gap=g3, base=.62)),
    ("4. C answers A with the nonce \\textbf{of B}", talk(P3, [("C", "A", "C$\\{0,I_A',C,\\mathbf{I_B'}\\dots\\}$", "msgbad")], {"A": [("must sign $I_B'$", "now")], "B": [("waits for A$\\{I_B'\\}$", "old")]}, gap=g3, base=.62)
     + "\\capt{For A this is a normal nonce of C.}"),
    ("5. A signs, and C passes it on to B", talk(P3, [("A", "C", "A$\\{I_B'\\}$", "msg"), ("C", "B", "A$\\{I_B'\\}$", "msgbad")], {"A": [("talks to C", "old")], "C": [("\\textbf{is ``A'' for B}", "bad")], "B": [("``this is really A''", "bad")]}, gap=g3, lift=0)),
])
OUT["14_fix"] = steps(2, [
    ("Without the fix: A$\\{I_B'\\}$", talk(P3, [("A", "C", "A$\\{I_B'\\}$", "msg"), ("C", "B", "A$\\{I_B'\\}$", "msgbad")], {"B": [("fits: \\bad{fooled}", "bad")]}, gap=g3, lift=0)
     + "\\capt{Nobody can see for \\textbf{whom} A signed it.}"),
    ("With the fix: the name of the partner inside", talk(P3, [("A", "C", "A$\\{I_B',\\mathbf{C}\\}$", "msg"), ("C", "B", "A$\\{I_B',\\mathbf{C}\\}$", "msgbad")], {"B": [("``C''? Not me: \\good{reject}", "good")]}, gap=g3, lift=0)
     + "\\capt{A signs for C, because A talks to C. B wants to see A$\\{I_B',B\\}$.}"),
])

# ------------------------------------------------------------------ Lamport's one-time password
OUT["14_chainidea"] = pic(
    "".join(f"\\node[draw={'c-bad' if i == 0 else 'c-head'},fill={'c-badbg' if i == 0 else ('c-goodbg' if i == 6 else 'white')},rounded corners=.6mm,minimum width=1.15cm,minimum height=.62cm,font=\\small](p{i}) at ({i * 2.25:.2f},0){{$p_{i}$}};\n" for i in range(7))
    + "".join(f"\\draw[msg] (p{i})--node[tiny,above]{{$h$}}(p{i + 1});\n" for i in range(6))
    + "\\node[small,anchor=south,text=c-bad] at (p0.north){secret, random};\\node[small,anchor=south,text=c-good] at (p6.north){stored at the server};\n"
    + "".join(f"\\node[small] at ({i * 2.25:.2f},-.62){{{t}}};\n" for i, t in ((5, "\\rd{1st login}"), (4, "\\rd{2nd login}"), (3, "\\rd{3rd login}"), (2, "\\rd{4th login}"), (1, "\\rd{5th login}"), (0, "\\bad{stop}")))
    + "\\draw[msgread] (11.8,-1.05)--node[small,below]{the passwords are used from right to left}(.2,-1.05);\n")
OUT["14_otp"] = ladder([("C", "client C", "person"), ("S", "server S", "server")], [
    ("C", None, "password $p_0$ in the head of C", "c-bad"),
    ("C", "S", "1.\\enspace my name: $C\\_ID$", "msg"),
    ("S", "C", "2.\\enspace Counter\\qquad (for example 6)", "msg"),
    ("C", "S", "3.\\enspace $C\\_ID$,\\enspace $pwd=h^{\\,Counter-1}(p_0)$", "msg"),
    ("S", None, "4.\\enspace $h(pwd)$ = stored password? \\good{Yes: C is authenticated.}", "c-read"),
    ("S", None, "new record: (Counter $-1$,\\enspace $pwd$,\\enspace $C\\_ID$)", "c-now")], gap=8.0, dy=.86)


def otp_problem(a, b, e, m, p0, N, user="A"):
    """h(x) = (a x + b)^e mod m: the chain, the record, the first login"""
    h = lambda x: (a * x + b) ** e % m
    ch = al.otp(h, p0, N)
    rows = []
    for i in range(1, N + 1):
        x = ch[i - 1]
        s = a * x + b
        red = s % m
        work = f"({a}\\cdot{x}+{b})^{{{e}}}={s}^{{{e}}}"
        if red != s:        # as in the class solution: first make the base small
            work += f"\\equiv{red}^{{{e}}}"
        work += f"={red ** e}" if red > 1 else ""
        last = i == N
        rows.append([f"$p_{{{i}}}$", f"$h({x})$", f"${work}$", "$\\to$", f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{ch[i]}}}$}}" if last else (f"\\colorbox{{c-nowbg}}{{$\\mathbf{{{ch[i]}}}$}}" if i == N - 1 else f"$\\mathbf{{{ch[i]}}}$")])
    table = tab(rows, "l@{\\;=\\;}l@{\\;=\\;}l@{\\;}c@{\\;}r", head=False, size="\\small", rules=False, stretch=1.25)
    pwd, stored = ch[N - 1], ch[N]
    s = a * pwd + b
    out = steps(2, [
        (f"1. Initialization: the chain (always mod {m})", f"\\small $p_0={p0}$\\\\[.5mm]" + table),
        ("2. The record at the server", talk([("C", user, "person"), ("S", "S", "server")], [("C", "S", f"safely: $N={N}$, $p_{{{N}}}={stored}$", "msg")], {"C": [(f"$p_0={p0}$ (secret)", "bad")], "S": [(f"$(\\,{user},\\ {N},\\ {stored}\\,)$", "now")]}, gap=5.2)
         + "\\capt{(client ID, Counter, password). For example given personally.}"),
        ("3. First login: the password", talk([("C", user, "person"), ("S", "S", "server")], [("S", "C", f"Counter $={N}$", "msg"), ("C", "S", f"$pwd=h^{{{N}-1}}(p_0)=p_{{{N - 1}}}=\\mathbf{{{pwd}}}$", "msg")], {"C": [(f"computes the chain up to $p_{{{N - 1}}}$", "now")], "S": [(f"$({user},{N},{stored})$", "old")]}, gap=5.2)),
        ("4. The server checks and updates", f"\\small $h({pwd})=({a}\\cdot{pwd}+{b})^{{{e}}}={s}^{{{e}}}\\bmod{m}=\\mathbf{{{h(pwd)}}}$\\\\[1mm]This is the stored password {stored}. \\good{{A is authenticated.}}\\\\[2mm]"
         f"New record: \\colorbox{{c-nowbg}}{{$(\\,{user},\\ {N - 1},\\ {pwd}\\,)$}}"),
    ])
    assert h(pwd) == stored
    return out, ch


OUT["14_otp1"], CH1 = otp_problem(3, 4, 2, 19, 2, 6)
OUT["14_otp2"], CH2 = otp_problem(3, 2, 3, 13, 1, 6)
assert CH1 == [2, 5, 0, 16, 6, 9, 11] and CH2 == [1, 8, 0, 8, 0, 8, 0]


def all_logins(ch, N, user="A"):
    rows = [["Login", "S sends Counter", "A sends", "S checks", "new record at S"]]
    for k in range(1, N):
        c = N - k + 1
        rows.append([str(k), str(c), f"$p_{{{c - 1}}}=\\mathbf{{{ch[c - 1]}}}$", f"$h({ch[c - 1]})={ch[c]}$ \\good{{ok}}", f"$({user},\\ {c - 1},\\ {ch[c - 1]})$"])
    rows.append([str(N), "1", f"\\bad{{$\\mathbf{{p_0={ch[0]}}}$ in clear: stop!}}", "", "\\now{start again with a new $\\mathbf{p_0}$}"])
    return tab(rows, "c@{\\hspace{7mm}}c@{\\hspace{7mm}}l@{\\hspace{7mm}}l@{\\hspace{7mm}}l", size="\\small")


OUT["14_logins"] = all_logins(CH1, 6)
OUT["14_threeways"] = steps(3, [
    ("1. Read the database of the server", pic("\\pic at (0,0){db};\\pic at (2.2,0){evil};\\draw[msgbad] (.5,0)--node[small,above]{$h(x)$}(1.7,0);\n") + "\\capt{Solved by \\textbf{storing only $h(x)$}: from $h(x)$ nobody finds $x$.}"),
    ("2. Listen on the line", pic("\\pic at (0,0){pc};\\pic at (3,0){server};\\draw[msg] (.5,.1)--(2.5,.1);\\pic at (1.5,-.45){evil};\n") + "\\capt{Solved by \\textbf{a new password every time}.}"),
    ("3. The user is careless", pic("\\pic at (0,0){person};\\node[tag=c-bad,anchor=west] at (.5,.1){my password is \\texttt{1234}};\n") + "\\capt{Not solved by any protocol. The body itself must be checked (voice, finger).}"),
])
OUT["14_listener"] = pic(
    "".join(f"\\node[draw=c-head,fill={f},rounded corners=.6mm,minimum width=1.05cm,minimum height=.56cm,font=\\small](p{i}) at ({k * 2.9:.2f},0){{$p_{i}$}};\n" for k, (i, f) in enumerate(((3, "white"), (4, "c-badbg"), (5, "white"), (6, "white"))))
    + "\\draw[msgok] (p4)--node[tiny,above]{$h$: easy}(p5);\\draw[msgok] (p5)--node[tiny,above]{$h$: easy}(p6);\\draw[msgbad,dashed] (p4)--node[tiny,above]{not possible}(p3);\n"
    "\\node[small,anchor=north,text=c-bad] at (p4.south){C heard this};\\node[small,anchor=north,text=c-mute] at ([yshift=-.4mm]$(p5.south)!.5!(p6.south)$){old passwords, already used};\\node[small,anchor=north,text=c-good] at (p3.south){next password};\n")
OUT["14_otpkinds"] = steps(3, [
    ("Time (token)", pic("\\pic[scale=1.2] at (0,0){phone};\\node[tag=c-now] at (1.35,.12){\\texttt{492\\,038}};\\pic at (2.75,.1){clock};\n") + "\\capt{The number changes for example every 30 seconds. Token and server have the same clock. Example: \\textbf{TOTP}, Google Authenticator.}"),
    ("Hash chain", pic("\\node[tag=c-line](a) at (0,0){$p_1$};\\node[tag=c-now](b) at (1.5,0){$p_2$};\\node[tag=c-line](c) at (3,0){$p_3$};\\draw[msgold] (a)--(b);\\draw[msgold] (b)--(c);\n") + "\\capt{Each password comes from the chain, in a fixed order. This is \\textbf{Lamport}'s way. Example: \\textbf{S/KEY}.}"),
    ("Challenge and response", talk([("A", "A", "person"), ("B", "S", "server")], [("B", "A", "random number", "msg"), ("A", "B", "answer", "msgok")], {}, gap=3.2, lift=.42) + "\\capt{The new password depends on the question of the server, often also on a counter.}"),
])

# ------------------------------------------------------------------ small number attacks
h1 = lambda x: (3 * x + 4) ** 2 % 19
small = [CH1[1]]
for _ in range(4):
    small.append(h1(small[-1]))
assert small == [5, 0, 16, 6, 9] and small[-1] == CH1[5]
CC, SS = ("C", "A", "person"), ("S", "S", "server")
EV = ("E", "C", "evil")
OUT["14_smallotp"] = steps(2, [
    ("1. C plays the server and sends a \\bad{small} Counter", talk([CC, EV, SS], [("C", "E", "``my name is A''", "msg"), ("E", "C", "Counter $=\\mathbf2$", "msgbad")], {"S": [("$(A,\\ 6,\\ 11)$", "old")]}, gap=3.0)
     + "\\capt{The right answer would be 6.}"),
    ("2. A answers honestly", talk([CC, EV, SS], [("C", "E", "$h^{2-1}(p_0)=p_1=\\mathbf5$", "msg")], {"E": [("$p_1=5$", "bad")], "S": [("$(A,\\ 6,\\ 11)$", "old")]}, gap=3.0, base=.62)
     + "\\capt{A does not remember which Counter was used last.}"),
    ("3. C goes \\textbf{forward} in the chain", "\\small " + "\\\\[.6mm]".join(f"$p_{{{i + 2}}}=h({small[i]})={small[i + 1] if i < 3 else chr(92) + 'mathbf{' + str(small[i + 1]) + '}'}$" for i in range(4)) + "\\capt{Forward is easy for everybody.}"),
    ("4. C logs in as A", talk([CC, EV, SS], [("E", "S", "$pwd=p_5=\\mathbf9$", "msgbad")], {"E": [("$p_1,p_2,p_3,p_4,p_5$", "bad")], "S": [("$h(9)=11$: ``hello A''", "bad")]}, gap=3.0)
     + "\\capt{And later with $p_4$, $p_3$, $p_2$, $p_1$: \\bad{five} logins.}"),
])
# RSA with a small public exponent
m0, n0 = 3, 33
assert m0 ** 3 < n0 and gcd(3, 20) == 1
MODS, mm = (33, 85, 46), 10
cs = [pow(mm, 3, n) for n in MODS]
assert cs == [10, 65, 34] and all(gcd(a, b) == 1 for a, b in ((33, 85), (33, 46), (85, 46))) and all(gcd(3, f) == 1 for f in (20, 64, 22))
hits = [x for x in range(33 * 85 * 46) if all(x % n == c for n, c in zip(MODS, cs))]
assert hits == [1000] and round(1000 ** (1 / 3)) == mm
# Wiener's attack, the small example of the textbooks
eW, NW = 17993, 90581
q0, rest = [], (eW, NW)
u, v = rest
while v:
    q0.append(u // v)
    u, v = v, u % v
conv = []
hh, kk = (1, 0), (0, 1)
for q in q0:
    hh, kk = (q * hh[0] + hh[1], hh[0]), (q * kk[0] + kk[1], kk[0])
    conv.append((hh[0], kk[0]))
assert q0[:3] == [0, 5, 29] and conv[:3] == [(0, 1), (1, 5), (29, 146)]
kW, dW = conv[1]
phiW = (eW * dW - 1) // kW
sW = NW - phiW + 1
assert (eW * dW - 1) % kW == 0 and phiW == 89964 and sW == 618 and 239 * 379 == NW and 239 + 379 == sW and eW * dW % phiW == 1
# the small subgroup of Z11*
assert [pow(10, x, 11) for x in range(1, 7)] == [10, 1, 10, 1, 10, 1]
OUT["14_smallrsa"] = steps(3, [
    ("Small message, small public $e=3$", "\\small $N=33$, $m=3$\\\\[1mm]$C=3^3=27$\\\\[1mm]$27<33$, so ``mod 33'' did nothing!\\\\[1mm]\\bad{Attacker:} $\\sqrt[3]{27}=\\mathbf3$\\capt{No private key was needed.}"),
    ("The same $m$ to three people, $e=3$", "\\small $m^3\\bmod33=10$\\\\$m^3\\bmod85=65$\\\\$m^3\\bmod46=34$\\\\[1mm]Only one number below $33\\cdot85\\cdot46$ fits: $m^3=1000$\\\\[1mm]\\bad{Attacker:} $\\sqrt[3]{1000}=\\mathbf{10}$"),
    ("Small subgroup in Diffie--Hellman", "\\small $q=11$. The attacker sends $Y=10$.\\\\[1mm]$10^X\\bmod11=10,1,10,1,\\dots$\\\\[1mm]Only \\textbf{two} possible keys $K$.\\\\[1mm]Try both. $K=1$: $X$ is even.\\capt{The numbers $\\{1,10\\}$ are a \\textbf{small subgroup}.}"),
])
OUT["14_wiener"] = steps(4, [
    ("1. Known: $e$ and $N$", f"\\small $N={NW}$\\\\$e={eW}$\\\\[1mm]Euclid with $e$ and $N$ gives the quotients $0,\\,5,\\,29,\\dots$"),
    ("2. Short fractions near $e/N$", "\\small $0$,\\quad $\\dfrac1{5}$,\\quad $\\dfrac{29}{146}$,\\enspace\\dots\\capt{Continued fraction: $0+\\frac{1}{5+\\dots}$}"),
    ("3. Try $\\frac kd=\\frac15$", f"\\small $\\varphi=\\dfrac{{e\\cdot5-1}}{{1}}={phiW}$\\\\[1mm]$p+q=N-\\varphi+1={sW}$"),
    ("4. Check", f"\\small $p\\cdot q={NW}$ and $p+q={sW}$:\\\\[1mm]$p=379$, $q=239$ \\good{{fits}}\\\\[1mm]\\bad{{private key $\\mathbf{{d=5}}$ found}}"),
])

# ------------------------------------------------------------------ MD5 (for reading)
assert (448 + 512) % 512 == 448
OUT["14_md5pad"] = pic(r"""
\draw[draw=c-line,fill=c-readbg] (0,0) rectangle (6.2,.62);\node[small] at (3.1,.31){message};
\draw[draw=c-line,fill=c-nowbg] (6.2,0) rectangle (10.0,.62);\node[small] at (8.1,.31){\texttt{1000\dots0}};
\draw[draw=c-line,fill=c-goodbg] (10.0,0) rectangle (12.6,.62);\node[small] at (11.3,.31){length (64 bits)};
\draw[decorate,decoration={brace,amplitude=1.5mm},c-name] (0,.75)--(10.0,.75) node[midway,above=1.6mm,lab]{length $\equiv448\pmod{512}$};
\draw[decorate,decoration={brace,mirror,amplitude=1.5mm},c-name] (0,-.13)--(12.6,-.13) node[midway,below=1.6mm,lab]{a multiple of 512 bits: blocks $Y_0,Y_1,\dots,Y_{L-1}$};""")
OUT["14_md5chain"] = pic("".join(
    f"\\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.35cm,minimum height=.85cm,font=\\small](h{i}) at ({i * 3.3:.2f},0){{$H_{{MD5}}$}};\n\\node[tag=c-read](y{i}) at ({i * 3.3:.2f},1.25){{{y}}};\\draw[msgread] (y{i})--node[tiny,right]{{512}}(h{i});\n"
    for i, y in enumerate(("$Y_0$", "$Y_1$", "\\dots", "$Y_{L-1}$")))
    + "\\node[tag=c-line](iv) at (-2.4,0){IV};\\draw[msgold] (iv)--node[tiny,above]{128}(h0);\\draw[msgold] (h0)--node[tiny,above]{$CV_1$}(h1);\\draw[msgold] (h1)--node[tiny,above]{$CV_2$}(h2);\\draw[msgold] (h2)--node[tiny,above]{$CV_{L-1}$}(h3);\n"
    "\\node[tag=c-good](d) at (12.9,0){digest: 128 bits};\\draw[msgok] (h3)--(d);\n")
F = lambda b, c, d: (b & c) | ((1 - b) & d)
Bv, Cv, Dv = "11010", "00101", "11101"
Fv = "".join(str(F(int(x), int(y), int(z))) for x, y, z in zip(Bv, Cv, Dv))
assert Fv == "00101"
rows = [["Bit", "$b$", "$c$", "$d$", "$b\\wedge c$", "$\\bar b\\wedge d$", "$F=(b\\wedge c)\\vee(\\bar b\\wedge d)$", "short way"]]
for i, (x, y, z) in enumerate(zip(Bv, Cv, Dv), 1):
    bx, cy, dz = int(x), int(y), int(z)
    rows.append([str(i), f"\\now{{{x}}}", f"\\rd{{{y}}}" if bx else f"\\muted{{{y}}}", f"\\rd{{{z}}}" if not bx else f"\\muted{{{z}}}", f"${x}\\wedge{y}={bx & cy}$", f"${1 - bx}\\wedge{z}={(1 - bx) & dz}$",
                 f"${bx & cy}\\vee{(1 - bx) & dz}=\\mathbf{{{F(bx, cy, dz)}}}$", f"$b={x}$: take ${'c' if bx else 'd'}={cy if bx else dz}$"])
OUT["14_f2019"] = tab(rows, "c@{\\hspace{6mm}}c@{\\hspace{4mm}}c@{\\hspace{4mm}}c@{\\hspace{6mm}}c@{\\hspace{6mm}}c@{\\hspace{6mm}}c@{\\hspace{6mm}}l", size="\\small")
rho2 = [(1 + 5 * i) % 16 for i in range(16)]
assert rho2 == [1, 6, 11, 0, 5, 10, 15, 4, 9, 14, 3, 8, 13, 2, 7, 12]
OUT["14_rho"] = tab([["step $i$"] + [str(i) for i in range(16)],
                     ["round 1: $i$"] + [str(i) for i in range(16)],
                     ["round 2: $(1+5i)\\bmod16$"] + [str(v) for v in rho2],
                     ["round 3: $(5+3i)\\bmod16$"] + [str((5 + 3 * i) % 16) for i in range(16)],
                     ["round 4: $7i\\bmod16$"] + [str(7 * i % 16) for i in range(16)]], "l" + "r" * 16, size="\\footnotesize", sep="4.2pt")
OUT["14_md5step"] = pic(r"""
\foreach \x/\t/\c in {0/a/c-nowbg,1.6/b/white,3.2/c/white,4.8/d/white}{\node[draw=c-head,fill=\c,minimum width=1.25cm,minimum height=.55cm,font=\small](\t) at (\x,0){$\t$};}
\node[flow](g) at (3.2,-1.15){$g$ ($F$, $G$, $H$ or $I$)};\draw[msgold] (b)--(1.6,-.72)-|([xshift=-6mm]g.north);\draw[msgold] (c)--(g);\draw[msgold] (d)--(4.8,-.72)-|([xshift=6mm]g.north);
\foreach \y/\n in {-1.15/p1,-1.85/p2,-2.55/p3,-3.95/p4}{\node[circle,draw=c-now,fill=c-nowbg,inner sep=1pt,font=\small](\n) at (0,\y){$+$};}
\draw[msg] (a)--(p1);\draw[msg] (p1)--(p2);\draw[msg] (p2)--(p3);\node[flow,fill=c-nowbg,draw=c-now](r) at (0,-3.25){$<<<s$};\draw[msg] (p3)--(r);\draw[msg] (r)--(p4);\draw[msgold] (g)--(p1);
\node[tag=c-read](x) at (3.2,-1.85){$X[k]$: a word of the message};\draw[msgread] (x)--(p2);\node[tag=c-read](t) at (3.2,-2.55){$T[i]=\lfloor2^{32}\cdot|\sin i|\rfloor$};\draw[msgread] (t)--(p3);
\draw[msgold] (1.6,-.72)--(1.6,-.95) (1.6,-3.95)--(p4);\node[small,anchor=west] at (1.6,-3.95){$b$};
\node[small,anchor=west,text=c-now] at (-1.45,-3.95){new $a$};""")

# ------------------------------------------------------------------ card
OUT["14_card"] = talk([("A", "A", "person"), ("B", "B", "server")], [("A", "B", "A$\\{\\,t_A,\\,r_A,\\,ID_B\\,\\}$", "msg"), ("B", "A", "B$\\{\\,t_B,\\,r_B,\\,ID_A,\\,r_A\\,\\}$", "msgok")], {}, gap=5.6)
