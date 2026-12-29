"""Pictures of topic 01 (introduction: CIA, AAA, attacks, access control, first look at cryptography, passwords)."""
import hashlib

from figs import Grid, bitrow, pic, steps, tab, talk
from gen_malware import P

OUT = {}
L = lambda t: f"\\badge{{c-head}}{{{t}}}~"


def man(x, name="", y=0, icon="person", col=None):
    c = col or ("c-bad" if icon == "evil" else "c-head")
    return f"\\pic at ({x},{y}){{{icon}={c}}};\n" + (f"\\node[who,text={c},anchor=north] at ({x},{y - .42:.2f}){{{name}}};\n" if name else "")


# ------------------------------------------------------------------ CIA
OUT["01_cia"] = steps(3, [
    (L("C") + "Confidentiality: who reads it?", P(
        man(0, "Alice") + man(4.2, "Bob") + "\\draw[msgok] (.55,.08)--(3.65,.08);\\pic[scale=.9] at (2.1,.45){lock};\n" + man(2.1, "Eve", -.75, "evil") + "\\node[small,anchor=west,text=c-bad] at (2.5,-.7){\\texttt{x7\\#q!}};\n",
        "Only the allowed people can \\textbf{read} the information. Others learn nothing, best not even that it exists.")),
    (L("I") + "Integrity: is it unchanged?", P(
        man(0, "Alice") + man(4.2, "Bob") + "\\draw[msgok] (.55,.08)--node[small,above]{pay 10}(3.65,.08);\\node[small] at (2.1,-1.05){sent: pay 10 \\good{=} received: pay 10};\\path (2.1,-1.35);\n",
        "Nobody can \\textbf{change} the information without permission.")),
    (L("A") + "Availability: is it there in time?", P(
        man(0, "Bob") + "\\pic at (4.2,0){server};\\draw[msgok] (.55,.18)--(3.65,.18);\\draw[msgok] (3.65,-.1)--(.55,-.1);\\pic at (2.1,.68){clock};\\node[small] at (2.1,-1.05){asked 10:00, answer 10:00};\\path (2.1,-1.35);\n",
        "Allowed people can read and change the information \\textbf{when they need it}.")),
])
OUT["01_tools"] = steps(5, [
    (L("C") + "Encryption", P("\\pic at (0,0){doc};\\draw[msg] (.4,0)--(1.0,0);\\pic at (1.5,.05){lock};\n", "Unreadable without the key.")),
    (L("C") + "Access control", P(man(0) + "\\draw[msgok] (.5,0)--(1.1,0);\\pic at (1.6,0){db};\n", "Only for people with a ``need to know''.")),
    (L("C") + "Authentication", P(man(0) + "\\node[tag=c-now,anchor=west] at (.5,.05){who are you?};\n", "Have, know, or are (next page).")),
    (L("C") + "Authorization", P(man(0) + "\\node[tag=c-now,anchor=west] at (.5,.05){may you do it?};\n", "Rules say who may do what.")),
    (L("C") + "Physical security", P("\\pic at (0,0){server};\\draw[c-good,line width=1pt,dash pattern=on 1.2pt off 1.2pt] (-.62,-.52) rectangle (.62,.5);\\draw[msgbad] (1.45,0)--(.72,0);\n", "Locks, no windows, \\textbf{Faraday cage}: copper net, no signal gets in or out.")),
    (L("I") + "Backup", P("\\pic at (0,0){doc};\\draw[msg] (.4,0)--(1.0,0);\\pic at (1.45,0){doc=c-dim};\\pic at (1.65,-.08){doc=c-dim};\n", "Save a copy from time to time.")),
    (L("I") + "Checksum", bitrow(["3", "1", "4", "8"], {3: "c-goodbg"}, cw=.42) + "\\\\[1.2mm]" + bitrow(["3", "9", "4", "8"], {1: "c-badbg"}, cw=.42)
     + "\\capt{Keep $3{+}1{+}4=8$ with the file. Later the sum is 16, not 8: \\bad{changed}.}"),
    (L("I") + "Correcting code", bitrow("111", {}, cw=.42) + "\\\\[1.2mm]" + bitrow("101", {1: "c-badbg"}, cw=.42) + "\\capt{A bit 1 is stored as 111. One bit flips. Two of three say 1: \\good{repaired}.}"),
    (L("A") + "Physical protection", P("\\pic at (0,0){bank};\\node[tag=c-good,anchor=west] at (.55,.0){generator};\n", "The building stands a storm, an earthquake, a power cut.")),
    (L("A") + "Redundancy", P("\\pic at (0,0){server=c-bad};\\pic at (.8,0){server};\\pic at (1.6,0){server};\\draw[c-bad,line width=1.2pt] (-.32,-.4)--(.32,.45);\n", "RAID disks, farms of servers: one fails, the others go on.")),
])
WORDS = ["pay ten today", "pay ten to Jay", "play ten to Jay", "play tennis, Jay", "they play tennis"]
OUT["01_whisper"] = pic("".join(man(i * 3.4, "") + f"\\node[tag={'c-good' if i == 0 else 'c-bad' if i == 4 else 'c-line'},anchor=north] at ({i * 3.4:.1f},-.5){{{w}}};\n" + (f"\\draw[msgold] ({i * 3.4 - 2.8:.1f},.12)--({i * 3.4 - .6:.1f},.12);\n" if i else "") for i, w in enumerate(WORDS)))

# ------------------------------------------------------------------ AAA
OUT["01_aaa"] = steps(3, [
    (L("A") + "Assurance: can I trust it?", P(man(0, "user") + "\\pic at (4.2,0){server};\\node[who,anchor=north] at (4.2,-.42){system};\\draw[msgok] (.55,.2)--node[small,above]{trust}(3.65,.2);\\draw[msgok] (3.65,-.1)--node[small,below]{trust}(.55,-.1);\n",
                                              "How trust is made and managed. People and systems behave \\textbf{as we expect}. It works in both directions.")),
    (L("A") + "Authenticity: is it genuine?", P(man(0, "Alice") + "\\draw[msg] (.55,.08)--(1.45,.08);\\pic at (2.1,.05){cert};\\draw[msgok] (2.7,.08)--(3.6,.08);" + man(4.2, "Bob") + "\\node[small] at (2.1,-.62){signed by Alice};\n",
                                                "Statements, rules and permissions are \\textbf{really from} the person who seems to give them. Tool: \\textbf{digital signature}.")),
    (L("A") + "Anonymity: nobody knows who", P("\\pic at (0,0){doc};\\pic at (.75,0){doc};\\pic at (1.5,0){doc};\\draw[msgbad,dashed] (2.0,.05)--node[small,above]{whose?}(3.6,.05);\\pic at (4.2,0){person=c-dim};\\path (0,-.75);\n",
                                               "A record or an action \\textbf{cannot be connected} to one person.")),
])
OUT["01_music"] = steps(3, [
    ("Policy: how should people behave?", P("\\pic at (0,0){doc};\\node[small,anchor=west,align=left] at (.5,0){``Pay first. You may\\\\play the song and make\\\\a few copies.''};\n")),
    ("Permission: what may \\emph{you} do?", P(man(0) + "\\node[small,anchor=west,align=left] at (.5,0){``You bought song 7:\\\\you may play song 7.''};\n")),
    ("Protection: who stops you?", P("\\pic at (0,0){lock};\\node[small,anchor=west,align=left] at (.5,0){The program refuses\\\\one copy too many.};\n")),
])
OUT["01_cheque"] = steps(4, [
    ("1. Mallory buys", P(man(0, "Mallory") + "\\pic at (2.6,0){phone};\\draw[msg] (.5,.05)--node[small,above]{100 \\$}(2.2,.05);\n", "A cell phone, paid with a paper cheque.")),
    ("2. Mallory signs", P(man(0, "Mallory") + "\\draw[msg] (.5,.05)--(1.3,.05);\\pic at (1.9,.05){cert};\n", "With a pen.")),
    ("3. Mallory denies", P(man(0, "Mallory", col="c-bad") + "\\node[tag=c-bad,anchor=west] at (.5,.1){``not my signature!''};\n", "This is \\bad{repudiation}.")),
    ("4. The bank pays anyway", P("\\pic at (0,0){bank};\\pic at (1.4,.0){cert};\\draw[msgok] (2.0,.05)--(2.8,.05);\\node[small,anchor=west] at (2.85,.05){100 \\$};\\path (0,-.75);\n", "The signature is the proof: \\good{nonrepudiation}.")),
])
assert (3 + 5 + 4) / 3 == 4
OUT["01_anon"] = steps(4, [
    ("Aggregation", P("".join(f"\\node[tag=c-line] at ({i * .8:.1f},0){{{v}}};\n" for i, v in enumerate((3, 5, 4))) + "\\draw[msg] (2.0,0)--(2.6,0);\\node[tag=c-good] at (3.1,0){\\textbf{4}};\n", "Publish only the average (or sum, count, max), not the single salaries.")),
    ("Mixing", P("\\pic[scale=.8] at (0,.35){mail};\\pic[scale=.8] at (0,-.35){mail};\\draw[msg] (.4,.3)--(1.1,.08);\\draw[msg] (.4,-.3)--(1.1,-.08);\\node[tag=c-now] at (1.65,0){mix};\\draw[msg] (2.2,.08)--(2.9,.3);\\draw[msg] (2.2,-.08)--(2.9,-.3);\\pic[scale=.8] at (3.25,.35){mail=c-dim};\\pic[scale=.8] at (3.25,-.35){mail=c-dim};\n",
                 "Many messages go in. Nobody sees which one comes out.")),
    ("Proxy", P(man(0) + "\\draw[msg] (.45,0)--(1.1,0);\\pic at (1.6,0){server};\\draw[msg] (2.05,0)--(2.7,0);\\pic at (3.2,0){cloud};\n", "A trusted helper does it for you. The website sees only the helper.")),
    ("Pseudonym", P(man(0) + "\\draw[msg] (.45,0)--(1.1,0);\\node[tag=c-now,anchor=west] at (1.15,0){\\texttt{blue\\_cat7}};\n", "An invented name. Only a trusted service knows the real one.")),
])


# ------------------------------------------------------------------ vulnerability, threat, attack; the six attacks
def house(open_):
    w = "draw=c-bad,fill=white,line width=1.4pt" if open_ else "draw=c-head,fill=c-readbg"
    return ("\\draw[ic,draw=c-head,fill=c-soft] (0,0) rectangle (1.7,1.0);\\draw[ic,draw=c-head,fill=c-now!25] (-.15,1.0)--(.85,1.6)--(1.85,1.0)--cycle;\\draw[ic,draw=c-head,fill=c-head!30] (.2,0) rectangle (.55,.65);\n"
            f"\\draw[{w}] (.95,.35) rectangle (1.4,.75);\n")


OUT["01_vta"] = steps(3, [
    ("Vulnerability = a weak place", P(house(True) + "\\draw[labar] (2.7,.95)--(1.5,.6);\\node[lab,anchor=west] at (2.7,1.0){open window};\n", "In a computer: an error in a program, a bad password.")),
    ("Threat = a possible danger", P(house(True) + "\\pic at (3.6,.4){evil};\\node[small,text=c-bad,anchor=north] at (3.6,-.02){thinks about it};\n", "Somebody or something \\emph{could} use the weak place.")),
    ("Attack = it really happens", P(house(True) + "\\pic at (2.75,.4){evil};\\draw[msgbad] (2.4,.5)--(1.45,.55);\\path (3.6,-.02) node[small,text=white,anchor=north]{x};\n", "An act, done \\textbf{on purpose}, that uses the weak place.")),
])
SIX = "\\path (0,1.0) (0,-1.75);\n"
OUT["01_six"] = steps(3, [
    ("1. Eavesdropping", P(man(0, "Alice") + man(4.2, "Bob") + "\\draw[msg] (.55,.08)--node[small,above]{PIN 1234}(3.65,.08);\\draw[msgbad,dashed] (2.1,.0)--(2.1,-.4);" + man(2.1, "Eve", -.85, "evil") + SIX,
                           "Somebody listens on the line.\\\\Against \\now{confidentiality}.")),
    ("2. Alteration", P(man(0, "Alice") + man(4.2, "Bob") + man(2.1, "Eve", 0, "evil") + "\\draw[msg] (.5,.1)--node[small,above]{pay 10}(1.65,.1);\\draw[msgbad] (2.55,.1)--node[small,above,text=c-bad]{pay 1000}(3.72,.1);" + SIX,
                        "Catch it, change it, send it on: \\textbf{man in the middle}.\\\\Against \\now{integrity}.")),
    ("3. Denial of service (DoS)", P(man(0, "Alice") + "\\pic at (4.2,0){server=c-bad};\\draw[msg,draw=c-mute] (.55,.08)--(2.9,.08);\\draw[c-bad,line width=1.4pt] (3.0,-.1)--(3.3,.26)(3.0,.26)--(3.3,-.1);" + "".join(f"\\draw[msgbad] ({2.3 + .32 * i:.2f},-.85)--({3.7 + .1 * i:.2f},-.35);" for i in range(5)) + man(1.6, "Eve", -.85, "evil") + SIX,
                                     "So much spam or traffic that real users get no answer.\\\\Against \\now{availability}.")),
    ("4. Masquerading", P(man(0, "Eve", 0, "evil") + man(4.2, "Bob") + "\\draw[msgbad] (.55,.08)--node[small,above]{``From: Alice''}(3.65,.08);\\node[small,align=center] at (2.1,-1.25){\\textbf{phishing}: a false bank page\\\\\\textbf{spoofing}: a false sender address};" + SIX,
                          "Somebody plays another person.\\\\Against \\now{authenticity}.")),
    ("5. Repudiation", P(man(0, "Alice", col="c-bad") + man(4.2, "Bob") + "\\pic at (2.1,.2){doc};\\node[small] at (2.1,-.4){``10 PCs, please''};\\node[tag=c-bad] at (1.1,-1.3){``I never ordered them!''};" + SIX,
                         "Somebody denies an order or the receipt of data.\\\\Against \\now{assurance}.")),
    ("6. Correlation and traceback", P("\\pic at (0,.45){doc};\\pic at (0,-.35){doc};\\pic at (0,-1.15){doc};\\node[small,anchor=west] at (.35,.45){lives in Famagusta};\\node[small,anchor=west] at (.35,-.35){studies CMPE};\\node[small,anchor=west] at (.35,-1.15){plays chess};\n"
                                       "\\draw[msgbad] (2.95,.4)--(3.65,-.1);\\draw[msgbad] (2.95,-.35)--(3.65,-.35);\\draw[msgbad] (2.95,-1.1)--(3.65,-.6);" + man(4.2, "Bob!", -.35) + SIX,
                                       "Many small pieces together show the person.\\\\Against \\now{anonymity}.")),
])
OUT["01_passive"] = steps(2, [
    ("Traffic analysis (passive)", P(man(0, "Alice") + man(6.6, "Bob") + "\\foreach\\y in{-.12,.08,.28}{\\draw[msg] (.6,\\y)--(6.0,\\y);}\\pic[scale=.9] at (3.3,.72){lock};" + man(3.3, "Eve", -.8, "evil") + "\\node[small,anchor=west,text=c-bad,align=left] at (3.8,-.75){``50 mails today,\\\\every one 2 MB''};\n",
                                     "Everything is encrypted. Eve still sees \\textbf{who} talks to whom, \\textbf{how often} and \\textbf{how much}.")),
    ("Replay (active)", P(man(0, "Alice") + "\\pic at (6.6,0){bank};\\node[who,anchor=north] at (6.6,-.42){bank};\\draw[msg] (.6,.18)--node[small,above]{pay 10 to Eve}(6.0,.18);" + man(3.3, "Eve", -.8, "evil") + "\\draw[msgbad] (3.8,-.75)--node[small,below,sloped]{the same again}(6.0,-.1);\\path (0,1.0);\n",
                          "Eve records a message and \\textbf{sends it again} later. Eve does not need to understand it.")),
])
PR = [("Economy of mechanism", "Keep it \\textbf{simple}. Simple things can be understood and tested."),
      ("Fail-safe defaults", "Start with ``\\textbf{no}''. A new user gets the smallest rights."),
      ("Complete mediation", "Check \\textbf{every} access, every time. Bank: log in again after 15 minutes."),
      ("Open design", "The method is \\textbf{public}. Only the key is secret. (Not ``security by obscurity''.)"),
      ("Separation of privilege", "\\textbf{Two} or more conditions, not one: like two keys for one safe."),
      ("Least privilege", "Give only the rights that are \\textbf{needed} for the work."),
      ("Least common mechanism", "Users should \\textbf{share} as little as possible."),
      ("Psychological acceptability", "\\textbf{Easy to use}, as a normal user expects it."),
      ("Work factor", "What does breaking it \\textbf{cost}? Grades need less protection than military secrets."),
      ("Compromise recording", "Sometimes it is enough to \\textbf{record}: a camera, log files.")]
OUT["01_ten"] = steps(5, [(f"{i}. {a}", b) for i, (a, b) in enumerate(PR, 1)])

# ------------------------------------------------------------------ access control
OUT["01_two"] = steps(2, [
    ("1. Authentication: who are you?", P(man(0, "Mike") + "\\pic at (6.6,0){server};\\draw[msg] (.6,.2)--node[small,above]{``I am Mike'', password}(6.0,.2);\\draw[msgok] (6.0,-.1)--node[small,below]{yes, you are Mike}(.6,-.1);\n", "The system makes sure that this is really Mike.")),
    ("2. Authorization: what may you do?", P(man(0, "Mike") + "\\pic at (6.6,0){doc};\\node[small,anchor=north] at (6.6,-.42){\\texttt{/etc/passwd}};\\draw[msgok] (.6,.2)--node[small,above]{read: \\good{yes}}(6.0,.2);\\draw[msgbad,dashed] (.6,-.1)--node[small,below]{write: \\bad{no}}(6.0,-.1);\n", "The system looks up the rights of Mike.")),
])
OUT["01_know"] = steps(3, [
    ("Something you \\textbf{know}", P("\\node[tag=c-now] at (0,0){password};\\node[tag=c-line] at (2.1,0){name of the pet};\n")),
    ("Something you \\textbf{have}", P("\\pic at (0,0){card};\\node[small,anchor=west] at (.5,0){smart card,};\\pic at (2.75,0){key};\\node[small,anchor=west] at (3.2,0){radio key};\n")),
    ("Something you \\textbf{are}", P(man(0) + "\\node[small,anchor=west] at (.5,0){fingerprint, eye, face};\n")),
])

OBJ = ["/etc/passwd", "/usr/bin/", "/u/roberto/", "/admin/"]
SUB = ["root", "mike", "roberto", "backup"]
ACM = {"root": ["rw", "rwx", "rwx", "rwx"], "mike": ["r", "rx", "", ""], "roberto": ["r", "rx", "rwx", ""], "backup": ["r", "rx", "rx", "rx"]}
say = lambda s: ",\\,".join(s) if s else "---"


def acm(by):
    g = Grid(2.35, .5, "\\small")
    for c, o in enumerate(OBJ):
        g.cell(0, c + 1, f"\\texttt{{{o}}}", f"k{c + 1}" if by == "col" else "c-soft", bold=True, font="\\footnotesize")
    for r, s in enumerate(SUB):
        g.cell(r + 1, 0, s, f"k{(5, 1, 2, 4)[r]}" if by == "row" else "c-soft", bold=True)
        for c in range(4):
            g.cell(r + 1, c + 1, say(ACM[s][c]), {"col": f"k{c + 1}", "row": f"k{(5, 1, 2, 4)[r]}", None: None}[by] if ACM[s][c] else None, None if ACM[s][c] else "c-mute")
    if by is None:
        g.raw(f"\\node[lab,anchor=east] at (-1.35,{-2.5 * .5:.2f}){{subjects:\\\\who?}};\\node[lab,anchor=south] at ({2.5 * 2.35:.2f},.32){{objects: on what?}};\n")
        g.frame(2, 2, "c-now", 1.6)
        g.raw(f"\\node[lab,anchor=west] (w) at ({4.75 * 2.35:.2f},{-2 * .5:.2f}){{Mike can read and\\\\execute \\texttt{{/usr/bin/}}}};\\draw[labar] (w.west)--({2.52 * 2.35:.2f},{-2 * .5:.2f});\n")
    return g.tex()


OUT["01_acm"] = acm(None)
OUT["01_acl"] = steps(4, [(f"\\texttt{{{o}}}", "\\begin{tabular}{@{}l@{\\enspace}l@{}}" + "\\\\".join(f"{s}: & {say(ACM[s][c])}" for s in SUB if ACM[s][c]) + "\\end{tabular}", f"colback=k{c + 1}!45,colbacktitle=k{c + 1}") for c, o in enumerate(OBJ)])
OUT["01_cl"] = steps(4, [(s, "\\begin{tabular}{@{}l@{\\enspace}l@{}}" + "\\\\".join(f"\\texttt{{{o}}}: & {say(ACM[s][c])}" for c, o in enumerate(OBJ) if ACM[s][c]) + "\\end{tabular}", f"colback=k{(5, 1, 2, 4)[r]}!45,colbacktitle=k{(5, 1, 2, 4)[r]}") for r, s in enumerate(SUB)])
OUT["01_ls"] = pic("".join(f"\\node[draw=c-line,fill={f},minimum width=.62cm,minimum height=.55cm,inner sep=0pt,font=\\ttfamily] at ({i * .62 + (i // 3) * .25:.2f},0){{{ch}}};\n" for i, (ch, f) in enumerate(zip("rw-r-----", ["k1"] * 3 + ["k2"] * 3 + ["k4"] * 3)))
                   + "\\node[small,anchor=east] at (-.6,0){\\texttt{passwd}};\n" + "".join(f"\\node[lab,anchor=north] at ({.62 + i * 2.11:.2f},-.32){{{t}}};\n" for i, t in enumerate(("owner", "group", "all others"))))

# midterm 2018, question 1
S18, O18 = ["Emre", "John", "Simon", "Ahmed"], ["O1", "O2", "O3", "O4", "O5"]
G18 = [("Emre", {"O1": "r", "O3": "own"}), ("John", {"O2": "own", "O1": "r", "O4": "r"}), ("Simon", {"O2": "r,w", "O4": "x"}), ("Ahmed", {"O1": "own", "O4": "own", "O5": "own"})]
TEXT18 = ["Emre can read O1 and owns O3.", "John owns O2 and can read O1 and O4.", "Simon can read and write O2 and execute O4.", "Ahmed owns O1, O4 and O5."]


def m18(k):
    g = Grid(.98, .42, "\\footnotesize")
    for c, o in enumerate(O18):
        g.cell(0, c + 1.15, o, "c-soft", bold=True)
    for r, (s, row) in enumerate(G18):
        g.cell(r + 1, 0, s, "c-soft", bold=True, w=1.15)
        for c, o in enumerate(O18):
            v = row.get(o, "") if r <= k else ""
            g.cell(r + 1, c + 1.15, v, "c-nowbg" if v and r == k else None, bold=bool(v and r == k))
    return g.tex()


acl18 = {o: [(s, row[o]) for s, row in G18 if o in row] for o in O18}
assert acl18 == {"O1": [("Emre", "r"), ("John", "r"), ("Ahmed", "own")], "O2": [("John", "own"), ("Simon", "r,w")], "O3": [("Emre", "own")], "O4": [("John", "r"), ("Simon", "x"), ("Ahmed", "own")], "O5": [("Ahmed", "own")]}
OUT["01_m18"] = steps(2, [(f"{i + 1}. {t}", m18(i)) for i, t in enumerate(TEXT18)])
OUT["01_m18acl"] = steps(5, [(o, "\\begin{tabular}{@{}l@{\\enspace}l@{}}" + "\\\\".join(f"{s}: & {'owner' if v == 'own' else v}" for s, v in acl18[o]) + "\\end{tabular}", f"colback=k{i + 1}!45,colbacktitle=k{i + 1}") for i, o in enumerate(O18)])

# roles
ROLE = {"TA": ["rwx", "rx", ""], "Student": ["r", "r", ""]}
PEOPLE = {"Alice": (["TA", "Student"], ["", "", "w"]), "Bob": (["Student"], ["", "", ""])}
rights = {p: ["".join(ch for ch in "rwx" if any(ch in ROLE[q][f] for q in rs) or ch in own[f]) for f in range(3)] for p, (rs, own) in PEOPLE.items()}
assert rights == {"Alice": ["rwx", "rx", "w"], "Bob": ["r", "r", ""]}
OUT["01_rbac"] = steps(3, [
    ("1. Rights belong to \\emph{roles}", tab([["Role", "File 1", "File 2", "File 3"]] + [[r] + [say(v) for v in ROLE[r]] for r in ROLE], "@{}lccc@{}") + "\\capt{Written once by the administrator.}"),
    ("2. People get roles", P(man(0, "Alice") + man(0, "Bob", -1.25) + "\\node[tag=c-extra] (t) at (3.2,.1){TA};\\node[tag=c-extra] (s) at (3.2,-1.15){Student};\\draw[msg] (.5,.1)--(t.west);\\draw[msg] (.5,-.1)--(s.north west);\\draw[msg] (.5,-1.2)--(s.west);\n",
                              "Alice has two roles. Alice can also write File 3: a right of Alice alone.")),
    ("3. A person has the \\textbf{union}", tab([["Person", "File 1", "File 2", "File 3"]] + [[f"{p}"] + [say(v) for v in rights[p]] for p in PEOPLE], "@{}lccc@{}") + "\\capt{Union = everything that at least one role allows. In the role Student only, Alice can just read File 1.}"),
])
N = {"chair": ("Department\\\\Chair", 6.9, 0), "am": ("Administrative\\\\Manager", 1.6, -1.15), "lm": ("Lab\\\\Manager", 4.5, -1.15), "sa": ("System\\\\Administrator", 6.7, -1.15), "uta": ("Undergraduate\\\\TA", 11.3, -1.15), "gta": ("Graduate\\\\TA", 13.7, -1.15),
     "ac": ("Accountant", .5, -2.3), "se": ("Secretary", 2.6, -2.3), "lt": ("Lab\\\\Technician", 4.5, -2.3), "ba": ("Backup\\\\Agent", 6.7, -2.3), "us": ("Undergraduate\\\\Student", 11.3, -2.3), "gs": ("Graduate\\\\Student", 13.7, -2.3),
     "ap": ("Administrative\\\\Personnel", 1.6, -3.45), "tp": ("Technical\\\\Personnel", 5.6, -3.45), "fa": ("Faculty", 9.0, -3.45), "st": ("Student", 12.5, -3.45), "me": ("Department\\\\Member", 6.9, -4.5)}
EDG = "chair-am chair-lm chair-sa chair-fa chair-uta chair-gta am-ac am-se lm-lt sa-ba uta-us gta-gs ac-ap se-ap lt-tp ba-tp us-st gs-st ap-me tp-me fa-me st-me".split()
ME = {"fa", "lm"}
OUT["01_hier"] = pic("".join(f"\\node[draw={'c-now' if k in ME else 'c-extra!70'},fill={'c-nowbg' if k in ME else 'c-extra!8'},line width={1.2 if k in ME else .6}pt,rounded corners=.8mm,font=\\scriptsize,align=center,inner sep=1.2mm,minimum width=1.7cm]({k}) at ({x},{y}){{{t}}};\n" for k, (t, x, y) in N.items())
                     + "\\begin{scope}[on background layer]\n" + "".join(f"\\draw[draw=c-mute!70,line width=.6pt] ({e.split('-')[0]}.south)--({e.split('-')[1]}.north);\n" for e in EDG) + "\\end{scope}\n")

# Bell-LaPadula
LEV = [("0", "Unclassified"), ("1", "Confidential"), ("2", "Secret"), ("3", "Top secret")]


def blp(kind):
    shelves, arrows = [], []
    for i, (n, t) in enumerate(LEV):
        y = i * .92
        ok = i <= 2 if kind == "read" else i >= 2
        shelves.append(f"\\draw[draw=c-line,fill={'c-goodbg!45' if ok else 'c-badbg!55'},rounded corners=.6mm] (0,{y - .4:.2f}) rectangle (7.2,{y + .4:.2f});\n\\node[small,anchor=west] at (.1,{y:.2f}){{\\textbf{{{n}}}\\enspace {t}}};\n\\pic[scale=.8] at (6.5,{y:.2f}){{doc}};\n")
        a, b = f"(6.15,{y:.2f})", f"(4.1,{1.84 + (i - 2) * .12:.2f})"
        if kind == "write":
            a, b = b, a
        arrows.append(f"\\draw[{'msgok' if ok else 'msgbad,dashed'}] {a}--{b};\n")
    return pic("".join(shelves + arrows) + "\\pic[scale=.95] at (3.65,1.84){person};\n")


OUT["01_blp"] = steps(2, [
    ("Reading: the information goes to the person", blp("read") + "\\capt{\\textbf{No read-up.} Read if level of the person $\\geq$ level of the document.}"),
    ("Writing: the information goes into the document", blp("write") + "\\capt{\\textbf{No write-down.} Write if level of the person $\\leq$ level of the document.}"),
])
OUT["01_trojan"] = steps(3, [
    ("1. A trick program", P(man(0, "3") + "\\pic at (1.5,.0){bug};\\node[small,anchor=west] at (1.9,0){a ``useful'' game};\n", "A person with level 3 starts a Trojan horse. The program now has level 3.")),
    ("2. It reads a secret: allowed", P("\\pic at (0,0){doc};\\node[who,anchor=north] at (0,-.42){level 3};\\draw[msgok] (.5,0)--(1.6,0);\\pic at (2.1,0){bug};\n", "$3\\geq3$.")),
    ("3. It wants to put it into a public file", P("\\pic at (0,0){bug};\\draw[msgbad,dashed] (.5,0)--(1.75,0);\\draw[c-bad,line width=1.4pt] (1.0,-.2)--(1.3,.2)(1.0,.2)--(1.3,-.2);\\pic at (2.2,0){doc};\\node[who,anchor=north] at (2.2,-.42){level 0};\n", "$3\\leq0$ is false: \\good{stopped by no write-down}.")),
])
DOCS = [("Salary", 2), ("Performance", 3), ("Test results", 3), ("Contractors", 4), ("Losses", 2)]
rd, wr = [3 >= v for _, v in DOCS], [3 <= v for _, v in DOCS]
assert rd == [True, True, True, False, True] and wr == [False, True, True, True, False]
yn = lambda b: "\\good{yes}" if b else "\\bad{no}"
OUT["01_brown"] = steps(5, [(f"{i}. {n}: level {v}", f"read:\\enspace $3\\geq{v}$\\enspace {yn(r)}\\\\[1.2mm]write:\\enspace $3\\leq{v}$\\enspace {yn(w)}") for i, ((n, v), r, w) in enumerate(zip(DOCS, rd, wr), 1)])
OUT["01_browntab"] = tab([["Document"] + [n for n, _ in DOCS], ["Level"] + [str(v) for _, v in DOCS], ["Can read"] + [yn(r) for r in rd], ["Can write"] + [yn(w) for w in wr]], "lccccc", size="\\small")


# ------------------------------------------------------------------ cryptography in one look
def flow(numbers):
    n = lambda x, y, t: f"\\node[circle,fill=c-name,text=white,font=\\scriptsize\\bfseries,inner sep=1.1pt] at ({x},{y}){{{t}}};\n" if numbers else ""
    k = "Caesar" if numbers else ""
    return pic("\\node[tag=c-head](p) at (0,0){" + ("DOG" if numbers else "meet me") + "};\\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.5cm,minimum height=.9cm,font=\\small\\bfseries](e) at (3.4,0){encrypt};\\node[tag=c-bad](c) at (7.0,0){" + ("GRJ" if numbers else "PHHW PH") + "};\n"
               "\\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.5cm,minimum height=.9cm,font=\\small\\bfseries](d) at (10.6,0){decrypt};\\node[tag=c-head](q) at (14.0,0){" + ("DOG" if numbers else "meet me") + "};\n"
               "\\draw[msg] (p)--(e);\\draw[msg] (e)--(c);\\draw[msg] (c)--(d);\\draw[msg] (d)--(q);\n"
               "\\pic at (3.4,1.35){key};\\draw[msg] (3.4,1.1)--(e.north);\\pic at (10.6,1.35){key};\\draw[msg] (10.6,1.1)--(d.north);\n"
               + ("\\node[small,anchor=west] at (3.85,1.35){$3$};\\node[small,anchor=west] at (11.05,1.35){$-3$};\\draw[labar,<->,>={Stealth[length=1.6mm]}] (4.4,1.35)--(10.0,1.35);\n" + n(0, .52, 1) + n(7.0, .52, 2) + n(2.85, 1.35, 3) + n(10.05, 1.72, 4) + n(7.2, 1.35, 5) + n(3.4, -.68, 6) + n(10.6, -.68, 7)
                  if numbers else "\\node[lab,anchor=north] at (0,-.45){plaintext:\\\\the original message};\\node[lab,anchor=north] at (3.4,-.5){enciphering};\\node[lab,anchor=north] at (7.0,-.45){ciphertext:\\\\the coded message};\\node[lab,anchor=north] at (10.6,-.5){deciphering};\\node[lab,anchor=north] at (14.0,-.45){plaintext again};\n"))


OUT["01_crypt"] = flow(False)
OUT["01_seven"] = flow(True)
OUT["01_ology"] = pic("\\draw[draw=c-head,fill=c-soft,rounded corners=1mm] (0,0) rectangle (16.4,1.55);\\node[small,anchor=north] at (8.2,1.5){\\textbf{Cryptology} = both together};\n"
                      "\\node[draw=c-good,fill=c-goodbg,rounded corners=.8mm,minimum width=7.6cm,minimum height=.75cm,font=\\footnotesize] at (4.1,.55){\\textbf{Cryptography}: make ciphers (a \\emph{cipher} is one scheme)};\n"
                      "\\node[draw=c-bad,fill=c-badbg,rounded corners=.8mm,minimum width=7.6cm,minimum height=.75cm,font=\\footnotesize] at (12.3,.55){\\textbf{Cryptanalysis}: break ciphers without knowing the key};\n")
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
s = lambda c, k: AZ[(AZ.index(c) + k) % 26]
assert (s("D", 3), s("R", -2), s("Z", 2), s("B", -2)) == ("G", "P", "B", "Z") and "".join(s(c, 3) for c in "DOG") == "GRJ" and "".join(s(c, 3) for c in "MEETME") == "PHHWPH"


def strip():
    g = Grid(.6, .5, "\\footnotesize\\ttfamily")
    for i, c in enumerate(AZ):
        g.cell(0, i, c, "c-readbg" if c in "DZ" else "c-nowbg" if c in "GB" else None, bold=c in "DGZB")
        g.text(.95, i, str(i), "c-mute", font="\\tiny")
    g.raw(f"\\draw[msg] ({3 * .6},.28) to[bend left=50] node[small,above]{{$+3$}} ({6 * .6},.28);\n\\draw[msg] ({25 * .6},.28) to[bend left=30] ({26 * .6 + .15},.55);\\draw[msg] (-.75,.55) to[bend left=30] node[small,above]{{$+2$}} ({1 * .6},.28);\\node[small,anchor=south] at ({25.6 * .6},.6){{$+2$}};\n")
    return g.tex()


OUT["01_strip"] = strip()
W = "MATHEMATICALLY"
REST = "GIVE EACH LETTER A NUMBER"
enc = lambda t, k: "".join(s(c, k) if c != " " else " " for c in t)
C1, C2 = enc(W, 5), enc(REST, 5)
assert enc(C1 + " " + C2, -5) == W + " " + REST and C1[0] == "R"


def shiftgrid(txt, k, back=False):
    """letter, number, + k, mod 26, letter"""
    g = Grid(.98, .5, "\\footnotesize")
    n = [AZ.index(c) for c in txt]
    rows = [(list(txt), "\\ttfamily", "letter"), (n, "", "number"), ([v + k for v in n], "", f"${'+' if k > 0 else '-'}{abs(k)}$"), ([(v + k) % 26 for v in n], "", "mod 26"), ([AZ[(v + k) % 26] for v in n], "\\ttfamily", "letter")]
    for r, (row, f, t) in enumerate(rows):
        g.text(r, -.75, t, "c-mute", anchor="east")
        for i, v in enumerate(row):
            wrap = not 0 <= n[i] + k <= 25
            g.cell(r, i, f"${v}$" if isinstance(v, int) else v, "c-goodbg" if r == 4 else "c-nowbg" if wrap and r in (2, 3) else None, bold=r in (0, 4), font="\\footnotesize" + f)
    return g.tex()


OUT["01_e5"] = shiftgrid(W, 5)
OUT["01_e5back"] = shiftgrid(C1, -5)
OUT["01_e5text"] = f"\\texttt{{{C1} {C2}}}"
OUT["01_sym"] = steps(2, [
    ("Symmetric = shared key: one key for both", talk([("A", "Alice", "person"), ("B", "Bob", "person"), ], [("A", "B", "$C=E_K(M)$", "msg")], {"A": [("key $K$", "old")], "B": [("key $K$", "old")]}, gap=5.2) + "\\capt{Fast. Problem: how does $K$ come to Bob? (AES, DES)}"),
    ("Public key: two keys of Bob", talk([("A", "Alice", "person"), ("B", "Bob", "person")], [("A", "B", "$C=E_{P_B}(M)$", "msg")], {"A": [("$P_B$: public, for all", "good")], "B": [("$S_B$: private, only Bob", "bad")]}, gap=5.2) + "\\capt{$M=D_{S_B}(C)$. Slow, so mainly used to send a key. (RSA)}"),
])
sha = lambda t: hashlib.sha256(t.encode()).hexdigest().upper()
H1, H2, H3 = sha("pay 10"), sha("pay 11"), sha("the text of a whole book ...")
assert len({H1[:8], H2[:8], H3[:8]}) == 3
OUT["01_hash"] = pic("".join(f"\\node[tag=c-line,anchor=east] (m{i}) at (0,{-i * .72}){{{t}}};\\draw[msg] (.1,{-i * .72})--(1.0,{-i * .72});\\draw[msg] (2.6,{-i * .72})--(3.5,{-i * .72});\\node[tag=c-good,anchor=west] at (3.55,{-i * .72}){{\\texttt{{{h[:8]} {h[8:16]}\\dots}}}};\n" for i, (t, h) in enumerate((("pay 10", H1), ("pay 11", H2), ("the text of a whole book ...", H3))))
                     + "\\node[draw=c-now,fill=c-nowbg,rounded corners=.8mm,minimum width=1.5cm,minimum height=2.0cm,font=\\bfseries] at (1.8,-.72){$h$};\\node[lab,anchor=west] at (8.3,-.72){always 256 bits;\\\\one letter different:\\\\everything different};\n")
OUT["01_mac"] = steps(3, [
    ("1. Alice sends $M$ and its MAC", talk([("A", "Alice", "person"), ("B", "Bob", "person")], [("A", "B", "$M$, \\texttt{6B34339}", "msg")], {"A": [("$h(K\\,||\\,M)=$\\,\\texttt{6B34339}", "now")], "B": [("key $K$", "old")]}, gap=3.7)),
    ("2. Eve changes both", talk([("E", "Eve", "evil"), ("B", "Bob", "person")], [("E", "B", "$M'$, \\texttt{4C66809}", "msgbad")], {"E": [("does not know $K$", "bad")], "B": [("key $K$", "old")]}, gap=3.7)),
    ("3. Bob computes it again", talk([("B", "Bob", "person")], [], {"B": [("$h(K\\,||\\,M')=$\\,\\texttt{87F9024}", "now")]}, gap=3.7) + "\\capt{\\texttt{87F9024} $\\neq$ \\texttt{4C66809}: \\good{attack found}.}"),
])

# ------------------------------------------------------------------ passwords, social engineering, buffer overflow
cnt = lambda a, n: f"{a ** n:,}".replace(",", "\\,")


def span(sec):
    for lim, div, name in ((1, .001, "milliseconds"), (60, 1, "seconds"), (3600, 60, "minutes"), (86400, 3600, "hours"), (86400 * 365, 86400, "days"), (1e30, 86400 * 365, "years")):
        if sec < lim:
            v = sec / div
            t = f"{v:.0f}" if v >= 10 or abs(v - round(v)) < .05 else f"{v:.1f}"
            return f"{t} {name[:-1] if t == '1' else name}"


assert (10 ** 6, 26 ** 6, 52 ** 6, 32 ** 6, 94 ** 6, 128 ** 6) == (1000000, 308915776, 19770609664, 1073741824, 689869781056, 4398046511104)
assert [94 ** n for n in (5, 7, 8, 9)] == [7339040224, 64847759419264, 6095689385410816, 572994802228616704]
OUT["01_pwsix"] = tab([["6 symbols from", "Number of passwords", "Time"]] + [[t, f"${a}^6={cnt(a, 6)}$", span(a ** 6 / 1e9)] for a, t in ((10, "digits"), (26, "small letters"), (32, "special signs"), (52, "small + capital"), (94, "\\textbf{all}: $52{+}10{+}32$"))], "lll")
OUT["01_pwlen"] = tab([["Length", "94 symbols", "Time"]] + [[str(n), f"$94^{n}={cnt(94, n)}$", ("\\good{" if n > 7 else "") + span(94 ** n / 1e9) + ("}" if n > 7 else "")] for n in range(5, 10)], "cll")
OUT["01_pwgood"] = steps(4, [
    ("\\texttt{Seattle1}", "8 symbols, 3 kinds, but a \\textbf{city} and one digit. \\bad{Weak}: in every word list."),
    ("\\texttt{M1ke03}", "A \\textbf{name}, and only 6 symbols. \\bad{Weak}."),
    ("\\texttt{P@\\$\\$w0rd}", "All 4 kinds, but it is ``password'' with \\textbf{known tricks} (a$\\to$@, s$\\to$\\$). \\bad{Weak}."),
    ("\\texttt{TD2k5secV}", "9 symbols, 3 kinds, \\textbf{no word} inside. \\good{Best of the four}."),
])
OUT["01_social"] = steps(3, [
    ("Pretexting: tell a story", P(man(0, "Eve", 0, "evil") + man(4.2, "helpdesk") + "\\draw[msgbad] (.55,.2)--node[small,above,align=center]{``I am Alice. I forgot\\\\my password.''}(3.65,.2);\\draw[msg] (3.65,-.1)--node[small,below]{a new password}(.55,-.1);\n",
                                   "Eve knows a few facts about Alice and answers all questions of the helpdesk.")),
    ("Baiting: leave a gift", P("\\node[draw=c-bad,fill=c-badbg,rounded corners=.4mm,minimum width=.8cm,minimum height=.35cm,font=\\scriptsize](u) at (0,-.1){game};\\draw[ic,draw=c-bad,fill=white] (.4,-.2) rectangle (.62,0);\\node[small,anchor=north] at (.05,-.4){USB drive in the car park};\\draw[msgbad] (.9,-.05)--(1.6,-.05);" + man(2.1) + "\\draw[msgbad] (2.6,-.05)--(3.4,-.05);\\pic at (4.0,0){pc=c-bad};\\path (0,.75);\n",
                                "Somebody finds it, takes it to work and plugs it in. The malware is inside.")),
    ("Quid pro quo", P(man(0, "Bob", 0, "evil") + man(4.2, "Alice") + "\\draw[msg] (.55,.2)--node[small,above]{help with the PC}(3.65,.2);\\draw[msgbad] (3.65,-.1)--node[small,below]{password}(.55,-.1);\n",
                                                "``Something for something''. The free help comes first. Then Alice wants to give something back.")),
])
TXT = "14 characters"
BUF = list(TXT) + ["\\textbackslash 0"]
assert len(BUF) == 14 and BUF[10:] == ["e", "r", "s", "\\textbackslash 0"]
over = int.from_bytes(b"ers\0", "little")
assert over == 0x00737265 == 7565925


def memory(full):
    g = Grid(.86, .56, "\\small\\ttfamily")
    for i in range(14):
        v = ("\\textvisiblespace" if BUF[i] == " " else BUF[i]) if full else ("0" if i > 10 else "5" if i == 10 else "")
        g.cell(0, i, v, ("k4" if i < 10 else "c-badbg" if full else "k1"), "c-bad" if full and i > 9 else None, bold=full and i > 9)
        g.text(.85, i, str(i) if i < 10 else "", "c-mute", font="\\tiny")
    g.raw("\\node[lab,anchor=south] at (3.87,.32){\\texttt{char buf[10];}\\enspace room for 10 letters};\\node[lab,anchor=south] at (9.89,.32){\\texttt{int x;}};\n")
    g.raw("\\node[small,anchor=west] at (11.8,0){" + ("\\bad{x is destroyed}" if full else "$x=5$") + "};\\path (14.6,0);\n")
    return g.tex()


OUT["01_bof"] = "{\\small\\textbf{Before:}}\\\\[.5mm]" + memory(False) + "\\\\[1.5mm]{\\small\\textbf{After} \\texttt{strcpy(buf, \"14 characters\");} (13 letters and the end sign \\texttt{\\textbackslash 0} = 14 bytes)}\\\\[.5mm]" + memory(True)
OUT["01_x"] = f"${over:,}$".replace(",", "\\,")

OUT["01_card"] = pic("\\foreach\\x/\\t/\\f in{0/C/k1,1.5/I/k2,3.0/A/k5}{\\node[circle,draw=c-head,fill=\\f,line width=.9pt,minimum size=1.15cm,font=\\Large\\bfseries] at (\\x,0){\\t};}\n"
                     "\\pic at (0,.98){lock};\\pic at (1.5,.98){cert};\\pic at (3.0,.98){clock};\\pic[scale=1.25] at (5.2,.2){evil};\\draw[msgbad] (4.6,.2)--(3.8,.2);\n")
