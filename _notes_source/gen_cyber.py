"""Pictures of topic 16 (cybercrimes: articles 243, 244, 245, 245/A of the Turkish Penal Code, evidence, personal data)."""
from fractions import Fraction as Fr

from figs import pic, steps, talk

OUT = {}


def P(body, words="", opts=""):
    return pic(body, opts) + (f"\\capt{{{words}}}" if words else "")


BREAK = "\\draw[c-bad,line width=1.3pt] ({0}-.3,-.35)--({0}+.3,.35) ({0}-.3,.35)--({0}+.3,-.35);\n"

# ------------------------------------------------------------------ two categories, four articles
OUT["16_two"] = steps(2, [
    ("1. The computer system is the target", P("\\pic at (0,0){evil};\\draw[msgbad] (.6,0)--(2.4,0);\\pic at (3.0,0){server=c-bad};\n",
                                               "Enter a system, stop it, change or delete data, misuse cards, make tools for it.\\\\\\textbf{Articles 243, 244, 245, 245/A}")),
    ("2. An old crime with a digital tool", P("\\pic at (0,0){evil};\\draw[msgbad] (.6,0)--(1.5,0);\\pic at (2.0,0){pc=c-dim};\\draw[msgbad] (2.5,0)--(3.4,0);\\pic at (4.0,0){person};\n",
                                              "Fraud, threat, blackmail, insult, spreading private data. The computer is only the way.\\\\\\textbf{Other articles, for example fraud}")),
])
OUT["16_four"] = steps(4, [
    ("\\textbf{243}: go in", P("\\pic at (0,0){evil};\\draw[msgbad] (.5,0)--(1.2,0);\\pic at (1.65,0){unlock};\\pic at (2.5,0){server};\n", "Enter a system without permission, or stay inside.")),
    ("\\textbf{244}: break", P("\\pic at (0,0){server=c-bad};" + BREAK.format("0") + "\\pic at (1.3,0){db=c-bad};" + BREAK.format("1.3"), "Stop a system. Delete, change, lock or move data.")),
    ("\\textbf{245}: cards", P("\\pic[scale=1.15] at (0,0){card=c-bad};\\pic at (1.3,0){evil};\n", "Use the bank card of another person, or a false card.")),
    ("\\textbf{245/A}: tools", P("\\pic at (0,0){bug};\\pic at (.85,0){key=c-bad};\\node[tag=c-bad,anchor=west] at (1.4,0){for sale};\n", "Make, sell, buy or keep tools for these crimes.")),
])

# ------------------------------------------------------------------ the penalties (years in prison), one bar for each act
H = Fr(1, 2)
PEN = [   # article, act, from, to, fine
    ("243", "enter a system or stay in it", 0, 1, "or only a fine"),
    ("", "\\dots{} and data is lost or changed", H, 2, ""),
    ("", "listen to data transfers from outside", 1, 3, ""),
    ("244", "stop or disturb a system", 1, 5, ""),
    ("", "delete, change, lock or move data", H, 3, ""),
    ("", "\\dots{} and get a profit from it", 2, 6, "up to 5\\,000 days"),
    ("245", "use the card of another person", 3, 6, "up to 5\\,000 days"),
    ("", "make, sell or buy false cards", 3, 7, "up to 10\\,000 days"),
    ("", "use a false card", 4, 8, "up to 5\\,000 days"),
    ("245/A", "make, sell, buy or keep tools", 1, 3, "up to 5\\,000 days"),
]


def span(a, b):
    if a == 0:
        return "up to 1 year"
    return f"6 months to {b} years" if a == H else f"{a} to {b} years"


def bars():
    """one bar from the lowest to the highest penalty; the fine stands in its own column"""
    unit, dy, top, col = .78, .5, .42, 8.75
    out, y, ys = [], 0.0, []
    for i, r in enumerate(PEN):
        if i:
            y -= dy + (.24 if r[0] else 0)
        ys.append(y)
    for k in range(9):
        out.append(f"\\draw[draw=c-line,line width=.4pt] ({k * unit:.2f},{top})--({k * unit:.2f},{ys[-1] - .3:.2f});\n\\node[tiny,anchor=south,text=c-mute] at ({k * unit:.2f},{top}){{{k}}};\n")
    out.append(f"\\node[tiny,anchor=south,text=c-mute] at ({4 * unit:.2f},{top + .32}){{years in prison}};\n\\node[tiny,anchor=south west,text=c-mute] at ({col},{top}){{also a fine}};\n")
    for (art, act, a, b, fine), yy in zip(PEN, ys):
        if art:
            out.append(f"\\node[small,anchor=east,text=c-head] at (-6.05,{yy:.2f}){{\\textbf{{{art}}}}};\n")
        out.append(f"\\node[small,anchor=east] at (-.15,{yy:.2f}){{{act}}};\n"
                   f"\\fill[c-read,rounded corners=.7mm] ({float(a) * unit:.3f},{yy - .12:.2f}) rectangle ({b * unit:.3f},{yy + .12:.2f});\n"
                   f"\\node[small,anchor=west,fill=white,inner sep=1pt] at ({b * unit + .12:.2f},{yy:.2f}){{\\textbf{{{span(a, b)}}}}};\n")
        if fine:
            out.append(f"\\node[small,anchor=west,text=c-mute] at ({col},{yy:.2f}){{{fine}}};\n")
    return pic("".join(out))


OUT["16_bars"] = bars()
assert (1 * Fr(3, 2), 5 * Fr(3, 2)) == (Fr(3, 2), Fr(15, 2)) and (H * Fr(3, 2), 3 * Fr(3, 2)) == (Fr(3, 4), Fr(9, 2))

# ------------------------------------------------------------------ article 243
OUT["16_243"] = steps(4, [
    ("Enter without permission", P("\\pic at (0,0){evil};\\draw[msgbad] (.5,0)--(1.4,0);\\pic at (2.0,0){pc};\n", "An e-mail account, a cloud, a company database. Money is \\textbf{not} necessary: going in is enough.")),
    ("Stay inside", P("\\pic at (0,0){pc};\\node[tag=c-bad,anchor=west] at (.55,.05){permission is over};\n", "Somebody who may not be there any more, but does not leave.")),
    ("Data is lost because of it", P("\\pic at (0,0){evil};\\draw[msgbad] (.5,0)--(1.2,0);\\pic at (1.7,0){doc=c-bad};" + BREAK.format("1.7"), "A higher penalty: 6 months to 2 years.")),
    ("Listen from outside", P("\\pic at (0,0){pc};\\pic at (2.4,0){server};\\draw[msg] (.5,.12)--(1.95,.12);\\pic[scale=.8] at (1.2,-.42){evil};\n", "Watch the data transfer \\textbf{without entering} the system: 1 to 3 years.")),
])
OUT["16_perm"] = pic(r"""
\node[flow](a) at (0,0){Somebody uses\\a system};\node[draw=c-now,fill=c-nowbg,diamond,aspect=2.0,font=\footnotesize,inner sep=1pt,align=center](q) at (4.0,0){with\\permission?};
\draw[msg] (a)--(q);\node[tag=c-good,anchor=west,align=left](y) at (7.2,1.0){\textbf{no crime}: an employee at work, a password given by\\the family, a technician with a service contract};
\node[tag=c-bad,anchor=west,align=left](n) at (7.2,-1.0){\textbf{Article 243}};\draw[msgok] (q.north)|-node[tiny,above,pos=.75]{yes}(y);\draw[msgbad] (q.south)|-node[tiny,above,pos=.75]{no}(n);""")

# ------------------------------------------------------------------ article 244
OUT["16_244"] = steps(4, [
    ("Stop or disturb the system", P("\\pic at (0,0){evil};\\draw[msgbad] (.5,.15)--(1.3,.1);\\draw[msgbad] (.5,0)--(1.3,0);\\draw[msgbad] (.5,-.15)--(1.3,-.1);\\pic at (1.8,0){server=c-bad};" + BREAK.format("1.8"), "For example a denial-of-service attack: 1 to 5 years.")),
    ("Attack the data", P("\\pic at (0,0){db=c-bad};\\pic at (.95,0){lock=c-bad};\n", "Delete, change, make unreadable, put in, or send somewhere else: 6 months to 3 years.")),
    ("Bank or public institution: + half", P("\\pic at (0,0){bank=c-bad};\\node[tag=c-bad,anchor=west] at (.6,0){$\\times1.5$};\n", "1 to 5 years becomes \\textbf{1.5 to 7.5 years}. Also for credit institutions.")),
    ("With a profit", P("\\pic at (0,0){evil};\\node[tag=c-now,anchor=west] at (.5,0){money};\n", "2 to 6 years and a fine, if it is not already another crime.")),
])
OUT["16_employee"] = steps(3, [
    ("A former employee logs in with the old password", P("\\pic at (0,0){person};\\draw[msgbad] (.5,0)--(1.4,0);\\pic at (2.0,0){pc};\\node[small,anchor=west] at (2.5,0){reads mails};\n", "Only inside. Nothing is broken: \\textbf{Article 243}.")),
    ("\\dots{} and deletes the list of customers", P("\\pic at (0,0){person};\\draw[msgbad] (.5,0)--(1.4,0);\\pic at (2.0,0){db=c-bad};" + BREAK.format("2.0"), "Data is destroyed: \\textbf{Article 244}.")),
    ("\\dots{} or locks the company out", P("\\pic at (0,0){person};\\draw[msgbad] (.5,0)--(1.4,0);\\pic at (2.0,0){server=c-bad};\\pic at (2.75,0){lock=c-bad};\n", "The system does not work for its owner: \\textbf{Article 244}.")),
])

# ------------------------------------------------------------------ article 245, 245/A
OUT["16_245"] = steps(3, [
    ("1. A real card of another person", P("\\pic at (0,0){person};\\pic at (1.0,0){card};\\draw[msgbad] (1.5,0)--(2.2,0);\\pic at (2.7,0){evil};\n", "Used without consent to get a benefit, also \\emph{only the number} on the Internet: 3 to 6 years.")),
    ("2. Make or trade false cards", P("\\pic at (0,0){card=c-bad};\\pic at (.25,-.12){card=c-bad};\\pic at (.5,-.24){card=c-bad};\n", "Make, sell, hand over, buy or accept false cards that belong to real accounts: 3 to 7 years.")),
    ("3. Use a false card", P("\\pic at (0,0){evil};\\pic at (1.0,0){card=c-bad};\\draw[msgbad] (1.5,0)--(2.2,0);\\pic at (2.75,0){bank};\n", "The \\bad{highest} penalty of all: 4 to 8 years.")),
])
OUT["16_tools"] = steps(2, [
    ("\\bad{Crime}: made for cybercrime", P("\\node[tag=c-bad] at (0,0){malware kit};\\node[tag=c-bad] at (2.45,0){phishing page};\\node[tag=c-bad] at (5.3,0){list of passwords};\n",
                                             "Making, importing, sending, storing, selling, buying or \\textbf{only having} it is enough.")),
    ("\\good{Allowed}: a test with a contract", P("\\pic at (0,0){person};\\pic at (1.1,0){cert};\\draw[msgok] (1.6,0)--(2.5,0);\\pic at (3.1,0){server=c-good};\n",
                                                   "The same tool, but another \\textbf{purpose} and a written \\textbf{permission}: a penetration test.")),
])

# ------------------------------------------------------------------ evidence
OUT["16_ip"] = steps(4, [
    ("Shared Wi-Fi", P("\\pic at (0,0){ap};\\pic at (-1.0,-.0){pc};\\pic at (1.0,0){pc};\\pic at (1.9,0){phone};\n", "Many devices, one IP address.")),
    ("Shared computer", P("\\pic at (0,0){pc};\\pic at (1.0,0){person};\\pic at (1.7,0){person};\n", "Several people use it.")),
    ("Stolen password", P("\\pic at (0,0){evil};\\pic at (.95,.1){key=c-bad};\n", "Somebody else logged in.")),
    ("Remote control, malware, VPN", P("\\pic at (0,0){evil};\\draw[msgbad] (.5,0)--(1.4,0);\\pic at (2.0,0){pc=c-bad};\n", "The computer worked for another person.")),
])
OUT["16_first"] = steps(4, [
    ("1. Do not touch", P("\\pic at (0,0){pc=c-bad};\\node[tag=c-bad,anchor=west] at (.55,.05){no restart, no format};\n", "Every change can destroy evidence.")),
    ("2. Save the traces", P("\\pic at (0,0){db=c-good};\\node[tag=c-good,anchor=west] at (.45,0){logs, e-mail headers};\n", "Logs of server and firewall, accounts, backups.")),
    ("3. Separate the system", P("\\pic at (0,0){pc=c-bad};\\draw[wire,dashed] (.5,0)--(1.7,0);\\pic at (2.2,0){pc=c-good};\\draw[c-bad,line width=1.2pt] (.95,-.2)--(1.25,.2);\n", "So the damage does not grow.")),
    ("4. Tell the right people", P("\\pic at (0,0){bank};\\pic at (1.0,0){person};\\pic at (1.9,0){mail};\n", "Prosecutor, bank (block the card), lawyer, and the persons whose data is gone.")),
])
OUT["16_kvkk"] = pic(r"""
\pic at (0,0){evil};\node[who,text=c-bad,anchor=north] at (0,-.42){attacker};\draw[msgbad] (4.0,.0)--node[small,above]{personal data}(.7,.0);
\pic at (4.7,0){db};\node[who,anchor=north] at (4.7,-.42){company\\(data controller)};
\draw[msg] (5.3,.15)--(10.2,.75);\draw[msg] (5.3,-.15)--(10.2,-.75);\node[small,anchor=west] at (6.6,0){must tell both, as soon as possible};
\pic at (10.8,.8){person};\node[small,anchor=west] at (11.25,.8){the persons in the data};\pic at (10.8,-.75){bank};\node[small,anchor=west] at (11.35,-.75){Personal Data Protection Board};
\node[tag=c-bad,anchor=north] at (0,-.95){TCK 135--140};\node[tag=c-now,anchor=north] at (4.7,-1.35){Law 6698, Art. 12(5)};""")

# ------------------------------------------------------------------ which article?
OUT["16_decide"] = pic(r"""
\tikzset{ask/.style={draw=c-now,fill=c-nowbg,rounded corners=.8mm,font=\footnotesize,align=center,inner sep=1.6mm,text width=2.35cm,minimum height=1.35cm},yes/.style={tag=c-good,minimum width=2.2cm}}
\node[ask](a) at (0,0){Is it only a \textbf{tool}?};\node[ask](b) at (3.55,0){Is it about a \textbf{bank card}?};\node[ask](c) at (7.1,0){\textbf{Data or system} damaged or changed?};\node[ask](d) at (10.65,0){\textbf{Inside} without permission?};\node[ask](e) at (14.2,0){A person was \textbf{cheated}?};
\foreach \u/\v in {a/b,b/c,c/d,d/e}{\draw[msgold] (\u)--node[tiny,above]{no}(\v);}
\foreach \u/\t in {a/245\slash A,b/245,c/244,d/243,e/fraud}{\node[yes](\u z) at ([yshift=-1.55cm]\u){\textbf{\t}};\draw[msgok] (\u)--node[tiny,right=.8mm]{yes}(\u z);}""")
CASES = [
    ("Somebody guesses the password of a friend's e-mail account and reads the mails.", "243", "inside without permission, nothing changed"),
    ("An attacker encrypts all files of a hospital and wants money (ransomware).", "244", "data made inaccessible; a public hospital: + half"),
    ("A web shop is flooded with packets and is down for a day (DDoS).", "244", "a system is stopped"),
    ("With a stolen card number somebody orders a phone.", "245", "card of another person, 3 to 6 years"),
    ("A machine at the bank copies cards, and the copies are sold.", "245", "making and selling false cards, 3 to 7 years"),
    ("A student sells a program that steals passwords.", "245/A", "a tool made for cybercrime"),
    ("Somebody records the Wi-Fi traffic of a company from the street.", "243", "listening without entering, 1 to 3 years"),
    ("A tester attacks a server. The owner signed a contract for this test.", "none", "with permission"),
    ("A false ``bank'' page asks for the password, then the account is emptied.", "several", "fraud, and also 243, 245 and personal data"),
]
_col = lambda a: f"\\good{{{a}}}" if a == "none" else f"\\now{{{a}}}"
OUT["16_cases"] = ("{\\footnotesize\\renewcommand{\\arraystretch}{1.3}\\begin{tabularx}{\\linewidth}{@{}rLll@{}}\\toprule\n & \\textbf{What happened} & \\textbf{Article} & \\textbf{Because}\\\\\\midrule\n"
                   + "".join(f"{i} & {c} & {_col(a)} & {w}\\\\\n" for i, (c, a, w) in enumerate(CASES, 1)) + "\\bottomrule\\end{tabularx}}")

# ------------------------------------------------------------------ card
OUT["16_card"] = pic("".join(f"\\node[draw=c-head,fill={f},rounded corners=.8mm,minimum width=1.7cm,minimum height=.62cm,font=\\small\\bfseries] at ({i * 2.0:.1f},0){{{t}}};\n" for i, (t, f) in enumerate((("243", "k1"), ("244", "k4"), ("245", "k5"), ("245/A", "k3"))))
                     + "\\pic at (0,.95){unlock};\\pic at (2.0,.95){server=c-bad};\\draw[c-bad,line width=1.3pt] (1.7,.6)--(2.3,1.3);\\pic at (4.0,.95){card=c-bad};\\pic at (6.0,.95){bug};\n")
