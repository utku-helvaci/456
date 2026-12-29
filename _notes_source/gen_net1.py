"""Pictures of topic 09 (Network Security 1: packets, layers, Ethernet, ARP, IP, ICMP, TCP)."""
import zlib

import algos as al
from figs import bitrow, chain, ladder, pic, steps, tab, talk

OUT = {}
APP, TCP, IPC, FRM = "k2", "k1", "k5", "k4"            # one colour per layer, the same in every picture


def blocks(parts, x=0.0, y=0.0, h=0.55, font="\\footnotesize"):
    """a packet: [(text, width, colour)] side by side"""
    out = []
    for t, w, c in parts:
        out.append(f"\\draw[draw=c-mute,fill={c},line width=.6pt] ({x:.2f},{y:.2f}) rectangle ({x + w:.2f},{y + h:.2f});\n"
                   f"\\node[font={font},align=center,inner sep=0pt] at ({x + w / 2:.2f},{y + h / 2:.2f}) {{{t}}};\n")
        x += w
    return "".join(out)


def host(x, y, icon, name, below="", col=None):
    c = col or ("c-bad" if icon == "evil" else "c-head")
    b = f"\\\\\\normalfont\\scriptsize {below}" if below else ""
    return f"\\pic at ({x:.2f},{y:.2f}) {{{icon}={c}}};\n\\node[who,text={c},anchor=north] at ({x:.2f},{y - .40:.2f}) {{{name}{b}}};\n"


# ------------------------------------------------------------------ packets
OUT["09_split"] = pic(
    "\\node[small,anchor=east] at (-.2,1.27){the message};\n" + blocks([("HELLO", 2.0, APP), ("WOR", 2.0, APP), ("LD !", 2.0, APP)], 2.3, 1.0)
    + "".join(f"\\draw[msgold] ({3.3 + 2 * i:.2f},.95)--({2.35 + 4.4 * i:.2f},.35);\n" for i in range(3))
    + "\\node[small,anchor=east] at (-.2,.02){the packets};\n"
    + "".join(blocks([(f"header: to F, no. {i + 1}", 2.5, IPC), (p, 1.35, APP)], 4.4 * i, -.25, font="\\scriptsize") for i, p in enumerate(("HELLO", "WOR", "LD !")))
    + "\\node[lab] at (1.25,-.75){\\textbf{header}: where to, book-keeping};\\draw[labar] (1.25,-.6)--(1.25,-.28);\n"
    + "\\node[lab] at (7.6,-.75){\\textbf{payload}: the real information};\\draw[labar] (7.6,-.6)--(7.6,-.28);\n")

NP = {"A": (0, 0), "B": (1.05, .85), "C": (2.45, .85), "D": (1.75, 0), "E": (1.75, -.85), "F": (3.45, 0)}
NE = ["AB", "BC", "CF", "AD", "DF", "AE", "EF", "BD", "DE"]


def route(path, arrived, waiting):
    out = [f"\\draw[ge] {NP[e[0]]}--{NP[e[1]]};\n" for e in NE]
    for u, v in zip(path, path[1:]):
        out.append(f"\\draw[gdnow,shorten <=2.7mm,shorten >=2.7mm] {NP[u]}--{NP[v]};\n")
    for k, p in NP.items():
        out.append(f"\\node[{'gN' if k in path else 'gW'}] at {p}{{{k}}};\n")
    out.append(f"\\node[tiny] at (-.05,-.55){{{' '.join(waiting)}}};\n" if waiting else "")
    out.append(f"\\node[tiny,text=c-good] at (3.45,-.55){{\\textbf{{{' '.join(arrived)}}}}};\n" if arrived else "\\path (3.45,-.55);\n")
    return pic("".join(out) + "\\path (-.35,-1.2) rectangle (3.8,1.2);\n")


OUT["09_switching"] = steps(4, [
    ("Start: 3 packets at A", route("", [], ["1", "2", "3"]) + "\\capt{All must go to F.}"),
    ("Packet 1", route("ABCF", ["1"], ["2", "3"]) + "\\capt{over B and C}"),
    ("Packet 2", route("ADF", ["1", "2"], ["3"]) + "\\capt{over D}"),
    ("Packet 3", route("AEF", ["1", "2", "3"], []) + "\\capt{over E. F puts them in order.}"),
])

# ------------------------------------------------------------------ layers
LN = ["Application", "Transport", "Network", "Link", "Physical"]
LC = [APP, TCP, IPC, FRM, "c-gray!45"]


def stack(x, first, w=2.3, h=.5):
    return "".join(f"\\draw[draw=c-mute,fill={LC[i]},line width=.6pt] ({x - w / 2:.2f},{-i * h:.2f}) rectangle ({x + w / 2:.2f},{-i * h - h:.2f});\n"
                   f"\\node[small] at ({x:.2f},{-i * h - h / 2:.2f}) {{{LN[i]}}};\n" for i in range(first, 5))


XS = [0, 4.4, 8.8, 13.2]
OUT["09_layers"] = pic(
    "".join(stack(x, f) for x, f in zip(XS, (0, 2, 2, 0)))
    + host(0, .62, "pc", "", "").replace("\\node[who", "\\node[who,opacity=0") + "\\node[who,anchor=west] at (.55,.6){host A};\n"
    + "\\pic at (4.4,-.42){router};\\node[who,anchor=west] at (4.85,-.42){router};\\pic at (8.8,-.42){router};\\node[who,anchor=west] at (9.25,-.42){router};\n"
    + "\\pic at (13.2,.62){pc};\\node[who,anchor=west] at (13.75,.6){host B};\n"
    + "".join(f"\\draw[wire,dashed] (1.15,{y})--(12.05,{y});\n" for y in (-.25, -.75))
    + "".join(f"\\draw[wire,dashed] ({a + 1.15:.2f},{y})--({b - 1.15:.2f},{y});\n" for a, b in zip(XS, XS[1:]) for y in (-1.25, -1.75))
    + "".join(f"\\draw[line width=1.6pt,draw=c-now] ({a + 1.15:.2f},-2.25)--node[tiny,below=.4mm]{{{t}}}({b - 1.15:.2f},-2.25);\n" for a, b, t in zip(XS, XS[1:], ("Ethernet cable", "optical fibre", "Wi-Fi")))
    + "\\draw[msg] (-1.4,-.1)--(-1.4,-2.4);\\draw[msg] (14.6,-2.4)--(14.6,-.1);\n"
    + "\\node[tiny,rotate=90,anchor=south] at (-1.45,-1.25){packed};\\node[tiny,rotate=90,anchor=north] at (14.65,-1.25){unpacked};\n")

OUT["09_layer_table"] = tab([
    ["", "Layer", "Its job", "Its address", "Its packet is called", "Examples"],
    ["5", f"\\colorbox{{{APP}}}{{Application}}", "useful services for programs", "a name (www.…)", "message, data", "HTTP, HTTPS, DNS, SMTP, IMAP, VoIP"],
    ["4", f"\\colorbox{{{TCP}}}{{Transport}}", "connects two \\emph{programs}", "port, 16 bits", "segment (TCP), datagram (UDP)", "TCP, UDP"],
    ["3", f"\\colorbox{{{IPC}}}{{Network}}", "moves packets between any two hosts", "IP address: 32 or 128 bits", "packet", "IPv4, IPv6, ICMP"],
    ["2", f"\\colorbox{{{FRM}}}{{Link}}", "moves frames inside one LAN, finds errors", "MAC address, 48 bits", "frame", "Ethernet, Wi-Fi, ARP"],
    ["1", "\\colorbox{c-gray!45}{Physical}", "moves the bits", "none", "bits", "copper, optical fibre, radio"],
], "cl>{\\raggedright}p{4.0cm}>{\\raggedright}p{2.3cm}>{\\raggedright}p{2.6cm}>{\\raggedright\\arraybackslash}p{3.2cm}", size="\\footnotesize", stretch=1.25).replace("…", "\\dots{}")

osi = [("7", "Application", "data", APP), ("6", "Presentation", "data", APP), ("5", "Session", "data", APP), ("4", "Transport", "segments", TCP), ("3", "Network", "packets", IPC), ("2", "Data link", "frames", FRM), ("1", "Physical", "bits", "c-gray!45")]
OUT["09_osi"] = pic("\\node[who] at (1.4,.3){OSI: 7 layers};\\node[who] at (7.0,.3){Internet (TCP/IP): 5 layers};\\node[who] at (10.4,.3){unit};\n"
                    + "".join(blocks([(f"{n}\\enspace {t}", 2.8, c)], 0, -.46 * i - .46, .46) for i, (n, t, _, c) in enumerate(osi))
                    + "".join(f"\\draw[draw=c-mute,fill={LC[i]},line width=.6pt] (5.6,{a:.2f}) rectangle (8.4,{b:.2f});\\node[small] at (7.0,{(a + b) / 2:.2f}){{{5 - i}\\enspace {LN[i]}}};\n"
                              for i, (a, b) in enumerate([(0, -1.38), (-1.38, -1.84), (-1.84, -2.30), (-2.30, -2.76), (-2.76, -3.22)]))
                    + "".join(f"\\draw[wire] (2.85,{-.46 * i - .23:.2f})--(5.55,{-.46 * i - .23:.2f});\n" for i in range(7))
                    + "".join(f"\\node[small,anchor=west] at (9.8,{-.46 * i - .23:.2f}){{{u}}};\n" for i, (_, _, u, _) in enumerate(osi)))

g = ("GET page", 1.6, APP)
t = ("TCP header", 1.85, TCP)
ip = ("IP header", 1.55, IPC)
fh, ff = ("Frame header", 2.15, FRM), ("Footer", 1.1, FRM)
OUT["09_encap"] = steps(2, [
    ("1. Application layer: the data", pic(blocks([g], 5.55) + "\\path (0,-.4) rectangle (8.25,.75);\n") + "\\capt{The browser asks for a page.}"),
    ("2. Transport layer: + TCP header", pic(blocks([t, g], 3.7) + "\\path (0,-.4) rectangle (8.25,.75);\n") + "\\capt{Port of the sender, port of the receiver, sequence number.}"),
    ("3. Network layer: + IP header", pic(blocks([ip, t, g], 2.15) + "\\path (0,-.4) rectangle (8.25,.75);\n") + "\\capt{IP address of the sender, IP address of the receiver, TTL.}"),
    ("4. Link layer: + frame header and footer", pic(blocks([fh, ip, t, g, ff]) + "\\path (0,-.4) rectangle (8.25,.75);\n") + "\\capt{Two MAC addresses in front, the CRC-32 checksum at the end.}"),
])
OUT["09_nest"] = pic(
    blocks([fh, ip, t, g, ff], 0, 0)
    + "".join(f"\\draw[decorate,decoration={{brace,amplitude=1.4mm{m}}},c-name,line width=.7pt] ({a},{y})--({b},{y}) node[midway,{s},lab]{{{x}}};\n"
              for a, b, y, m, s, x in ((3.7, 7.15, .62, "", "above=1.3mm", "payload of the IP packet"), (2.15, 7.15, -.07, ",mirror", "below=1.3mm", "payload of the frame"))))


# ------------------------------------------------------------------ Ethernet
def bus(sending=(), clash=False, waits=None, frames=()):
    out = ["\\draw[line width=2pt,draw=c-mute!60] (-.6,0)--(4.0,0);\n"]
    for i, (n, ic) in enumerate((("A", "pc"), ("B", "pc"), ("C", "pc"), ("D", "phone"))):
        x = i * 1.13
        col = "c-now" if n in sending else "c-head"
        out.append(f"\\draw[wire] ({x},0)--({x},.40);\\pic at ({x},.80){{{ic}={col}}};\n")
        out.append(f"\\node[tiny] at ({x},1.40){{{(waits or {}).get(n, n)}}};\n")
        if n in sending:
            out.append(f"\\draw[msg] ({x},.38)--({x},.05);\n")
    if clash:
        out.append("\\node[star,star points=9,star point ratio=.55,draw=c-bad,fill=c-badbg,inner sep=1pt,font=\\bfseries\\scriptsize,text=c-bad] at (1.7,-.02){clash};\n")
    for x, d in frames:
        out.append(f"\\draw[msg] ({x},-.22)--({x + d},-.22);\n")
    return pic("".join(out) + "\\path (-.6,-.45) rectangle (4.0,1.5);\n")


OUT["09_collision"] = steps(4, [
    ("1. One common bus", bus(sending="A", frames=((.1, 3.3),)) + "\\capt{A sends a frame. All machines on the cable hear it.}"),
    ("2. A and D send together", bus(sending="AD", frames=((.1, 1.1), (3.3, -1.1))) + "\\capt{Both start at the same moment.}"),
    ("3. Collision", bus(clash=True) + "\\capt{The frames are mixed. Both are thrown away.}"),
    ("4. Wait a random time", bus(sending="B", waits={"A": "102 \\textmu s", "B": "\\now{24 \\textmu s}", "C": "43 \\textmu s", "D": "77 \\textmu s"}) + "\\capt{Everybody rolls a dice. The shortest time sends first.}"),
])
SP = {"A": (-2.0, .75), "B": (2.0, .75), "C": (2.0, -.95), "D": (-2.0, -.95)}


def star(icon, src, dst, reach, table=None, note=""):
    out = [f"\\pic at (0,0){{{icon}}};\n"]
    for k, (x, y) in SP.items():
        sx, sy = (-.5 if x < 0 else .5), (.12 if y > 0 else -.12)
        hx_, hy = x + (.5 if x < 0 else -.5), y
        hot = k == src or k in reach
        col = "c-head" if hot else "c-dim"
        out.append(f"\\pic at ({x},{y}){{pc={col}}};\\node[who,text={col}] at ({x + (-.62 if x < 0 else .62)},{y + .1}){{{k}}};\n")
        if k == src:
            out.append(f"\\draw[msg] ({hx_},{hy})--({sx},{sy});\n")
        elif k in reach:
            sty = "msgok" if k == dst else "msgbad"
            out.append(f"\\draw[{sty}] ({sx},{sy})--({hx_},{hy});\n")
        else:
            out.append(f"\\draw[wire] ({sx},{sy})--({hx_},{hy});\n")
    if table is not None:
        out.append("\\node[tiny,anchor=south] at (0,.28){port $\\to$ MAC};\n")
        rows = table or ["empty"]
        for i, r in enumerate(rows):
            c = "c-now" if r.endswith("*") else "c-line"
            out.append(f"\\node[draw={c},fill={'c-nowbg' if r.endswith('*') else 'white'},font=\\scriptsize,inner sep=.8mm,rounded corners=.4mm] at (0,{-.52 - .42 * i:.2f}){{{r.rstrip('*')}}};\n")
    return pic("".join(out) + "\\path (-2.8,-1.45) rectangle (2.8,1.2);\n")


OUT["09_hubswitch"] = steps(2, [
    ("Hub: A sends to C, \\bad{everybody} gets it", star("hub", "A", "C", "BCD") + "\\capt{A hub copies every frame to all machines. It is one network segment. Collisions are possible, and everybody can listen.}"),
    ("Switch: A sends to C, \\good{only C} gets it", star("switch", "A", "C", "C") + "\\capt{A switch looks at the MAC address. Fewer collisions, more speed, less eavesdropping.}"),
])
OUT["09_learn"] = steps(3, [
    ("1. A sends to C. Table is empty", star("switch", "A", "C", "BCD", ["1: A*"]) + "\\capt{The switch learns: A is at port 1. It does not know C, so it sends to all, like a hub.}"),
    ("2. C answers to A", star("switch", "C", "A", "A", ["1: A", "3: C*"]) + "\\capt{A is known: only port 1. And the switch learns C at port 3.}"),
    ("3. A sends to C again", star("switch", "A", "C", "C", ["1: A", "3: C"]) + "\\capt{Now only port 3.}"),
])


# ------------------------------------------------------------------ MAC addresses
def macbits(b):
    bits = f"{b:08b}"
    return bitrow(bits, {6: "c-nowbg", 7: "c-readbg"}, cw=.4, group=4, gap=.3)


OUT["09_mac"] = pic(
    "".join(blocks([(f"{s}", 2.1, "c-nowbg" if i == 0 else (IPC if i < 3 else "c-soft"))], 2.1 * i, 0, .6, "\\small\\ttfamily") for i, s in enumerate(("06", "00", "00", "00", "00", "00")))
    + "\\draw[decorate,decoration={brace,amplitude=1.4mm},c-name,line width=.7pt] (0,.68)--(6.25,.68) node[midway,above=1.3mm,lab]{first 3 bytes: \\textbf{OUI}, who made it (given by IEEE)};\n"
    + "\\draw[decorate,decoration={brace,amplitude=1.4mm},c-name,line width=.7pt] (6.35,.68)--(12.6,.68) node[midway,above=1.3mm,lab]{last 3 bytes: number of this card};\n"
    + "\\draw[wire] (0,0)--(.2,-.75) (2.1,0)--(4.0,-.75);\n"
    + "".join(f"\\draw[draw=c-mute,fill={'c-nowbg' if i == 6 else 'c-readbg' if i == 7 else 'white'},line width=.6pt] ({.2 + .475 * i:.3f},-1.25) rectangle ({.675 + .475 * i:.3f},-.75);"
              f"\\node[font=\\footnotesize\\ttfamily] at ({.4375 + .475 * i:.3f},-1.0){{{c}}};\\node[tiny,text=c-mute] at ({.4375 + .475 * i:.3f},-1.42){{$b_{7 - i}$}};\n" for i, c in enumerate("00000110"))
    + "\\node[small,anchor=west,text=c-now] at (4.5,-.85){$b_1$:\\enspace 0 = from the factory,\\enspace \\textbf{1 = locally administered}};\n"
    + "\\node[small,anchor=west,text=c-read] at (4.5,-1.3){$b_0$:\\enspace 0 = unicast (one machine),\\enspace 1 = multicast (a group)};\n")
macs = [("00-1A-92-D4-BF-86", "slide 34"), ("06-00-00-00-00-00", "slide 36"), ("62-C4-42-A1-DB-E4", "old notes"), ("01-00-5E-00-00-02", "arp -a output"), ("FF-FF-FF-FF-FF-FF", "broadcast")]
rows = [["MAC address", "First byte", "$b_1$", "$b_0$", "So it is"]]
for m, w in macs:
    b = int(m[:2], 16)
    b1, b0 = b >> 1 & 1, b & 1
    bits = f"{b:08b}"
    rows.append([f"\\texttt{{{m}}}", f"\\texttt{{{bits[:4]} {bits[4:6]}\\now{{{bits[6]}}}\\rd{{{bits[7]}}}}}", f"\\now{{{b1}}}", f"\\rd{{{b0}}}",
                 "sent to \\textbf{everybody}" if m.startswith("FF") else (("locally administered" if b1 else "global (factory)") + (", a group" if b0 else ", one machine")
                                                                         + (" (00-1A-92 = ASUSTek)" if m.startswith("00-1A-92") else ""))])
OUT["09_mac_table"] = tab(rows, "llccl", size="\\small")

# ------------------------------------------------------------------ frame and CRC
fr = [("preamble", 1.75, "c-gray!45", "7"), ("SFD", .95, "c-gray!45", "1"), ("destination\\\\MAC", 2.1, FRM, "6"), ("source\\\\MAC", 1.9, FRM, "6"), ("type,\\\\length", 1.25, FRM, "2"), ("payload\\\\(for example an IP packet)", 4.6, APP, "46--1500"), ("CRC-32", 1.5, FRM, "4"), ("gap", 1.0, "white", "12")]
x, marks = 0, []
for txt, w, c, by in fr:
    marks.append(f"\\node[tiny,text=c-mute] at ({x + w / 2:.2f},-.2){{{by}}};\n")
    x += w
OUT["09_frame"] = pic(blocks([(a, b, c) for a, b, c, _ in fr], 0, 0, .85, "\\scriptsize") + "".join(marks) + "\\node[tiny,text=c-mute,anchor=east] at (-.1,-.2){bytes};\n"
                      + "\\draw[decorate,decoration={brace,amplitude=1.4mm},c-name,line width=.7pt] (2.75,.95)--(7.9,.95) node[midway,above=1.3mm,lab]{header};\n"
                      + "\\draw[decorate,decoration={brace,amplitude=1.4mm},c-name,line width=.7pt] (12.6,.95)--(14.0,.95) node[midway,above=1.3mm,lab]{footer};\n"
                      + "\\node[lab] at (1.35,1.25){wake up, start here};\n")

crc, tr = al.crc32_trace(b"\x7b")
assert crc == zlib.crc32(b"\x7b") and tr[0][2] == 0x84 == 132
_, _, idx, entry, new = tr[0]
OUT["09_crc"] = steps(3, [
    ("1. Start value", "\\texttt{crc = FF FF FF FF}\\\\[1mm]byte $=123=7\\cdot16+11=\\hex{7B}$"),
    ("2. The last byte of crc $\\oplus$ the byte", bitrow("11111111", left="\\texttt{FF}", group=4) + "\\\\[-.3mm]" + bitrow("01111011", left="\\texttt{7B}", group=4) + "\\\\[-.3mm]"
     + bitrow("10000100", dict.fromkeys(range(8), "c-nowbg"), left="\\texttt{84}", group=4) + "\\capt{equal bits: 0, different bits: 1}"),
    ("3. Only the last 8 bits (and 0xFF)", "\\texttt{FF FF FF \\now{84}} and \\texttt{00 00 00 FF}\\\\[1mm]index $=\\hex{84}=8\\cdot16+4=\\mathbf{132}$"),
    ("4. The table and the shift", f"\\texttt{{crc >{{}}> 8 = 00 FF FF FF}}\\\\\\texttt{{CRCTable[132] = {entry:08X}}}\\\\\\texttt{{xor: \\now{{{new:08X}}}}}\\capt{{This is the new crc.}}"),
    ("5. Next byte? Then again from 2", "\\footnotesize Here there is only one byte.\\capt{The table has 256 ready numbers, one for each index.}"),
    ("6. The end: turn all bits around", f"\\texttt{{{new:08X} xor FFFFFFFF}}\\\\[1mm]\\texttt{{CRC-32 = \\good{{{crc:08X}}}}}"),
])
good, badc = zlib.crc32(b"PAY 10"), zlib.crc32(b"PAY 90")
assert bin(ord("1") ^ ord("9")).count("1") == 1


def fcs(txt, c, col=APP):
    return pic(blocks([("header", 1.2, FRM), (txt, 1.5, col), (f"{c:08X}", 1.75, FRM)], font="\\scriptsize\\ttfamily"))


OUT["09_crcerr"] = steps(3, [
    ("The sender", fcs("PAY 10", good) + "\\capt{CRC of ``PAY 10''}"),
    ("A mistake on the wire: one bit flips", fcs("PAY \\bad{9}0", good, "c-badbg") + f"\\capt{{The receiver computes \\texttt{{{badc:08X}}}. Not equal: the frame is thrown away. \\good{{Good.}}}}"),
    ("An attacker changes it", fcs("PAY \\bad{9}0", badc, "c-badbg") + "\\capt{The attacker also writes a new CRC. The receiver sees nothing. \\bad{CRC is not security.}}"),
])


# ------------------------------------------------------------------ ARP
def lan(msgs="", cache="", dim=()):
    out = ["\\draw[line width=1.6pt,draw=c-mute!60] (-.4,0)--(6.9,0);\n"]
    for k, x, ip_, ic in (("A", 0, "192.168.1.132", "pc"), ("X", 3.2, "192.168.1.110", "pc"), ("B", 6.4, "192.168.1.105", "pc")):
        col = "c-dim" if k in dim else "c-head"
        out.append(f"\\draw[wire] ({x},0)--({x},.38);\\pic at ({x},.78){{{ic}={col}}};\\node[tiny,text={col}] at ({x},1.38){{{ip_}}};\n")
    return pic("".join(out) + msgs + "\\path (-1.1,-.95) rectangle (7.5,1.55);\n") + cache


OUT["09_arp"] = steps(2, [
    ("1. A wants to send to 192.168.1.105", lan("\\node[tag=c-now] at (3.2,-.55){IP address: known.\\enspace MAC address: \\bad{?}};\n", dim=("X",)) + "\\capt{The frame needs a MAC address.}"),
    ("2. ARP \\textbf{request}: broadcast, to all", lan("\\draw[msg] (.15,-.2)--(3.1,-.2);\\draw[msg] (3.3,-.2)--(6.3,-.2);\\node[tag=c-now] at (3.2,-.68){``Who has 192.168.1.105? Tell 192.168.1.132''};\n") + "\\capt{Every machine of the LAN gets it.}"),
    ("3. ARP \\textbf{reply}: unicast, only to A", lan("\\draw[msgok] (6.3,-.2)--(.15,-.2);\\node[tag=c-good] at (3.2,-.68){``192.168.1.105 is at 00:16:B7:29:E4:7D''};\n", dim=("X",)) + "\\capt{The others say nothing.}"),
    ("4. A writes it into its \\textbf{ARP cache}", lan("\\draw[msgread] (.15,-.2)--(6.3,-.2);\\node[tag=c-read] at (3.2,-.68){192.168.1.105 $\\to$ 00:16:B7:29:E4:7D};\n", dim=("X",)) + "\\capt{Now the frame can go. Next time no question is needed.}"),
])
OUT["09_arppacket"] = tab([
    ["Field", "Bytes", "Meaning", "Request", "Reply"],
    ["HTYPE, PTYPE", "2 + 2", "kind of network, kind of address", "Ethernet, IPv4", "Ethernet, IPv4"],
    ["HLEN, PLEN", "1 + 1", "length of the addresses", "6, 4", "6, 4"],
    ["OPER", "2", "operation", "\\now{1 = request}", "\\good{2 = reply}"],
    ["SHA", "6", "MAC of the sender", "12:6e:eb:de:b3:ed", "\\good{12:6f:56:c0:c4:c1}"],
    ["SPA", "4", "IP of the sender", "10.12.2.73", "10.12.2.1"],
    ["THA", "6", "MAC of the target", "\\now{00:00:00:00:00:00}", "12:6e:eb:de:b3:ed"],
    ["TPA", "4", "IP of the target", "10.12.2.1", "10.12.2.73"],
], "lclll", size="\\footnotesize")

AL, EV, BO = ("A", "Alice \\,.105", "pc"), ("E", "Eve \\,.106", "evil"), ("B", "Bob \\,.1 (gateway)", "router")
ok1, ok2 = "192.168.1.1 $\\to$ \\dots{}:01", "192.168.1.105 $\\to$ \\dots{}:02"
b1, b2 = "192.168.1.1 $\\to$ \\dots{}:\\bad{03}", "192.168.1.105 $\\to$ \\dots{}:\\bad{03}"
gp = 2.75
OUT["09_spoof"] = steps(2, [
    ("Before: the ARP caches are right", talk([AL, EV, BO], [("A", "B", "data to MAC \\dots{}:01", "msgok")], {"A": [(ok1, "good")], "B": [(ok2, "good")]}, gap=gp, base=.62)
     + "\\capt{MAC addresses: Bob \\texttt{00:11:22:33:44:01}, Alice \\texttt{\\dots{}:02}, Eve \\texttt{\\dots{}:03}}"),
    ("1. Eve lies to Alice", talk([AL, EV, BO], [("E", "A", "``.1 is at \\dots{}:03''", "msgbad")], {"A": [(b1, "bad")], "B": [(ok2, "old")]}, gap=gp, base=.62)
     + "\\capt{An ARP reply without a question. Alice believes it and changes the cache.}"),
    ("2. Eve lies to Bob", talk([AL, EV, BO], [("E", "B", "``.105 is at \\dots{}:03''", "msgbad")], {"A": [(b1, "bad")], "B": [(b2, "bad")]}, gap=gp, base=.62)
     + "\\capt{Now both caches are \\textbf{poisoned}.}"),
    ("After: Eve is the man in the middle", talk([AL, EV, BO], [("A", "E", "data", "msgbad"), ("E", "B", "data", "msgbad")], {"A": [(b1, "bad")], "E": [("reads all", "bad")], "B": [(b2, "bad")]}, gap=gp, lift=0)
     + "\\capt{Reading: passwords. Changing: false data. Stopping: denial of service.}"),
])
arpa = [("128.148.31.1", "00-00-0c-07-ac-00"), ("128.148.31.15", "00-0c-76-b2-d7-1d"), ("128.148.31.71", "00-0c-76-b2-d0-d2"), ("128.148.31.75", "00-0c-76-b2-d7-1d"), ("128.148.31.102", "00-22-0c-a3-e4-00"), ("128.148.31.137", "00-1d-92-b6-f1-a9")]
dup = {m for _, m in arpa if sum(x == m for _, x in arpa) > 1}
assert len(dup) == 1
OUT["09_arpa"] = tab([["Internet address", "Physical address", "Type"]] + [[f"\\texttt{{{a}}}", f"\\texttt{{{m}}}" if m not in dup else f"\\colorbox{{c-badbg}}{{\\texttt{{{m}}}}}", "\\texttt{dynamic}"] for a, m in arpa], "lll", size="\\small", stretch=1.1)

# ------------------------------------------------------------------ IP
OUT["09_route"] = pic(
    "\\draw[draw=k3!70!black,fill=k3!25] (0,0) ellipse (1.95 and 1.55);\\draw[draw=k3!70!black,fill=k3!25] (14.6,0) ellipse (1.75 and 1.45);\n"
    "\\node[small] at (0,1.15){\\textbf{LAN A}};\\node[small] at (14.75,1.08){\\textbf{LAN B}};\n"
    + host(-1.0, .35, "pc", "client") + host(.35, -.65, "server", "server A") + host(14.9, .05, "server", "server B")
    + "".join(f"\\pic at ({x},{y}){{router}};\n" for x, y in ((2.6, .3), (5.1, .95), (7.6, .95), (10.1, .5), (5.6, -.95), (8.3, -.95), (12.6, 0)))
    + "\\node[who] at (2.75,-.3){gateway};\\node[who] at (12.55,-.58){gateway};\\node[tiny] at (6.35,1.4){routers};\n"
    + "".join(f"\\draw[wire] ({a})--({b});\n" for a, b in (("2.95,.12", "5.25,-.8"), ("5.95,-.95", "7.95,-.95"), ("8.6,-.8", "12.25,-.12"), ("5.35,.68", "8.05,-.72")))
    + "\\draw[msgok,dashed] (-.55,.12)--(-.02,-.42);\n"
    + "".join(f"\\draw[msg] ({a})--({b});\n" for a, b in (("-.5,.38", "2.25,.3"), ("2.93,.4", "4.75,.85"), ("5.46,.95", "7.24,.95"), ("7.95,.88", "9.76,.55"), ("10.45,.4", "12.26,.08"), ("12.95,0", "14.5,.05")))
    + "\\node[small,text=c-good] at (-.42,-.3){1};\\node[small,text=c-now] at (3.8,.95){2};\n")
OUT["09_router"] = pic(
    "\\node[flow](a) at (0,0){a packet\\\\arrives};\\node[flow](b) at (2.75,0){TTL := TTL $-$ 1};\\node[draw=c-now,fill=c-nowbg,diamond,aspect=2,font=\\footnotesize,inner sep=.5pt](c) at (5.75,0){TTL = 0?};\n"
    "\\node[flow](d) at (8.95,0){new header\\\\checksum};\\node[draw=c-now,fill=c-nowbg,diamond,aspect=2,font=\\footnotesize,inner sep=.5pt,align=center](e) at (12.2,0){is it for one\\\\of my LANs?};\n"
    "\\node[flow,draw=c-bad,fill=c-badbg](f) at (5.75,-1.75){\\textbf{drop} it, tell the sender:\\\\ICMP ``time exceeded''};\n"
    "\\node[flow,draw=c-good,fill=c-goodbg](g) at (10.4,-1.75){\\textbf{deliver} it\\\\(ARP finds the MAC)};\\node[flow,draw=c-read,fill=c-readbg](h) at (14.0,-1.75){\\textbf{forward} it to the next\\\\router (routing table)};\n"
    "\\draw[msg,draw=c-head] (a)--(b);\\draw[msg,draw=c-head] (b)--(c);\\draw[msg,draw=c-head] (c)--node[tiny,above]{no}(d);\\draw[msg,draw=c-head] (d)--(e);\n"
    "\\draw[msgbad] (c)--node[tiny,right]{yes}(f);\\draw[msgok] (e.south)--++(0,-.25)-|node[tiny,pos=.25,above]{yes}(g);\\draw[msgread] (e.south)--++(0,-.25)-|node[tiny,pos=.25,above]{no}(h);\n")


def header(rows, cw=.46, ch=.52):
    """a 32-bit wide header; rows = [[(text, bits, colour)]]"""
    out = [f"\\node[tiny,text=c-mute] at ({b * cw + .12:.2f},.18){{{b}}};\n" for b in (0, 8, 16, 24)] + [f"\\node[tiny,text=c-mute] at ({32 * cw - .12:.2f},.18){{31}};\n"]
    for r, row in enumerate(rows):
        x = 0
        for txt, bits, col in row:
            out.append(f"\\draw[draw=c-mute,fill={col},line width=.6pt] ({x * cw:.2f},{-r * ch:.2f}) rectangle ({(x + bits) * cw:.2f},{-(r + 1) * ch:.2f});\n\\node[font=\\footnotesize,inner sep=0pt] at ({(x + bits / 2) * cw:.2f},{-(r + .5) * ch:.2f}){{{txt}}};\n")
            x += bits
        assert x == 32
        out.append(f"\\node[tiny,text=c-mute,anchor=east] at (-.08,{-(r + .5) * ch:.2f}){{{32 * r}}};\n")
    return pic("".join(out))


OUT["09_iphead"] = header([
    [("Version", 4, "white"), ("Head. len.", 4, "white"), ("Service type", 8, "white"), ("Total length", 16, "white")],
    [("Identification", 16, "white"), ("Flags", 3, "white"), ("Fragment offset", 13, "white")],
    [("\\textbf{Time to live}", 8, "c-nowbg"), ("Protocol", 8, "c-readbg"), ("\\textbf{Header checksum}", 16, "c-nowbg")],
    [("\\textbf{Source IP address}", 32, "c-badbg")],
    [("\\textbf{Destination IP address}", 32, "c-goodbg")],
    [("Options (not always)", 32, "white")],
    [("Data: a TCP segment, a UDP datagram or an ICMP message", 32, TCP)],
])
OUT["09_tcphead"] = header([
    [("\\textbf{Source port}", 16, "c-nowbg"), ("\\textbf{Destination port}", 16, "c-nowbg")],
    [("\\textbf{Sequence number}", 32, "c-goodbg")],
    [("\\textbf{Acknowledgement number}", 32, "c-readbg")],
    [("Offset", 4, "white"), ("Reserved", 4, "white"), ("\\textbf{Flags}: SYN, ACK, FIN, \\dots{}", 8, "white"), ("Window size", 16, "white")],
    [("Checksum", 16, "white"), ("Urgent pointer", 16, "white")],
    [("Payload", 32, APP)],
]).replace("\\textbf{Flags}: SYN, ACK, FIN, \\dots{}", "\\textbf{Flags} (SYN\\dots{})")


def b32(s):
    return "".join(f"{int(v):08b}" for v in s.split("."))


ipa, mask = "192.168.1.100", "255.255.255.0"
net = ".".join(str(int(a) & int(b)) for a, b in zip(ipa.split("."), mask.split(".")))
hst = ".".join(str(int(a) ^ int(b)) for a, b in zip(ipa.split("."), net.split(".")))
assert (net, hst) == ("192.168.1.0", "0.0.0.100")


def ipline(label, v, fill):
    bits = b32(v)
    return bitrow(bits, {i: fill for i, c in enumerate(bits) if c == "1"}, cw=.31, ch=.40, left=f"{label}\\enspace {v}", group=8, gap=.6, lw=4.4, font="\\scriptsize\\ttfamily")


OUT["09_mask"] = "{\\centering " + "\\\\[.5mm]\n".join([
    ipline("A = address", ipa, "c-readbg"), ipline("B = mask", mask, "c-nowbg"), ipline("C = A and B", net, "c-goodbg"), ipline("D = A $\\oplus$ C", hst, "c-goodbg")]) + "\\par}"
OUT["09_classes"] = pic("".join(
    f"\\node[who,anchor=east] at (-.15,{-.75 * i + .25:.2f}){{Class {c}}};\n" + blocks([(f"network: {n} bits", n * .29, "c-nowbg"), (f"host: {32 - n} bits", (32 - n) * .29, "c-readbg")], 0, -.75 * i, .5)
    + f"\\node[small,anchor=west] at (9.4,{-.75 * i + .25:.2f}){{$2^{{{32 - n}}}={f'{2 ** (32 - n):,}'.replace(',', chr(92) + ',')}$ addresses: {who}}};\n" for i, (c, n, who) in enumerate((("A", 8, "governments, telecom"), ("B", 16, "providers, large firms"), ("C", 24, "small firms")))))

# ------------------------------------------------------------------ ICMP
OUT["09_ping"] = steps(2, [
    ("Ping: are you alive?", talk([("Y", "you", "pc"), ("S", "www.google.com", "server")], [("Y", "S", "ICMP echo \\textbf{request}, 32 bytes", "msg"), ("S", "Y", "ICMP echo \\textbf{response}", "msgok")], gap=6.0)),
    ("What the class picture shows", tab([["reply", "1", "2", "3", "4", "", "min", "max", "average"], ["time (ms)", "100", "86", "81", "83", "", "81", "100", "87"]], "lrrrr@{\\hspace{6mm}}c@{}rrr", size="\\scriptsize") + "\\capt{Sent 4, received 4, lost 0 (0\\%).\\quad$(100+86+81+83)/4=87.5$; Windows cuts it to 87.}"),
])
assert (100 + 86 + 81 + 83) / 4 == 87.5


def hop(ttl, stop, txt):
    xs = [0, 1.75, 3.5, 5.1]
    ic = [("pc", "you"), ("router", "R1"), ("router", "R2"), ("server", "S")]
    out = [f"\\pic at ({x},0){{{i}}};\\node[who] at ({x},-.6){{{n}}};\n" for x, (i, n) in zip(xs, ic)]
    for k in range(stop):
        out.append(f"\\draw[msg] ({xs[k] + .48:.2f},.12)--node[tiny,above]{{TTL {ttl - k}}}({xs[k + 1] - .42:.2f},.12);\n")
    out.append(f"\\draw[{'msgok' if stop == 3 else 'msgbad'}] ({xs[stop]:.2f},-.85)--({xs[stop]:.2f},-1.15)--(0,-1.15)--(0,-.85);\\node[tiny,below] at ({xs[stop] / 2:.2f},-1.17){{{txt}}};\n")
    return pic("".join(out) + "\\path (-.5,-1.6) rectangle (5.5,.55);\n")


OUT["09_trace"] = steps(3, [
    ("1. Send with TTL = 1", hop(1, 1, "time exceeded") + "\\capt{R1 makes TTL 0 and complains. Now we know R1.}"),
    ("2. Send with TTL = 2", hop(2, 2, "time exceeded") + "\\capt{R2 makes TTL 0. Now we know R2.}"),
    ("3. Send with TTL = 3", hop(3, 3, "the target answers") + "\\capt{The packet arrives. We know the whole path.}"),
])
OUT["09_icmp"] = steps(2, [
    ("Ping flood", pic(host(0, 0, "evil", "strong attacker") + host(6.4, 0, "server", "victim", col="c-bad")
                       + "".join(f"\\draw[msgbad] (.6,{y:.2f})--(5.9,{y:.2f});\n" for y in (.34, .17, 0, -.17)) + "\\node[tiny,above] at (3.25,.36){echo request, echo request, echo request, \\dots{}};\n\\path (0,-1.4);")
     + "\\capt{A huge number of requests. The victim drops the real users.}"),
    ("Smurf attack", pic(host(0, 0, "evil", "attacker") + "\\draw[draw=k3!70!black,fill=k3!25] (3.35,0) ellipse (.95 and 1.15);\\foreach\\y in{.62,0,-.62}{\\pic[scale=.8] at (3.35,\\y){pc};}\n" + host(6.6, 0, "server", "victim", col="c-bad")
                         + "\\draw[msg] (.55,.1)--(2.35,.1);\\node[tiny] at (1.35,.62){1 request to the\\\\broadcast address};\\node[tiny] at (1.3,-.85){source: \\bad{victim}};\n"
                         + "".join(f"\\draw[msgbad] (3.85,{y})--(6.1,{y / 3:.2f});\n" for y in (.62, 0, -.62)) + "\\node[tiny] at (5.35,.78){all answer\\\\the victim};\n")
     + "\\capt{Source address = the victim (spoofed). Every machine of the network sends its response to the victim.}"),
])

# ------------------------------------------------------------------ IP spoofing
OUT["09_ipspoof"] = pic(
    host(0, .9, "evil", "attacker", "9.8.7.6") + host(8.4, 0, "server", "web server", "5.5.5.5") + host(0, -1.0, "pc", "innocent PC", "1.2.3.4")
    + "\\draw[msgbad] (.6,.85)--(7.8,.2);\\draw[msgread] (7.8,-.15)--(.7,-.95);\n"
    + blocks([("from \\bad{1.2.3.4}", 1.9, "c-badbg"), ("to 5.5.5.5", 1.6, "white")], 2.3, 1.0, .48) + blocks([("from 5.5.5.5", 1.9, "white"), ("to 1.2.3.4", 1.6, "white")], 2.3, -1.45, .48)
    + "\\node[small,anchor=west,text=c-bad] at (9.6,.55){The source address is a \\textbf{lie}.};\\node[small,anchor=west] at (9.6,.1){Nobody checks it.};\n"
    + "\\node[small,anchor=west,text=c-read] at (9.6,-.55){The answer goes to 1.2.3.4,};\\node[small,anchor=west,text=c-read] at (9.6,-.95){not to the attacker.};\n")


def border(out_to_in):
    b = host(0, 0, "evil", "outside" if out_to_in else "inside, own net 10.1.x.x") + "\\pic at (3.6,0){wall};\\node[who] at (3.6,-.65){border router};\\pic at (7.0,0){cloud};\\node[who] at (7.0,-.6){%s};\n" % ("inside, 10.1.x.x" if out_to_in else "outside")
    a = "10.1.5.5" if out_to_in else "77.8.9.9"
    return pic(b + f"\\draw[msgbad] (.6,.1)--node[tiny,above]{{source {a}}}(3.3,.1);\\node[text=c-bad,font=\\bfseries\\large] at (4.3,.1){{$\\times$}};\n")


OUT["09_border"] = steps(2, [
    ("Packet comes from outside with an \\emph{inside} address", border(True) + "\\capt{This cannot be true: block it.}"),
    ("Packet leaves with a source address that is \\emph{not ours}", border(False) + "\\capt{Somebody inside attacks others (or has malware): block it.}"),
])

# ------------------------------------------------------------------ TCP
OUT["09_ports"] = pic(blocks([("0--1023\\\\\\textbf{well known}", 3.4, "c-nowbg"), ("1024--49151\\\\\\textbf{user ports}", 5.6, "c-readbg"), ("49152--65535\\\\\\textbf{private ports}", 4.6, "c-soft")], 0, 0, .95)
                      + "\\node[small] at (1.7,-.25){http 80, https 443, dns 53};\\node[small] at (6.2,-.25){programs that wait for connections};\\node[small] at (11.3,-.25){clients, for a short time};\n")
CL, SV = ("C", "Client", "pc"), ("S", "Server", "server")
OUT["09_hand"] = pic("\\begin{scope}[local bounding box=l]\n" + ladder([CL, SV], [("C", "S", "\\textbf{SYN}\\quad seq $=x$", "msg"), ("S", "C", "\\textbf{SYN-ACK}\\quad seq $=y$,\\enspace ack $=x+1$", "msgok"), ("C", "S", "\\textbf{ACK}\\quad seq $=x+1$,\\enspace ack $=y+1$", "msgread")], gap=6.4, dy=.85).split("\n", 1)[1].rsplit("\\end{tikzpicture}", 1)[0]
                     + "\\end{scope}\n"
                     + "".join(f"\\node[small,anchor=west] at (8.1,{y}){{{t_}}};\n" for y, t_ in ((-.75, "``Hello. My numbers start at $x$.''"), (-1.6, "``I got $x$. My numbers start at $y$.''"), (-2.45, "``I got $y$. We are connected.''"))))
OUT["09_syn"] = steps(3, [
    ("1. Many SYNs with false addresses", talk([("E", "attacker", "evil"), ("S", "server", "server")], [("E", "S", "SYN from 1.1.1.1", "msgbad"), ("E", "S", "SYN from 2.2.2.2", "msgbad"), ("E", "S", "SYN from 3.3.3.3", "msgbad")], gap=4.0, lift=.45) + "\\capt{Every source address is spoofed.}"),
    ("2. The server answers and waits", talk([("E", "attacker", "evil"), ("S", "server", "server")], [("S", "E", "3 $\\times$ SYN-ACK", "msgread")], {"S": [("half open: 1.1.1.1", "now"), ("half open: 2.2.2.2", "now"), ("half open: 3.3.3.3", "now")]}, gap=4.0)
     + "\\capt{The ACK never comes. It waits about 3 minutes for each one.}"),
    ("3. No place for real users", talk([("E", "real user", "person"), ("S", "server", "server", "c-bad")], [("E", "S", "SYN", "msg")], {"S": [("\\textbf{full}", "bad")]}, gap=4.0) + "\\capt{Denial of service.}"),
])
OUT["09_cookie"] = steps(2, [
    ("With SYN cookies: step 1 and 2", talk([CL, SV], [("C", "S", "SYN, seq $=x$", "msg"), ("S", "C", "SYN-ACK, seq $=$ \\now{cookie}, ack $=x+1$", "msgok")], {"S": [("keeps \\textbf{nothing}", "good")]}, gap=7.4)
     + "\\capt{cookie = a number computed from addresses, ports, time and a secret}"),
    ("Step 3", talk([CL, SV], [("C", "S", "ACK, ack $=$ \\now{cookie} $+1$", "msgread")], {"S": [("computes the cookie again: \\good{ok}, open", "good")]}, gap=6.0) + "\\capt{A real client sends the cookie back. The false addresses never do.}"),
])

# ------------------------------------------------------------------ reading part
OUT["09_teardown"] = steps(2, [
    ("Data", ladder([CL, SV], [("C", "S", "data, seq $=x$", "msg"), ("S", "C", "ack $=x+1$", "msgread"), ("S", "C", "data, seq $=y$", "msgok"), ("C", "S", "ack $=y+1$", "msgread")], gap=5.4, dy=.62)),
    ("Goodbye in 4 steps", ladder([CL, SV], [("C", "S", "\\textbf{FIN}, seq $=x$", "msg"), ("S", "C", "ACK, $x+1$", "msgread"), ("S", "C", "\\textbf{FIN}, seq $=y$", "msgok"), ("C", "S", "ACK, $y+1$", "msgread")], gap=5.4, dy=.62)),
])
s1, l1, s2, l2, l3 = 1873994000, 45, 1052289000, 220, 75
C2, E2, S2 = ("C", "client\\\\128.220.10.101", "pc"), ("E", "attacker", "evil"), ("S", "server\\\\134.22.9.66", "server")
OUT["09_hijack"] = tab([
    ["", "Who sends", "seq", "length", "ack", ""],
    ["1", "client $\\to$ server", f"{s1}", f"{l1}", "", ""],
    ["2", "server $\\to$ client", f"{s2}", f"{l2}", f"\\rd{{{s1 + l1}}}", f"${s1}+{l1}$"],
    ["\\bad{3}", "\\bad{attacker} $\\to$ server, source = client", f"\\bad{{{s1 + l1}}}", f"{l3}", f"\\bad{{{s2 + l2}}}", f"${s2}+{l2}$"],
], "clrrrl", size="\\footnotesize")
assert s1 + l1 == 1873994045 and s2 + l2 == 1052289220
OUT["09_knock"] = steps(4, [
    ("1. All ports closed", talk([("U", "user", "person"), ("S", "server", "server")], [("U", "S", "port 22?", "msgbad")], gap=2.7) + "\\capt{The firewall says nothing.}"),
    ("2. The secret knock", talk([("U", "user", "person"), ("S", "server", "server")], [("U", "S", "7000", "msg"), ("U", "S", "1234", "msg"), ("U", "S", "9050", "msg")], gap=2.7, lift=.4) + "\\capt{Right ports, right order.}"),
    ("3. The port opens", talk([("U", "user", "person"), ("S", "server", "server")], [("U", "S", "port 22", "msgok")], gap=2.7) + "\\capt{Only for this user.}"),
    ("Weak point: replay", talk([("U", "attacker", "evil"), ("S", "server", "server")], [("U", "S", "7000, 1234, 9050", "msgbad")], gap=2.7, base=.62) + "\\capt{Who heard the knock can repeat it.}"),
])
p = "p"
OUT["09_mark"] = pic(host(0, 0, "evil", "attacker") + "".join(f"\\pic at ({2.6 * k},0){{router}};\\node[who] at ({2.6 * k},-.6){{R{k}}};\n" for k in (1, 2, 3)) + host(10.4, 0, "server", "victim", col="c-bad")
                     + "".join(f"\\draw[msgold] ({2.6 * k + .45:.2f},0)--({2.6 * k + 2.15:.2f},0);\n" for k in range(4))
                     + "\\node[small,text=c-now] at (2.6,.65){$p\\,(1-p)^2$};\\node[small,text=c-now] at (5.2,.65){$p\\,(1-p)$};\\node[small,text=c-now] at (7.8,.65){$p$};\n")

OUT["09_card"] = pic(
    "\\draw[line width=1.6pt,draw=c-mute!60] (-.4,0)--(5.0,0);\\draw[wire] (0,0)--(0,.38);\\pic at (0,.78){pc};\\draw[wire] (2.3,0)--(2.3,.36);\\pic at (2.3,.74){evil};\\draw[wire] (4.6,0)--(4.6,.4);\\pic at (4.6,.74){router};\n"
    + blocks([("frame", 1.1, FRM), ("IP", .7, IPC), ("TCP", .8, TCP), ("data", 1.1, APP), ("CRC", .8, FRM)], .05, -.95, .5) + "\\draw[msgbad] (2.0,1.1)--(.5,1.1);\\draw[msgbad] (2.6,1.1)--(4.15,1.1);\n")
