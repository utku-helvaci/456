"""The lists that hold the notes together: topics, extra problems, and where each exam question is answered."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

# file, folder, title, one line, picture on the home page, kind ("final" or "midterm")
TOPICS = [
    ("01_introduction", "01_Introduction", "Introduction to security", "CIA and AAA, attacks, access control lists, roles, Bell–LaPadula, passwords, first words of cryptography.", "01_card", "midterm"),
    ("02_physical_security", "02_Physical_Security", "Physical security", "How locks work and how they are opened, cards and QR codes, biometrics, password files with salt, ATMs.", "02_card", "midterm"),
    ("03_classical", "03_Classical_Encryption", "Classical encryption", "Caesar, key phrases, Hill cipher with every matrix, one-time pad, rail fence, columns, steganography.", "03_card", "midterm"),
    ("04_modular", "04_Modular_Arithmetic", "Modular arithmetic", "Calculating with rests: big powers, prime numbers, Euclid, inverses with every step, permutations.", "04_card", "midterm"),
    ("05_des", "05_DES", "DES: Data Encryption Standard", "One round with every bit, S-boxes, all round keys from the exams, decryption, the avalanche effect.", "05_card", "midterm"),
    ("06_rsa", "06_RSA", "RSA", "Two keys instead of one: key generation, encryption and decryption with every step, all exam examples.", "06_card", "midterm"),
    ("07_sha512", "07_SHA512", "SHA-512", "The fingerprint of a message: padding, the 80 rounds and the example “abc”, step by step.", "07_card", "final"),
    ("08_digital_signatures", "08_Digital_Signatures", "Digital signatures, certificates, TLS", "RSA signatures with every step, certificates, SSL and TLS, Diffie–Hellman, DSA.", "08_card", "final"),
    ("09_network_1", "09_Network_Security_1", "Network Security 1: Ethernet, ARP, IP, TCP", "Packets and layers, MAC addresses, CRC-32, ARP spoofing, IP, ping, traceroute, SYN flood.", "09_card", "final"),
    ("10_network_2", "10_Network_Security_2", "Network Security 2: DNS and Wi-Fi", "DNS step by step, cache poisoning, DNSSEC, WEP to WPA3, firewalls, tunnels, intrusion detection.", "10_card", "final"),
    ("11_finite_fields", "11_Finite_Fields", "Finite fields and polynomials", "The math inside AES and elliptic curves: GF(p), long division, GF(2³), bytes, inverses.", "11_card", "final"),
    ("12_aes", "12_AES", "Advanced Encryption Standard (AES)", "All four steps by hand, the S-box, MixColumns, key expansion, and one complete encryption.", "12_card", "final"),
    ("13_elliptic_curves", "13_Elliptic_Curves", "Elliptic curve cryptography (ECC)", "Adding points in pictures and with formulas, mod p and in GF(2⁴), key exchange, encryption, ECDSA.", "13_card", "final"),
    ("14_authentication", "14_Authentication", "Authentication procedures", "Passwords with and without protection, one-, two- and three-way authentication, one-time passwords.", "14_card", "final"),
    ("15_malware", "15_Malware", "Malicious software (malware)", "Viruses, worms, Trojan horses, rootkits, botnets, spyware: how they spread, hide and get caught.", "15_card", "final"),
    ("16_cybercrimes", "16_Cybercrimes", "Cybercrimes and Turkish law", "Articles 243, 244, 245 and 245/A: what is a crime, which penalty, and what counts as evidence.", "16_card", "final"),
]
FINAL = [t for t in TOPICS if t[5] == "final"]
MIDTERM = [t for t in TOPICS if t[5] == "midterm"]

# a remark for the website, over the pages of the topic (the PDF has it as \\topicnote)
NOTES = {
    2: ("Not in this year’s list of final topics.", "But question 12 of the final problem session (1 January 2026) asks about it, so read it once more before the final."),
    11: ("Is this in the final?", "It has no line of its own in the exam list. But AES is in the list, and question 4 of the final problem session asks one calculation with polynomials. Elliptic curves need it too."),
    16: ("There are no slides for this topic.", "The course page only links an article about the Turkish cybercrime laws. These notes retell it in short words and pictures. The exam questions here are our own."),
}

# extra = not in the lecture notes: single problems ("8.6"). They get the violet label in the PDFs and on the website.
EXTRA = ["8.7", "8.9", "10.1", "12.16", "13.1", "13.9", "13.12", "13.15", "13.16", "14.4", "14.5", "15.2", "15.3", "16.1"]

# The old papers: key (as in the grey source texts of the notes) -> (name, kind of the paper)
PAPERS = {
    "final session 2026": ("Final problem session, 1 January 2026", "final"),
    "final 2019": ("Final exam, 3 January 2019", "final"),
    "final 2018": ("Final exam, 5 January 2018", "final"),
    "midterm session": ("Midterm problem session, 27 October 2025", "midterm"),
    "midterm 2022": ("Midterm exam, December 2022", "midterm"),
    "midterm 2019": ("Midterm exam, 13 November 2019", "midterm"),
    "midterm 2018": ("Midterm exam, 28 November 2018", "midterm"),
}
# Where is an exam question answered?  (paper, question, what it asks, places)
# A place is a problem ("9.2") or an answer box in the part "Exam questions" of a topic ("9:Five-layer" = the box
# of topic 9 whose question has these words). No place = the question is not about the topics of these notes.
EXAMS = [
    ("final session 2026", "Q1", "Certificates and the certificate authority (CA)", ["8:What is a certificate", "8.4"]),
    ("final session 2026", "Q2", "TLS and SSL; Diffie–Hellman with an example", ["8:How does TLS extend", "8.6"]),
    ("final session 2026", "Q3", "DSA with an example", ["8:What is DSA", "8.8"]),
    ("final session 2026", "Q4", "AES: structure and all steps; polynomials over Z₆", ["12:AES structure", "12:Which transformations", "11.7"]),
    ("final session 2026", "Q5", "AES: key expansion", ["12:Expanded key generation", "12.15"]),
    ("final session 2026", "Q6", "Five layers, IP addresses, routers, packets", ["9:Five-layer"]),
    ("final session 2026", "Q7", "Ethernet, hubs, switches, MAC addresses", ["9:Ethernet, common bus", "9.1"]),
    ("final session 2026", "Q8", "Frames, CRC-32, ARP and ARP spoofing, IP spoofing", ["9:Ethernet frame structure", "9.2", "9.3"]),
    ("final session 2026", "Q9", "Wireless security, DNS, cache spoofing", ["10:Wireless security"]),
    ("final session 2026", "Q10", "Authentication: simple, X.509, one-time password, small number attack",
     ["14:How is a client authenticated in the simple", "14:Who is authenticated", "14:Lamport", "14:small number attack"]),
    ("final session 2026", "Q11", "Elliptic curves: groups, key exchange, encryption", ["13:Elliptic curve definition", "13.11", "13.13"]),
    ("final session 2026", "Q12", "Physical security (not in this year’s list of final topics)", ["2:What is physical security"]),
    ("final session 2026", "Q13", "Malicious software", ["15:Malicious software"]),
    ("final 2019", "Q1", "Insider attack and four counter-measures", ["15:What are the classes of intruders"]),
    ("final 2019", "Q2", "Hill cipher with a 3×3 key", ["3.10"]),
    ("final 2019", "Q3", "DES: which S-boxes are affected by S₃?", ["5.11"]),
    ("final 2019", "Q4", "11⁻¹ mod 122", ["4.9"]),
    ("final 2019", "Q5", "AES MixColumns: show that the element is {40}", ["12.11", "12:What is MixColumns"]),
    ("final 2019", "Q6", "RSA with N = 77 and M = 2", ["6.7"]),
    ("final 2019", "Q7", "Protected authentication with two functions", ["14.1"]),
    ("final 2019", "Q8", "MD5: calculate F(B, C, D)", ["14.6"]),
    ("final 2019", "Q9", "Anonymous protocol of electronic cash", []),
    ("final 2019", "Q10", "CRC-32: the first nLookupIndex", ["9.2"]),
    ("final 2018", "Q1", "Macro virus, Melissa", ["15.1"]),
    ("final 2018", "Q2", "Caesar cipher, PLAIN", ["3.1", "3:Why is the Caesar cipher"]),
    ("final 2018", "Q3", "Hill cipher with 27 symbols", ["3.11"]),
    ("final 2018", "Q4", "DES: permutation P", ["5.7"]),
    ("final 2018", "Q5", "Inverse of a permutation", ["4.12"]),
    ("final 2018", "Q6", "31³¹ mod 54", ["4.2"]),
    ("final 2018", "Q7", "gcd(12345, 678)", ["4.5"]),
    ("final 2018", "Q8", "Inverse of x⁶+x²+1 in GF(2⁸)", ["11.18"]),
    ("final 2018", "Q9", "AES MixColumns: show that the element is {37}", ["12.10"]),
    ("final 2018", "Q10", "RSA with N = 55 and M = 16", ["6.6"]),
    ("final 2018", "Q11", "Digital signature with RSA", ["8.1"]),
    ("final 2018", "Q12", "Lamport’s one-time password", ["14.2"]),
    ("final 2018", "Q13", "Electronic cash", []),
    ("final 2018", "Q14", "Group key exchange (Biswas)", []),
    ("final 2018", "Q15", "ARP and ARP spoofing", ["9:Ethernet frame structure", "9.3"]),
    ("midterm session", "Q1", "Confidentiality, integrity, availability", ["1:What are the requirements of confidentiality"]),
    ("midterm session", "Q2", "Assurance, authenticity, anonymity", ["1:What are the requirements of assurance"]),
    ("midterm session", "Q3", "Decipher the message of Kim Philby", ["3.6"]),
    ("midterm session", "Q4", "Access control matrix and lists", ["1:What is an access control matrix", "1.1"]),
    ("midterm session", "Q5", "Mandatory access control and its rules", ["1:What is the mandatory", "1.3"]),
    ("midterm session", "Q6", "Permutation of nine numbers", ["4.13"]),
    ("midterm session", "Q7", "DES encryption; why decryption works", ["5:How is DES encryption organized", "5:Why is decryption possible"]),
    ("midterm session", "Q8", "How S-boxes work", ["5:How do S-boxes work"]),
    ("midterm session", "Q9–Q10", "Middle bit and end bit", ["5:What is a middle bit"]),
    ("midterm session", "Q11", "DES round keys", ["5:How are the round keys"]),
    ("midterm session", "Q12", "RSA: modulus, totient, keys", ["6:RSA settings"]),
    ("midterm session", "Q13", "RSA encryption and decryption", ["6:RSA encryption and decryption", "6.1"]),
    ("midterm session", "Q14", "What the public key is used for", ["6:public key used for"]),
    ("midterm session", "Q15", "What the private key is used for", ["6:private key used for"]),
    ("midterm session", "Q16", "5⁻¹ mod 7, 5⁻¹ mod 8, 6⁻¹ mod 8", ["4.6"]),
    ("midterm session", "Q17", "21³⁷ mod 25", ["4.2"]),
    ("midterm session", "Q18", "Prime numbers, pseudocode of the test", ["4:What is a prime number", "4.3"]),
    ("midterm session", "Q19", "gcd and Euclid’s algorithm", ["4:How is it calculated", "4.4"]),
    ("midterm session", "Q20", "Relatively prime; gcd(123, 34)", ["4:What is relative primality", "4.5"]),
    ("midterm session", "Q21", "34⁻¹ mod 123", ["4.8"]),
    ("midterm session", "Q22", "SHA-512: padding, buffer, rounds", ["7:SHA-512 padding", "7:Buffer initialization", "7:Elementary function"]),
    ("midterm session", "Q23", "SHA-512: the words Wᵢ", ["7:How are the words", "7.3"]),
    ("midterm session", "Q24", "Certificates and the certificate authority (CA)", ["8:What is a certificate"]),
    ("midterm session", "Q25", "TLS and SSL; Diffie–Hellman", ["8:How does TLS extend"]),
    ("midterm session", "Q26", "DSA", ["8:What is DSA"]),
    ("midterm 2022", "Q1", "Availability", ["1:What is the availability"]),
    ("midterm 2022", "Q2", "Mandatory access control and its rules", ["1:What is the mandatory"]),
    ("midterm 2022", "Q3", "DES: PC-1", ["5.13"]),
    ("midterm 2022", "Q4", "{5a}·{7b} in GF(2⁸)", ["11.17"]),
    ("midterm 2019", "Q1", "Confidentiality, integrity, availability", ["1:What are the requirements of confidentiality"]),
    ("midterm 2019", "Q2", "Social engineering, quid pro quo", ["1:What is social engineering"]),
    ("midterm 2019", "Q3", "Hill cipher with 30 symbols", ["3.13"]),
    ("midterm 2019", "Q4", "DES: output of S₂ and its place after P", ["5.9"]),
    ("midterm 2018", "Q1", "Access control list", ["1.2"]),
    ("midterm 2018", "Q2", "Substitution with a key phrase", ["3.5"]),
    ("midterm 2018", "Q3", "Hill cipher with 29 symbols", ["3.12"]),
    ("midterm 2018", "Q4", "DES: the first round key", ["5.15"]),
    ("midterm 2018", "Q5", "DES: the output of the S-boxes", ["5.5"]),
    ("midterm 2018", "Q6", "131⁻¹ mod 200", ["4.10", "4:formula that defines"]),
    ("midterm 2018", "Q7", "AES: S-box entry (2,2)", ["12.5"]),
]


# ------------------------------------------------------------------ what stands in the .tex files
def group(t, i):
    """the text of the {group} that starts at or after place i, and the place behind it"""
    while t[i].isspace():
        i += 1
    assert t[i] == "{", t[max(0, i - 40):i + 40]
    depth, j = 0, i
    while True:
        if t[j] in "{}" and t[j - 1] != "\\":
            depth += 1 if t[j] == "{" else -1
        j += 1
        if not depth:
            return t[i + 1:j - 1], j


def commands(name, n, text):
    """all uses of \\name[..]{1}..{n}: list of ([arguments], start, end)"""
    out = []
    for m in re.finditer(r"\\" + name + r"(?=[\[{])", text):
        i = m.end()
        if text[i] == "[":
            i = text.index("]", i) + 1
        a = []
        for _ in range(n):
            g, i = group(text, i)
            a.append(g)
        out.append((a, m.start(), i))
    return out


SUP = dict(zip("0123456789-+=()nmkxi", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺⁼⁽⁾ⁿᵐᵏˣⁱ"))
SUB = dict(zip("0123456789-+aeijkmnpt", "₀₁₂₃₄₅₆₇₈₉₋₊ₐₑᵢⱼₖₘₙₚₜ"))
SIGNS = {"\\bmod": " mod ", "\\cdot": "·", "\\times": "×", "\\otimes": "⊗", "\\oplus": "⊕", "\\alpha": "α", "\\varphi": "φ", "\\lambda": "λ", "\\gcd": "gcd", "\\dots": "…",
         "\\neq": "≠", "\\ne": "≠", "\\to": "→", "\\,": " ", "\\enspace": " "}


def formula(s):
    """a small formula with real signs: 550^{-1}\\bmod1759 -> 550⁻¹ mod 1759;  X_A stays X_A"""
    s = re.sub(r"\\hex\{([^}]*)\}", r"\\{\1\\}", s)
    for a, b in SIGNS.items():
        s = re.sub(re.escape(a) + (r"(?![a-zA-Z])" if a[1].isalpha() else ""), b, s)
    s = re.sub(r"\^(?:\{([^}]*)\}|(.))", lambda m: "".join(SUP[c] for c in m[1] or m[2]), s)
    s = re.sub(r"_(?:\{([^}]*)\}|(.))", lambda m: "".join(SUB[c] for c in m[1] or m[2]) if all(c in SUB for c in m[1] or m[2]) else "_" + (m[1] or m[2]), s)
    return s.replace("-", "−").replace("=", " = ")


def words(s):
    """a LaTeX title as plain text with real signs, for the bookmarks of the PDF and for the website"""
    while "\\texorpdfstring" in s:
        i = s.index("\\texorpdfstring")
        a, j = group(s, i + len("\\texorpdfstring"))
        _, j = group(s, j)
        s = s[:i] + a + s[j:]
    s = re.sub(r"\\readlabel(\[[^]]*\])?", "", s)
    s = "".join(formula(part) if i % 2 else part for i, part in enumerate(re.split(r"(?<!\\)\$", s)))
    s = re.sub(r"\\textsuperscript\{([^}]*)\}", lambda m: "".join(SUP.get(c, c) for c in m[1].replace("−", "-")), s)
    s = re.sub(r"\\hex\{([^}]*)\}", r"\\{\1\\}", s)
    s = re.sub(r"\\(texttt|textbf|emph)\{([^}]*)\}", r"\2", s)
    for a, b in (("\\dots", "…"), ("\\{", "{"), ("\\}", "}"), ("{}", ""), ("\\,", " "), ("\\enspace", " "), ("\\ ", " "), ("\\%", "%"), ("\\_", "_"), ("~", " "),
                 ("---", "—"), ("--", "–"), ("``", "“"), ("''", "”"), ("'", "’")):
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\( ?(.*?) ?\)", r"(\1)", s)
    assert not re.search(r"\\|\$|\^", s), s
    return s


def tex(name):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in (HERE / f"{name}.tex").read_text(encoding="utf-8").splitlines())


TEXT = {int(t[0][:2]): tex(t[0]) for t in TOPICS}
PROBLEMS = {f"{no}.{k}": c for no, t in TEXT.items() for k, c in enumerate(commands("problem", 2, t), 1)}      # "9.2" -> ([title, source], start, end)
BOXES = {f"{no}.{k}": c for no, t in TEXT.items() for k, c in enumerate(commands("qa", 3, t), 1)}              # the same for the answer boxes


def outline(no):
    """headings, problems and answer boxes of a topic in their order: (kind, number, title, source, label "for reading")"""
    out, t, n = [], TEXT[no], {"section": 0, "subsection": 0, "problem": 0, "qa": 0}
    found = [(start, name, a) for name, k in (("section", 1), ("subsection", 1), ("problem", 2), ("qa", 3)) for a, start, _ in commands(name, k, t)]
    found += [(m.start(), "section", [m[1] or "Exam questions"]) for m in re.finditer(r"\\examsection(?:\[([^]]*)\])?", t)]
    for _, name, a in sorted(found):
        n[name] += 1
        label = re.search(r"\\readlabel(?:\[([^]]*)\])?", a[0])
        out.append((name, n[name], words(a[0]), words(a[1]) if len(a) > 1 else "", (label[1] or "for reading") if label else ""))
    return out


def place(target):
    """a place of EXAMS -> ("p" or "q", number of the topic, number, is it a final topic?)"""
    if ":" in target:
        no, words = target.split(":", 1)
        hits = [k for k, c in BOXES.items() if k.split(".")[0] == no and words in c[0][0]]
        assert len(hits) == 1, f"data.EXAMS: {target!r} fits {len(hits)} answer boxes"
        kind, key = "q", hits[0]
    else:
        assert target in PROBLEMS, f"data.EXAMS: there is no problem {target}"
        kind, key = "p", target
    topic, k = map(int, key.split("."))
    return kind, topic, k, topic in {int(t[0][:2]) for t in FINAL}
