"""Pictures of topic 10 (Network Security 2: DNS, wireless networks, firewalls, tunnels, intrusion detection)."""
from figs import ladder, pic, steps, tab, talk
from gen_net1 import APP, FRM, IPC, TCP, blocks, host

OUT = {}
Y, D = ("Y", "you", "pc"), ("D", "DNS server", "server")

# ------------------------------------------------------------------ names and numbers
OUT["10_idea"] = steps(3, [
    ("1. You type a name", pic("\\pic at (0,0){pc};\\node[tag=c-now,anchor=west] at (.7,.05){http://\\textbf{www.example.com}};\n") + "\\capt{People remember names.}"),
    ("2. DNS gives the number", talk([Y, D], [("Y", "D", "www.example.com?", "msg"), ("D", "Y", "\\textbf{208.77.188.166}", "msgok")], gap=4.0)),
    ("3. Now the computer can connect", pic("\\pic at (0,0){pc};\\draw[msgok] (.5,0)--node[small,above]{to 208.77.188.166}(3.6,0);\\pic at (4.1,0){server};\n") + "\\capt{IP packets need an IP address.}"),
])
OUT["10_tree"] = pic(
    "\\node[who] (r) at (7.0,0){root \\normalfont(empty name)};\n"
    + "".join(f"\\node[tag={c}] ({k}) at ({x},{y}){{{t}}};\n" for k, x, y, t, c in (
        ("com", 3.4, -1.0, "\\textbf{com}", "c-now"), ("edu", 9.4, -1.0, "\\textbf{edu}", "c-now"), ("cc", 13.6, -1.0, "de, it, au, pt \\dots{}", "c-now"),
        ("ex", .7, -2.2, "example.com", "c-read"), ("go", 3.4, -2.2, "google.com\\\\\\scriptsize 66.249.91.104", "c-read"), ("mi", 6.2, -2.2, "microsoft.com\\\\\\scriptsize 207.46.232.182", "c-read"),
        ("st", 9.1, -2.2, "stanford.edu\\\\\\scriptsize 171.67.216.18", "c-read"), ("br", 12.0, -2.2, "brown.edu\\\\\\scriptsize 128.148.128.180", "c-read"),
        ("ww", .7, -3.4, "www.example.com\\\\\\scriptsize 208.77.188.166", "c-good"), ("cs", 12.0, -3.4, "cs.brown.edu\\\\\\scriptsize 128.148.32.110", "c-good")))
    + "".join(f"\\draw[ge] ({a})--({b});\n" for a, b in (("r", "com"), ("r", "edu"), ("r", "cc"), ("com", "ex"), ("com", "go"), ("com", "mi"), ("edu", "st"), ("edu", "br"), ("ex", "ww"), ("br", "cs")))
    + "\\node[lab,anchor=west] at (14.3,-1.75){};\\node[small,text=c-now,anchor=east] at (2.4,-1.0){\\textbf{TLD}};\n")
OUT["10_read"] = pic(
    "\\node[font=\\large\\bfseries,inner sep=0pt] at (0,0){www\\,.\\,example\\,.\\,com};\n"
    "\\node[small,text=c-now] (a) at (3.4,-.75){1. top-level domain (TLD)};\\draw[labar,draw=c-now] (a)--(1.65,-.2);\n"
    "\\node[small,text=c-read] (b) at (0,-.95){2. subdomain of com};\\draw[labar,draw=c-read] (b)--(.1,-.2);\n"
    "\\node[small,text=c-good] (c) at (-3.6,-.75){3. subdomain of example.com};\\draw[labar,draw=c-good] (c)--(-1.75,-.2);\n")


# ------------------------------------------------------------------ resolution
def dns(arrows, hot, note=""):
    P = {"C": (0, 0), "L": (2.15, 0), "R": (4.35, 1.0), "T": (4.35, 0), "E": (4.35, -1.0)}
    N = {"C": "client", "L": "ISP server", "R": "root", "T": "com", "E": "example.com"}
    out = []
    for k, (x, y) in P.items():
        col = "c-head" if k in hot else "c-dim"
        out.append(f"\\pic[scale=.85] at ({x},{y}){{{'pc' if k == 'C' else 'server'}={col}}};\n")
        out.append(f"\\node[tiny,text={col}] at ({x},{y - .47}){{{N[k]}}};\n" if k in "CL" else f"\\node[tiny,text={col},anchor=west] at ({x + .36},{y}){{{N[k]}}};\n")
    for a, b, t, sty, dy in arrows:
        (xa, ya), (xb, yb) = P[a], P[b]
        s = .42 if xb > xa else -.42
        ya += .30 if a in "CL" and b in "CL" else 0
        yb += .30 if a in "CL" and b in "CL" else 0
        out.append(f"\\draw[{sty}] ({xa + s:.2f},{ya + dy:.2f})--({xb - s:.2f},{yb + dy:.2f});\n")
    return pic("".join(out) + note + "\\path (-.45,-1.6) rectangle (6.2,1.45);\n")


Q = "www.example.com?"
OUT["10_resolve"] = steps(3, [
    ("1. The client asks its ISP server", dns([("C", "L", "", "msg", 0)], "CL") + f"\\capt{{``{Q}'' The answer is not in the cache.}}"),
    ("2. The ISP server asks the root", dns([("L", "R", "", "msg", .08), ("R", "L", "", "msgread", -.12)], "LR") + "\\capt{Answer: ``Try the \\textbf{com} name server.''}"),
    ("3. It asks com", dns([("L", "T", "", "msg", .10), ("T", "L", "", "msgread", -.12)], "LT") + "\\capt{Answer: ``Try the \\textbf{example.com} name server.''}"),
    ("4. It asks example.com", dns([("L", "E", "", "msg", .12), ("E", "L", "", "msgok", -.08)], "LE") + "\\capt{Answer: \\good{208.77.188.166}. This server is \\textbf{authoritative}: it is responsible for the name.}"),
    ("5. The client gets the answer", dns([("L", "C", "", "msgok", 0)], "CL") + "\\capt{\\good{208.77.188.166}}"),
    ("6. Both keep it in the \\textbf{cache}", dns([], "CL", "\\node[tag=c-good,font=\\scriptsize] at (1.1,.95){www.example.com $\\to$ 208.77.188.166};\\draw[wire] (.3,.68)--(.1,.42) (1.9,.68)--(2.1,.4);\n")
     + "\\capt{For a limited time (TTL). The next question is answered at once.}"),
])


def box(x, y, t, col="c-head", right=False):
    at = f"anchor=west] at ({x + .36},{y})" if right else f"anchor=north] at ({x},{y - .33})"
    return f"\\pic[scale=.85] at ({x},{y}){{server={col}}};\\node[tiny,text={col},{at}{{{t}}};\n"


OUT["10_recit"] = steps(2, [
    ("Recursive: ``Do it for me''", pic(box(2.3, 0, "server A") + box(4.6, 0, "server B") + box(6.9, 0, "server C") + "\\pic[scale=.85] at (0,0){pc};\\node[tiny] at (0,-.45){local machine};\n"
                                        + "".join(f"\\draw[msg] ({x + .42},.12)--node[tiny,above]{{{i + 1}}}({x + 1.88},.12);\\draw[msgok] ({x + 1.88},-.08)--node[tiny,below]{{{6 - i}}}({x + .42},-.08);\n" for i, x in enumerate((0, 2.3, 4.6))))
     + "\\capt{Every server asks the next one. The answer comes back the same way.}"),
    ("Iterative: ``Tell me whom to ask''", pic(box(6.1, .95, "root", right=True) + box(6.1, 0, "com", right=True) + box(6.1, -.95, "google.com", right=True) + box(2.6, 0, "local server") + "\\pic[scale=.85] at (0,0){pc};\\node[tiny] at (0,-.45){you};\n"
                                               + "\\draw[msg] (.42,.12)--(2.2,.12);\\draw[msgok] (2.2,-.08)--(.42,-.08);\n"
                                               + "".join(f"\\draw[msg] (3.05,{y0 + .06:.2f})--node[tiny,above,pos=.62]{{{i}}}(5.72,{y1 + .06:.2f});\\draw[msgread] (5.72,{y1 - .12:.2f})--(3.05,{y0 - .12:.2f});\n" for i, y0, y1 in ((1, .18, .95), (2, 0, 0), (3, -.18, -.95))))
     + "\\capt{The local server asks one after the other: 1 root, 2 com, 3 google.com.}"),
])
C1, NS, AN = ("C", "machine 1", "pc"), ("N", "local server", "server"), ("A", "authoritative server", "server")
E1 = [("cache: \\good{answer}", "good")]
OUT["10_cache"] = steps(2, [
    ("Step 1: the question", talk([C1, NS, AN], [("C", "N", "?", "msg"), ("N", "A", "?", "msg")], {"C": [("empty", "old")], "N": [("empty", "old")]}, gap=2.9, lift=0) + "\\capt{Nobody knows it.}"),
    ("Step 2: the answer", talk([C1, NS, AN], [("A", "N", "", "msgok"), ("N", "C", "", "msgok")], {"C": [("\\good{stored}", "good")], "N": [("\\good{stored}", "good")]}, gap=2.9, lift=0) + "\\capt{Everybody on the way stores it.}"),
    ("Step 3: machine 2 asks", talk([("C", "machine 2", "pc"), NS, ("A", "authoritative server", "server", "c-dim")], [("C", "N", "?", "msg"), ("N", "C", "", "msgok")], {"N": [("\\good{stored}", "good")]}, gap=2.9, lift=.25) + "\\capt{Answer from the cache.}"),
    ("Step 4: TTL is over", talk([C1, NS, ("A", "authoritative server", "server", "c-dim")], [], {"C": [("deleted", "old")], "N": [("deleted", "old")]}, gap=2.9) + "\\capt{TTL = time to live. The authoritative server chose it.}"),
])


# ------------------------------------------------------------------ attacks on DNS
def page(x, col, ip_):
    return (f"\\draw[draw={col},fill=white,line width=.8pt,rounded corners=.6mm] ({x - 1.75},-2.55) rectangle ({x + 1.75},-.95);\\fill[{col}!20] ({x - 1.73},-1.27) rectangle ({x + 1.73},-.97);\n"
            f"\\node[tiny] at ({x},-1.12){{http://www.example.com}};\\node[tiny,anchor=west] at ({x - 1.6},-1.55){{userID:}};\\draw[c-mute] ({x - .1},-1.66) rectangle ({x + 1.5},-1.44);\n"
            f"\\node[tiny,anchor=west] at ({x - 1.6},-1.95){{password:}};\\draw[c-mute] ({x - .1},-2.06) rectangle ({x + 1.5},-1.84);\\node[tiny,text={col}] at ({x},-2.35){{server {ip_}}};\n")


OUT["10_pharming"] = steps(2, [
    ("Normal DNS", pic("\\pic at (0,0){pc};\\draw[msg] (.5,0)--node[small,above]{www.example.com?}(3.4,0);\\pic at (3.9,0){server};\\node[tag=c-good,anchor=west] at (4.45,0){208.77.188.166};\n" + page(2.4, "c-good", "208.77.188.166")) + "\\capt{The real page.}"),
    ("Pharming", pic("\\pic at (0,0){pc};\\draw[msg] (.5,0)--node[small,above]{www.example.com?}(3.4,0);\\pic at (3.9,0){server=c-bad};\\node[tag=c-bad,anchor=west] at (4.45,0){74.208.31.63};\n" + page(2.4, "c-bad", "74.208.31.63")) + "\\capt{\\bad{The same name, the same look}, but the attacker's server. It gets the password.}"),
])
EV, IS, AU = ("E", "Eve", "evil"), ("I", "ISP DNS server", "server"), ("A", "name server\\\\of example.com", "server")
OUT["10_poison"] = steps(3, [
    ("a) Eve asks a question", talk([EV, IS, AU], [("E", "I", "example.com?", "msgbad"), ("I", "A", "ID = \\now{?}", "msg")], {"I": [("cache: empty", "old")]}, gap=2.6, lift=0, base=.62, ky=-1.15)
     + "\\capt{Not in the cache. So the ISP server asks the name server. Its question has a random number, the \\textbf{ID}.}"),
    ("b) Eve also sends the answer", talk([EV, IS, AU], [("E", "I", "false answers", "msgbad"), ("A", "I", "\\muted{too late}", "msgold")], {"I": [("example.com $\\to$ \\bad{192.0.0.17}", "bad")]}, gap=2.6, lift=0, base=.62, ky=-1.15)
     + "\\capt{Source address: the name server (a lie). Eve tries many IDs. One ID is right: \\bad{the false answer goes into the cache}.}"),
    ("c) A normal user asks", talk([("U", "user", "pc"), IS, ("F", "Eve's server\\\\192.0.0.17", "server", "c-bad")], [("U", "I", "example.com?", "msg"), ("I", "U", "192.0.0.17", "msgbad")], {"I": [("example.com $\\to$ \\bad{192.0.0.17}", "bad")]}, gap=2.6, lift=.5, base=.62, ky=-1.15)
     + "\\capt{All users of this ISP go to Eve's server, until the TTL is over. The real address is 192.0.0.16.}"),
])
OUT["10_forged"] = pic(
    blocks([("source: name server\\\\of example.com", 3.6, "c-badbg"), ("destination:\\\\ISP DNS server", 2.7, "white"), ("ID = 1, 2, 3, \\dots{}", 2.7, "c-nowbg"), ("``example.com is\\\\192.0.0.17''", 3.0, "c-badbg")], 0, 0, .9)
    + "\\node[lab] at (1.8,-.35){spoofed};\\node[lab] at (7.65,-.35){guessed};\\node[lab] at (10.5,-.35){the false address};\n")
OUT["10_dnssec"] = pic(
    "\\pic at (0,0){pc};\\node[who] at (0,-.62){client};\\node[tag=c-good] at (0,-1.15){knows the key of \\textbf{.com}};\n"
    + "".join(f"\\pic at ({x},0){{server}};\\node[who] at ({x},-.62){{{n}}};\n" for x, n in ((5.2, "book.example.com"), (9.8, "example.com"), (14.4, ".com")))
    + "\\node[tag=c-now] at (5.2,1.05){1.1.1.1\\\\+ my signature\\\\+ my key $K_1$};\\node[tag=c-read] at (9.8,1.05){``$K_1$ is right''\\\\+ my signature\\\\+ my key $K_2$};\\node[tag=c-good] at (14.4,1.05){``$K_2$ is right''\\\\+ my signature};\n"
    + "\\draw[msg] (12.95,1.05)--(11.2,1.05);\\draw[msg] (8.4,1.05)--(6.45,1.05);\\draw[msgok] (3.95,1.05)--(.55,.2);\\node[small,text=c-good] at (1.55,1.15){all three go to the client};\n"
    + "\\node[lab] at (12.1,.72){vouches for};\\node[lab] at (7.45,.72){vouches for};\n")


# ------------------------------------------------------------------ wireless
def waves(x, y, ang, col="c-now"):
    return "".join(f"\\draw[{col},line width=.8pt,shift={{({x},{y})}},rotate={ang}] (-35:{r}) arc (-35:35:{r});\n" for r in (.35, .5, .65))


OUT["10_wtypes"] = steps(2, [
    ("Infrastructure (the usual one)", pic(host(0, .75, "pc", "") + host(0, -.75, "phone", "client") + "\\pic at (2.6,0){ap};\\node[who] at (2.6,-.55){access point};\\draw[wire,line width=1.4pt] (3.0,-.05)--(4.6,-.05);\\node[tiny] at (3.8,.15){cable};\\pic at (5.1,-.05){switch};\\node[who] at (5.1,-.5){wired LAN};\\draw[wire] (5.6,-.05)--(6.4,-.05);\\pic at (7.1,-.05){cloud};\n"
                                                   + waves(.35, .55, -20) + waves(.2, -.6, 20)) + "\\capt{All radio traffic goes over the access point.}"),
    ("Peer-to-peer (ad hoc)", pic("\\pic at (0,.75){pc};\\pic at (3.2,.75){pc};\\pic at (0,-.75){pc};\\pic at (3.2,-.75){phone};\n" + "".join(f"\\draw[msg,dashed,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {a}--{b};\n" for a, b in (("(.5,.75)", "(2.7,.75)"), ("(.5,-.75)", "(2.85,-.75)"), ("(0,.35)", "(0,-.28)"), ("(3.2,.35)", "(3.2,-.35)"), ("(.45,.5)", "(2.85,-.5)")))) + "\\capt{The machines talk directly.}"),
])
OUT["10_reframe"] = pic(blocks([("802.11", 1.3, k := "k6"), ("IP", .8, IPC), ("TCP", .9, TCP), ("data", 1.4, APP)], 0, 0) + "\\draw[msg] (4.6,.28)--(5.5,.28);\\pic at (6.1,.28){ap};\\draw[msg] (6.7,.28)--(7.6,.28);\n"
                        + blocks([("Ethernet", 1.5, FRM), ("IP", .8, IPC), ("TCP", .9, TCP), ("data", 1.4, APP), ("CRC", .8, FRM)], 7.8, 0) + "\\node[tiny] at (2.2,-.2){through the air};\\node[tiny] at (10.5,-.2){through the cable};\\node[tiny] at (6.1,-.25){access point};\n")
CL, AP = ("C", "client", "pc"), ("P", "access point", "ap")
OUT["10_wframes"] = pic("\\begin{scope}\n" + ladder([CL, AP], [
    ("P", "C", "\\textbf{beacon}: ``network EMU is here''", "msgold"), ("C", "P", "authentication frame", "msg"), ("P", "C", "authentication frame: ok", "msgok"), ("C", "P", "association request", "msg"), ("P", "C", "association response: ok", "msgok"),
    ("C", "P", "\\textbf{data frames}", "msgread"), ("P", "C", "disassociation frame", "msgbad"), ("P", "C", "deauthentication frame", "msgbad")], gap=6.2, dy=.55).split("\n", 1)[1].rsplit("\\end{tikzpicture}", 1)[0] + "\\end{scope}\n"
    + "".join(f"\\node[small,anchor=west] at (7.2,{y}){{{t}}};\n" for y, t in ((-.72, "sent again and again to everybody"), (-1.55, "\\now{who are you?}"), (-2.65, "\\now{may I join?} the access point keeps a place free"), (-3.5, "web pages, files, \\dots{}"), (-4.3, "\\bad{goodbye}"))))
OUT["10_wdanger"] = steps(4, [
    ("Packet sniffing", pic("\\pic at (0,0){pc};\\pic at (2.6,0){ap};\\pic at (1.3,-1.15){evil};\\draw[msgread] (.5,0)--(2.15,0);\\draw[msgbad,dashed] (1.3,-.05)--(1.3,-.65);\n") + "\\capt{Everybody at one access point is in the same segment. The air has no walls.}"),
    ("Session hijacking", pic("\\pic at (0,0){pc};\\pic at (2.6,0){ap=c-bad};\\pic at (3.4,0){evil};\\draw[msgbad] (.5,0)--(2.15,0);\\path (0,-1.5);\n") + "\\capt{The attacker plays the access point.}"),
    ("Interloping", pic("\\pic at (0,0){evil};\\pic at (2.2,0){ap};\\draw[msgbad] (.5,0)--(1.75,0);\\draw[wire] (2.6,0)--(3.0,0);\\pic at (3.6,0){cloud};\\path (0,-1.5);\n") + "\\capt{A stranger uses your Internet.}"),
    ("Who is a real user?", pic("\\pic at (0,0){person};\\node[font=\\Large\\bfseries,text=c-now] at (1.3,0){?};\\pic at (2.6,0){ap};\\path (0,-1.5);\n") + "\\capt{``In the room'' is no proof any more. A login is needed.}"),
])
OUT["10_wtable"] = tab([
    ["", "WEP", "WPA", "WPA2", "WPA3"],
    ["Year", "1997", "2003", "2004", "2018"],
    ["Standard", "802.11", "draft of 802.11i", "802.11i", ""],
    ["Encryption", "RC4", "RC4, keys change", "\\textbf{AES} (CCMP)", "AES-128 (personal),\\newline AES-256 in GCM (enterprise)"],
    ["Key", "short", "128 bits, start value 48 bits", "128 bits", "192-bit strength in enterprise mode"],
    ["New", "", "integrity check, frame counter against replay, user name and password", "MAC by CCMP, needs newer hardware", "key exchange SAE, forward secrecy, protected management frames (802.11w)"],
    ["Safe?", "\\bad{no}: broken in 3 minutes (FBI, 2005)", "better", "\\good{good}", "\\good{best}, also with weak passwords"],
], ">{\\raggedright}p{1.7cm}>{\\raggedright}p{2.9cm}>{\\raggedright}p{3.5cm}>{\\raggedright}p{3.2cm}>{\\raggedright\\arraybackslash}p{4.2cm}", stretch=1.25)
OUT["10_onlyap"] = pic(
    "\\pic at (-.9,0){pc};\\node[who] at (-.9,-.6){you};\\pic at (3.6,0){ap};\\node[who] at (3.6,-.6){access point};\\pic at (7.4,0){cloud};\\node[who] at (7.4,-.6){Internet};\\pic at (11.2,0){server};\\node[who] at (11.2,-.6){server};\n"
    "\\draw[line width=2.2pt,draw=c-good] (-.35,.05)--node[small,above]{\\good{encrypted by WPA2}}(3.1,.05);\\draw[line width=2.2pt,draw=c-bad,dashed] (4.05,.05)--node[small,above]{\\bad{not by WPA2}}(6.65,.05);\\draw[line width=2.2pt,draw=c-bad,dashed] (8.2,.05)--(10.75,.05);\n"
    "\\draw[line width=2.2pt,draw=c-read] (-.9,-1.15)--node[small,below]{\\rd{end-to-end encryption: SSL/TLS, SSH, VPN, PGP}}(11.2,-1.15);\n")

# ------------------------------------------------------------------ firewalls
W = "\\pic at (3.1,0){wall};\\node[who] at (3.1,-.65){firewall};"


def fw(arrows, left="trusted network", right="Internet", rightic="cloud", extra=""):
    return pic(f"\\pic at (0,0){{pc}};\\node[who] at (0,-.65){{{left}}};{W}\\pic at (6.2,0){{{rightic}}};\\node[who] at (6.2,-.65){{{right}}};\n" + arrows + extra)


X = "\\node[text=c-bad,font=\\bfseries\\large] at (3.55,{y}){{$\\times$}};\n"
OUT["10_fw"] = steps(3, [
    ("\\good{Accepted}", fw("\\draw[msgok] (5.5,0)--(.6,0);\n") + "\\capt{The packet goes through.}"),
    ("\\bad{Dropped}", fw("\\draw[msgbad] (5.5,0)--(3.65,0);\n") + "\\capt{Thrown away, and the sender hears nothing.}"),
    ("\\bad{Rejected}", fw("\\draw[msgbad] (5.5,.12)--(3.45,.12);\\draw[msgold] (3.45,-.12)--(5.5,-.12);\n") + "\\capt{Thrown away, and the sender is told.}"),
])
SRV = "76.120.54.101"
OUT["10_state"] = steps(2, [
    ("Stateless: looks at every packet alone", fw(
        "\\draw[msg] (.3,1.0)--node[tiny,above,pos=.5]{SYN, to port 80}(5.9,1.0);\\draw[msgok] (5.9,.62)--node[tiny,above]{SYN-ACK, from port 80}(.3,.62);\n\\draw[msgbad] (5.7,-1.25)--node[tiny,above]{false SYN-ACK, from port 80}(.6,-1.25);\\pic at (6.25,-1.3){evil};\n", right="server", rightic="server")
     + "\\capt{Rule: ``SYN-ACK from port 80 may come in.'' It cannot see that nobody asked: \\bad{the false one comes in too}.}"),
    ("Stateful: remembers the connections", fw(
        "\\draw[msg] (.3,1.0)--node[tiny,above,pos=.5]{SYN, to port 80}(5.9,1.0);\\draw[msgok] (5.9,.62)--node[tiny,above]{SYN-ACK, from port 80}(.3,.62);\n\\draw[msgbad] (5.7,-1.25)--node[tiny,above]{false SYN-ACK}(3.5,-1.25);\\node[text=c-bad,font=\\bfseries\\large] at (3.25,-1.25){$\\times$};\\pic at (6.25,-1.3){evil};\n\\node[tag=c-good,font=\\scriptsize] at (1.2,-1.3){table: 128.34.78.55 $\\leftrightarrow$\\\\" + SRV + "};\n", right="server", rightic="server")
     + "\\capt{Only answers to a connection in its table come in. \\good{The false one is blocked.}}"),
])
OUT["10_tunnel"] = pic("\\pic at (0,0){pc};\\node[who] at (0,-.6){client};\\pic at (9.6,0){server};\\node[who] at (9.6,-.6){server};\\pic at (4.8,1.15){evil};\n"
                       "\\draw[draw=c-good,fill=c-goodbg,line width=1pt,rounded corners=1.5mm] (1.6,-.32) rectangle (8.0,.32);\\draw[msgok] (.55,0)--(9.1,0);\\node[small,fill=c-goodbg] at (4.8,0){encrypted, automatically};\n\\draw[msgbad,dashed] (4.8,.75)--(4.8,.38);\\node[small,anchor=west,text=c-bad] at (5.25,1.15){sees only garbage};\n")
SSHC, SSHS = ("C", "client", "pc"), ("S", "SSH server", "server")
OUT["10_ssh"] = pic("\\begin{scope}\n" + ladder([SSHC, SSHS], [
    ("C", "S", "1. TCP connection", "msg"), ("S", "C", "2. ``I speak AES, 3DES, version 2''", "msgread"), ("C", "S", "3. key exchange: secret session key", "msgok"), ("S", "C", "4. ``Prove who you are''", "msgread"),
    ("C", "S", "a) my public key", "msg"), ("S", "C", "b) $E_{\\text{public}}$[challenge]", "msgread"), ("C", "S", "c) the challenge", "msgok")], gap=6.4, dy=.55).split("\n", 1)[1].rsplit("\\end{tikzpicture}", 1)[0] + "\\end{scope}\n"
    + "".join(f"\\node[small,anchor=west] at (7.4,{y}){{{t}}};\n" for y, t in ((-1.3, "they choose the same methods"), (-1.85, "from here everything is encrypted"), (-2.4, "password, or a public key:"), (-2.95, "is it in the list of allowed keys?"), (-3.5, "only the private key can open it"), (-4.05, "\\good{ok, logged in}"))))
enc = "c-goodbg"
OUT["10_ipsec"] = pic(
    "\\node[small,anchor=east] at (-.2,.28){normal packet};\n" + blocks([("IP header", 1.7, IPC), ("TCP header", 1.9, TCP), ("data", 2.2, APP)], 3.4, 0)
    + "\\node[small,anchor=east] at (-.2,-.92){\\textbf{transport mode}};\n" + blocks([("IP header", 1.7, IPC), ("ESP", 1.0, "c-nowbg"), ("TCP header", 1.9, enc), ("data", 2.2, enc)], 2.4, -1.2)
    + "\\node[small,anchor=east] at (-.2,-2.12){\\textbf{tunnel mode}};\n" + blocks([("\\textbf{new} IP header", 2.4, "c-nowbg"), ("ESP", 1.0, "c-nowbg"), ("IP header", 1.7, enc), ("TCP header", 1.9, enc), ("data", 2.2, enc)], 0, -2.4)
    + "\\node[small,anchor=west] at (9.5,-.92){\\good{green}: encrypted. Host to host.};\\node[small,anchor=west] at (9.5,-2.12){The whole old packet is hidden.\\\\Between two gateways (VPN).};\n")
OUT["10_vpn"] = steps(2, [
    ("Remote access VPN", pic(host(0, 0, "person", "worker at home") + "\\draw[line width=2.4pt,draw=c-good] (.6,0)--node[small,above]{tunnel over the Internet}(4.5,0);\\pic at (5.0,0){server};\\node[who] at (5.0,-.6){NAS};\\draw[wire] (5.4,0)--(6.0,0);\\pic at (6.6,0){bank};\\node[who] at (6.6,-.6){company};\n") + "\\capt{NAS = network access server. The worker looks like a local machine.}"),
    ("Site-to-site VPN", pic("\\pic at (0,0){bank};\\node[who] at (0,-.6){office 1};\\draw[line width=2.4pt,draw=c-good] (.6,0)--node[small,above]{tunnel over the Internet}(5.6,0);\\pic at (6.2,0){bank};\\node[who] at (6.2,-.6){office 2};\n") + "\\capt{Two far networks become one. Cheaper than an own cable.}"),
])
OUT["10_ids"] = pic("\\pic at (0,0){cloud};\\node[who] at (0,-.6){Internet};\\pic at (2.4,0){wall};\\node[who] at (2.4,-.65){firewall};\\pic at (4.8,0){router};\\draw[wire] (.8,0)--(2.15,0) (2.65,0)--(4.4,0) (5.2,.1)--(7.0,.75) (5.2,-.1)--(7.0,-.75);\n"
                    "\\node[tag=c-now](s1) at (7.8,.75){sensor 1};\\node[tag=c-now](s2) at (7.8,-.75){sensor 2};\\node[tag=c-read](m) at (11.0,0){\\textbf{IDS manager}\\\\has the rules};\\node[tag=c-bad](a) at (14.2,0){\\textbf{alarm!}};\n\\draw[msg] (s1)--node[tiny,above]{data}(m);\\draw[msg] (s2)--node[tiny,below]{data}(m);\\draw[msgbad] (m)--(a);\n")


def cell(x, y, t, sub, col):
    return f"\\draw[draw={col},fill={col}!12,line width=.8pt] ({x},{y}) rectangle ({x + 4.2},{y + 1.0});\\node[small] at ({x + 2.1},{y + .5}){{\\textbf{{{t}}}\\\\{sub}}};\n"


OUT["10_outcomes"] = pic("\\node[who] at (2.1,1.25){it is an attack};\\node[who] at (6.4,1.25){it is no attack};\\node[who,anchor=east] at (-.15,.5){alarm};\\node[who,anchor=east] at (-.15,-.6){no alarm};\n"
                         + cell(0, 0, "true positive", "right", "c-good") + cell(4.3, 0, "false positive", "a false alarm", "c-bad") + cell(0, -1.1, "false negative", "the attack was missed", "c-bad") + cell(4.3, -1.1, "true negative", "right", "c-good"))
ev, att = 1_000_000, 100
tp, fp = att * 99 // 100, (ev - att) // 100
assert (tp, fp) == (99, 9999)
OUT["10_base"] = pic(
    "\\node[tag=c-read] (a) at (0,0){1\\,000\\,000 events};\\node[tag=c-bad] (b) at (4.6,.6){100 attacks};\\node[tag=c-good] (c) at (4.6,-.6){999\\,900 harmless};\n"
    f"\\node[tag=c-good] (d) at (9.6,.6){{99\\% $\\to$ \\textbf{{{tp}}} right alarms}};\\node[tag=c-bad] (e) at (9.6,-.6){{1\\% $\\to$ \\textbf{{9\\,999}} false alarms}};\n"
    "\\draw[msgold] (a)--(b);\\draw[msgold] (a)--(c);\\draw[msgold] (b)--(d);\\draw[msgold] (c)--(e);\n"
    f"\\node[small,anchor=west] at (12.6,0){{$\\dfrac{{{tp}}}{{{tp}+{fp}}}\\approx{100 * tp / (tp + fp):.0f}\\%$}};\n")
OUT["10_base_ans"] = f"Only about {100 * tp / (tp + fp):.0f}\\% of the alarms are real attacks"

OUT["10_card"] = pic("\\pic at (0,0){pc};\\draw[msg] (.5,.12)--node[small,above]{name?}(2.2,.12);\\draw[msgbad] (2.2,-.12)--node[small,below]{false number}(.5,-.12);\\pic at (2.7,0){server};\\pic at (4.4,0){evil};\\draw[msgbad] (3.95,0)--(3.15,0);\n")
