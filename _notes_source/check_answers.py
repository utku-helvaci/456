#!/usr/bin/env python3
"""Checks the numbers of the notes a second time, in another way than the programs that draw the pictures:
with hashlib, zlib, pycryptodome, sympy and ipaddress, or by trying every possibility.

  typed(no, value, ..)   the value must stand in the green answer line of problem no
  shown(no, value, ..)   the value must stand somewhere in problem no (text or picture)
  asked(no, value, ..)   the value must stand in the question
  ok(condition, what)    everything else

It also checks the lists of data.py, the violet labels, every picture and every "Problem x.y" in the text.
Run:  python3 check_answers.py      (needs pycryptodome and sympy; the build stops if one thing is wrong)
"""
import hashlib
import ipaddress
import math
import random
import re
import sys
import zlib
from fractions import Fraction

from Crypto.Cipher import AES, DES
from sympy import Matrix, Poly, isprime, symbols
from sympy.ntheory.elliptic_curve import EllipticCurve
from sympy.ntheory.modular import crt

import algos as al
import data as da

errors, done = [], 0
random.seed(455)


def ok(cond, what):
    global done
    done += 1
    if not cond:
        errors.append(what)


# ------------------------------------------------------------------ what the reader sees
def expand(s):
    """the text of gen/NAME.tex in the place of \\fig{NAME}"""
    return re.sub(r"\\c?fig\{([^}]*)\}", lambda m: " " + expand((da.HERE / "gen" / f"{m[1]}.tex").read_text(encoding="utf-8")) + " ", s)


def plain(s):
    """without LaTeX commands, colour names and the places of the parts of a picture"""
    s = expand(s).replace("\\bmod", " mod ").replace("\\cdot", "*").replace("\\times", "*")
    s = re.sub(r"(at|--|\+\+|rectangle|grid|controls|and|\|-|-\||\]|;|\\draw|\\fill|\\path|\\node|\\pic)\s*\(-?[\d.]+\s*,\s*-?[\d.]+\)", " ", s)
    s = re.sub(r"\\(begin|end|textcolor|colorbox|color)\{[^}]*\}", " ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?|\\.", " ", s)
    return re.sub(r"\s+", " ", re.sub(r"[{}$~&]", " ", s)).lower()


BODY, ANSWER, QUESTION = {}, {}, {k: plain(c[0][0]) for k, c in da.PROBLEMS.items()}
_keys = list(da.PROBLEMS)
for _k, _next in zip(_keys, _keys[1:] + [None]):
    _no = int(_k.split(".")[0])
    _t = da.TEXT[_no]
    _start = da.PROBLEMS[_k][2]
    _end = da.PROBLEMS[_next][1] if _next and _next.split(".")[0] == str(_no) else len(_t)
    _body = re.split(r"\\examsection", _t[_start:_end])[0]
    BODY[_k] = plain(_body)
    ANSWER[_k] = plain(" ; ".join(c[0][0] for c in da.commands("answer", 1, _body)))


def has(text, value):
    v = re.sub(r"\s+", "", str(value).lower())
    pattern = r"\s*".join(re.escape(c) for c in v)
    return re.search(("(?<![0-9a-z])" if v[0].isalnum() else "") + pattern + ("(?![0-9a-z])" if v[-1].isalnum() else ""), text) is not None


def typed(no, *values):
    for v in values:
        ok(has(ANSWER[no], v), f"problem {no}: {v} is not in the answer: {ANSWER[no][:150]}")


def asked(no, *values):
    for v in values:
        ok(has(QUESTION[no], v), f"problem {no}: {v} is not in the question: {QUESTION[no][:150]}")


def shown(no, *values):
    for v in values:
        ok(has(BODY[no], v), f"problem {no}: {v} is not in the text or the pictures")


# the numbers of the questions, copied once more from the exams, problem sessions, slides and handouts
for no, line in {
    "3.11": "PLA | 27", "3.12": "Hello, World!", "3.13": "Good morning, guys!", "3.16": "4 3 1 2 5 6 7",
    "4.1": "5^40 mod 7 | 17^35 mod 19", "4.2": "31^31 mod 54 | 21^37 mod 25", "4.4": "(1970,1066)", "4.5": "(12345,678) | (123,34)", "4.6": "5^-1 mod 7 | 5^-1 mod 8 | 6^-1 mod 8",
    "4.7": "20^-1 mod 73", "4.8": "34^-1 mod 123", "4.9": "11^-1 mod 122", "4.10": "131^-1 mod 200", "4.11": "550^-1 mod 1759", "4.12": "(1,3,5,2,4)", "4.13": "P = (159742638) | P(578632149)",
    "5.1": "02468aceeca86420", "5.2": "0xabcdef9a", "5.3": "0x12345678 | bit 27", "5.4": "S_1(101110) | S_1(011001) | S_4(011001)", "5.5": "0x12dcbd560abc | S_2", "5.6": "0x0123456789abcdef",
    "5.7": "0xACDBFA49", "5.9": "0x56234112abcd | S_2", "5.10": "02468aceeca86420 | 0f1571c947d9e859", "5.11": "S_3", "5.12": "bccee66789992222", "5.13": "0xabcdeffedcba0110",
    "5.14": "0x12344321acddca", "5.15": "0x12bcde8932781121",
    "6.1": "p = 7 | q = 13 | e = 5 | M = 2", "6.2": "M = 5", "6.3": "d = 29 | e = 5", "6.4": "p = 17 | q = 11 | e = 7 | M = 88", "6.5": "p = 11 | q = 5", "6.6": "N = 55 | M = 16", "6.7": "N = 77 | M = 2",
    "6.8": "[15,20] | M = 11",
    "8.1": "M = 16 | N = 55 | x mod 11", "8.2": "M = 4 | N = 65 | (3x+7) mod 11", "8.3": "M = 28 | p = 17 | q = 19 | x mod 5", "8.5": "K = 12 | N = 55", "8.6": "q = 353 | = 3 | X_A = 97 | X_B = 233",
    "8.7": "q = 11 | = 2", "8.8": "p = 11 | q = 5 | h = 3 | x = 3 | k = 2 | H(M) = 4", "8.9": "p = 23 | q = 11 | h = 2 | x = 6 | k = 3 | H(M) = 9",
    "9.2": "123", "9.4": "192.168.1.100 | 255.255.255.0", "10.1": "99",
    "11.2": "550^-1 mod 1759", "11.3": "20^-1 mod 73", "11.4": "123^-1 mod 321", "11.5": "x^3+x^2+2 | x^2-x+1", "11.6": "x^7+x^5+x^4+x^3+x+1 | x^3+x+1", "11.7": "(x^2+3x+1)(x^4-2x^3+2) mod (x^5+2x+1) | Z_6",
    "11.9": "x^6+x^5+x^4+x^3+x^2+x+1 | x^4+x^2+x+1", "11.14": "57 | 83", "11.15": "26 | 9E", "11.17": "5A | 7B", "11.18": "x^6+x^2+1 = 45", "11.19": "x^7+x+1 = 83",
    "12.1": "S(95) | S(AB)", "12.2": "S(95) = 2A", "12.4": "S(37)", "12.5": "(2,2)", "12.6": "25", "12.7": "32 | 63", "12.8": "(2A)", "12.10": "87, 6E, 46, A6", "12.11": "40",
    "12.13": "47, 37, 94, ED | 87", "12.14": "AB | CD",
    "13.2": "(9,7) | E_23(1,1)", "13.4": "(13,7)", "13.5": "(3,10) | (9,7) | E_23(1,1)", "13.6": "(3,10)", "13.7": "(g^5,g^3) | y^2+xy = x^3+g^4x^2+1", "13.8": "(g^5,g^3)", "13.9": "(g^5,g^3) | (g^9,g^13)",
    "13.10": "(4,5) | (16,5) | E_23(9,17)", "13.11": "x^3-4 mod 211 | G = (2,2) | n_A = 121 | n_B = 203", "13.12": "E_23(9,17) | G = (16,5) | n_A = 3 | n_B = 5",
    "13.13": "(112,26) | x^3-4 mod 257 | G = (2,2) | n_B = 101 | k = 41", "13.14": "E_751(-1,188) | G = (0,376) | P_m = (562,201) | k = 386 | P_B = (201,5)",
    "13.15": "E_23(9,17) | G = (16,5) | n_B = 5 | P_m = (20,20) | k = 3", "13.16": "z = 100 | x^3-4 mod 211 | G = (2,2) | n = 241 | d_A = 121 | k = 57",
    "14.2": "N = 6 | (3x+4)^2 mod 19 | p_0 = 2", "14.3": "N = 6 | (3x+2)^3 mod 13 | p_0 = 1", "14.6": "B = 11010 | C = 00101 | D = 11101",
}.items():
    asked(no, *line.split(" | "))

# ------------------------------------------------------------------ 01 and 03: old ciphers
A = "abcdefghijklmnopqrstuvwxyz"


def shift(t, k):
    return "".join(chr((ord(c) - 97 + k) % 26 + 97) if c.isalpha() else c for c in t.lower())


typed("1.4", shift("Mathematically give each letter a number", 5))
typed("3.1", shift("plain", 3))

CIPHER_E = "UZQSOVUOHXMOPVGPOZPEVSGZWSZOPFPESXUDBMETSXAIZVUEPHZHMDZSHZOWSFPAPPDTSVPQUZWYMXUZUHSXEPYEPOPDZSZUFPOMBZWPFUPZHMDJUDTMOHMQ"
PLAIN_E = "itwasdisclosedyesterdaythatseveralinformalbutdirectcontactshavebeenmadewithpoliticalrepresentativesofthevietconginmoscow"
pairs = set(zip(CIPHER_E, PLAIN_E))
ok(len(CIPHER_E) == len(PLAIN_E) and len({a for a, _ in pairs}) == len(pairs) == len({b for _, b in pairs}), "3.2: is a substitution")
ok(sorted(set(CIPHER_E), key=CIPHER_E.count)[-2:] == ["Z", "P"] and {("P", "e"), ("Z", "t")} <= pairs, "3.2: P = e and Z = t")
shown("3.2", CIPHER_E.count("P"), CIPHER_E.count("Z"))


def key_row(phrase):
    """the letters sorted by their first place in the phrase; missing letters come last, in the order of the alphabet"""
    phrase = phrase.lower()
    return "".join(sorted(A, key=lambda c: phrase.find(c) if c in phrase else 1000 + ord(c)))


def key_phrase(phrase, text):
    return text.lower().translate(str.maketrans(A, key_row(phrase)))


typed("3.3", key_phrase("Pierre discusses weeks with an artificial intelligence and ends his life", "Pierre"), "lwdbbd")
typed("3.4", key_phrase("What are the computer virus phases for execution", "November"), "sfkrihrb")
typed("3.5", key_phrase("MPs to vote on May's Brexit deal on 11 December", "Software Security"), "gdvhqmfo gosjfahw")
snow = key_row("The snow lay thick on the steps and the snowflakes driven by the wind looked black in the highlights of the cars")
typed("3.6", "SIDKHKDM AF HCRKIABIE".lower().translate(str.maketrans(A, snow)), "SHIMC KD LFEAILA".lower().translate(str.maketrans(A, snow)))
shown("3.6", "SIDKHKDM".lower().translate(str.maketrans(snow, A)))                                      # the wrong way round

K3 = Matrix([[17, 17, 5], [21, 18, 21], [2, 2, 19]])


def hill(text, K, symbols_, size=None):
    """C = K P mod n, all blocks at once with sympy; and back with the inverse key"""
    n, m = len(symbols_), K.rows
    P = Matrix(m, len(text) // m, lambda r, c: symbols_.index(text[c * m + r]))
    C = (K * P).applyfunc(lambda v: v % n)
    back = (K.inv_mod(n) * C).applyfunc(lambda v: v % n)
    ok(back == P, f"Hill cipher, back to {text}")
    return "".join(symbols_[C[r, c]] for c in range(C.cols) for r in range(m))


typed("3.8", hill("paymoremoney", K3, A))
KI = K3.inv_mod(26)
ok((K3 * KI).applyfunc(lambda v: v % 26) == Matrix.eye(3), "3.8: inverse key")
shown("3.8", *[f"{KI[r, 0]} {KI[r, 1]} {KI[r, 2]}" for r in range(3)])
X, Y = Matrix([[5, 8], [17, 3]]), Matrix([[15, 2], [16, 5]])                                           # fr id -> PQ CF
KF = (Y * X.inv_mod(26)).applyfunc(lambda v: v % 26)
ok(hill("friday", KF, A) == "pqcfku", "3.9: friday -> PQCFKU")
typed("3.9", f"{KF[0, 0]} {KF[0, 1]} {KF[1, 0]} {KF[1, 1]}")
XI = X.inv_mod(26)
shown("3.7", f"{XI[0, 0]} {XI[0, 1]}", f"{XI[1, 0]} {XI[1, 1]}")
typed("3.10", hill("key", K3, A))
typed("3.11", hill("pla ", Matrix([[1, 2], [3, 4]]), A + " "))
typed("3.12", hill("he", Matrix([[1, 2], [3, 4]]), A + " ,!"))
typed("3.13", hill("go", Matrix([[1, 2], [3, 5]]), A + " ,!."))
for key, text in (("pxlmvmsydofuyrvzwc tnlebnecvgdupahfzzlmnyih", "mr mustard with the candlestick in the hall"),
                  ("pftgpmiydgaxgoufhklllmhsqdqogtewbqfgyovuhwt", "miss scarlet with the knife in the library ")):
    s = A + " "
    ok("".join(s[(s.index(p) + s.index(k)) % 27] for p, k in zip(text, key)) == "ankyodkyurepfjbyojdsplreyiunofdoiuerfpluyts", f"3.14: {text}")
    ok(len(text) == 43 and has(BODY["3.14"], text), f"3.14: {text} is shown")
rail = ["", ""]
for i, c in enumerate("meetmeafterthetogaparty"):                                                      # walk down and up
    rail[i % 2] += c
typed("3.15", rail[0] + rail[1])
grid = [("attackpostponeduntiltwoamxyz"[7 * r:7 * r + 7]) for r in range(4)]
typed("3.16", "".join(grid[r]["4312567".index(k)] for k in "1234567" for r in range(4)))
steg = "Apparently neutral's protest is thoroughly discounted and ignored. Isman hard hit. Blockade issue affects pretext for embargo on by-products, ejecting suets and vegetable oils."
typed("3.17", "Pershing sails from NY June I", "(I = 1)")
ok("".join(w[1] for w in steg.split()) == "pershing sails from ny june i".replace(" ", ""), "3.17: second letters")
typed("3.18", " ".join(f"{ord('A'):08b}"), "4 of 64 bits", "= A")


# ------------------------------------------------------------------ 04: modular arithmetic
def slow_pow(b, e, n):
    r = 1
    for _ in range(e):
        r = r * b % n
    return r


for no, b, e, n in (("4.1", 5, 40, 7), ("4.1", 17, 35, 19), ("4.2", 31, 31, 54), ("4.2", 21, 37, 25)):
    shown(no, f"{b}^{e} mod {n} = {slow_pow(b, e, n)}")
for a, b, no in ((1970, 1066, "4.4"), (45, 10, "4.5"), (412, 260, "4.5"), (12345, 678, "4.5"), (3768, 1701, "4.5"), (123, 34, "4.5"), (103, 24, "4.5")):
    common = max(d for d in range(1, min(a, b) + 1) if a % d == b % d == 0)                             # try all divisors
    ok(al.euclid(a, b)[0] == common, f"gcd({a},{b})")
    shown(no, f"({a},{b})")
typed("4.4", max(d for d in range(1, 1067) if 1970 % d == 1066 % d == 0))


def slow_inverse(b, m):
    hits = [x for x in range(1, m) if b * x % m == 1]
    return hits[0] if hits else None


ok((slow_inverse(5, 7), slow_inverse(5, 8), slow_inverse(6, 8)) == (3, 5, None), "4.6")
for no, b, m in (("4.7", 20, 73), ("4.8", 34, 123), ("4.9", 11, 122), ("4.10", 131, 200), ("4.11", 550, 1759), ("11.2", 550, 1759), ("11.3", 20, 73)):
    typed(no, f"{b}^-1 mod {m} =", slow_inverse(b, m))
ok(slow_inverse(123, 321) is None, "11.4: no inverse")
typed("11.4", "123^-1 mod 321", f"= {math.gcd(123, 321)}")


def inverse_perm(p):
    return tuple(p.index(v) + 1 for v in range(1, len(p) + 1))


fmt = lambda p, sep="": "(" + sep.join(map(str, p)) + ")"
typed("4.12", "p^-1 = " + fmt(inverse_perm((1, 3, 5, 2, 4)), ","))
P9, x9 = (1, 5, 9, 7, 4, 2, 6, 3, 8), (5, 7, 8, 6, 3, 2, 1, 4, 9)
y9 = tuple(x9[i - 1] for i in P9)
typed("4.13", f"P{fmt(x9)} = {fmt(y9)}", f"P^-1 = {fmt(inverse_perm(P9))}")
ok(tuple(y9[i - 1] for i in inverse_perm(P9)) == x9, "4.13: back")
for n in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
    ok(isprime(n), f"{n} is prime")

# ------------------------------------------------------------------ 05: DES (the tables are right, because whole blocks fit to a library)
for _ in range(200):
    key, block = random.randbytes(8), random.randbytes(8)
    c = DES.new(key, DES.MODE_ECB).encrypt(block)
    ok(al.des_encrypt(block.hex(), key.hex())[0] == c.hex() and al.des_encrypt(c.hex(), key.hex(), decrypt=True)[0] == block.hex(), "DES against pycryptodome")


def take(value, table):
    """a permutation of a hex number, done with strings"""
    b = bin(int("1" + value, 16))[3:]
    return "".join(b[i - 1] for i in table)


def hexa(b):
    return f"{int(b, 2):0{len(b) // 4}x}"


def sboxes(h12):
    b = bin(int("1" + h12, 16))[3:]
    return "".join(f"{al.DES_S[i][int(b[6 * i] + b[6 * i + 5], 2)][int(b[6 * i + 1:6 * i + 5], 2)]:04b}" for i in range(8))


def first_key(k, start=None):
    cd = take(k, al.DES_PC1) if start is None else bin(int("1" + start, 16))[3:]
    cd = cd[1:28] + cd[0] + cd[29:] + cd[28]
    return hexa("".join(cd[i - 1] for i in al.DES_PC2))


ip = hexa(take("02468aceeca86420", al.DES_IP))
typed("5.1", f"L_0 = {ip[:8]} (rows 1--4)", f"R_0 = {ip[8:]} (rows 5--8)")
typed("5.2", "0x" + hexa(take("abcdef9a", al.DES_E)))
typed("5.3", f"Bit 27 after E is bit {al.DES_E[26]} of the right half: {take('12345678', al.DES_E)[26]}")
s1, s4 = al.DES_S[0], al.DES_S[3]
typed("5.4", f"{s1[0b10][0b0111]:04b}", f"{s1[0b01][0b1100]:04b}", f"{s4[0b01][0b1100]:04b}")
out6 = sboxes("12dcbd560abc")
typed("5.5", " ".join(out6[i:i + 4] for i in range(0, 32, 4)) + " = 0x" + hexa(out6), f"S_2(101101) = {int(out6[4:8], 2)} = {out6[4:8]}")
ok(f"{0x12dcbd560abc:048b}"[6:12] == "101101", "5.5: the bits of S2")
e5 = take("89abcdef", al.DES_E)
v5 = al.DES_S[0][int(e5[0] + e5[5], 2)][int(e5[1:5], 2)]
typed("5.6", f"S_1({e5[:6]}) = {v5} = {v5:04b}", "Bits 1--4 go to S_1", "bit 4 also to S_2", "bit 1 also to S_8")
ok([sorted({k // 6 + 1 for k, v in enumerate(al.DES_E) if v == b}) for b in (1, 2, 3, 4)] == [[1, 8], [1], [1], [1, 2]], "5.6: the first four bits")
typed("5.7", "0x" + hexa(take("ACDBFA49", al.DES_P)))
typed("5.8", "0x" + hexa(out6), "0x" + hexa(take(hexa(out6), al.DES_P)))
out9 = sboxes("56234112abcd")
typed("5.9", f"{int(out9[4:8], 2)} = {out9[4:8]}", f"place {al.DES_P.index(5) + 1}")
k1 = first_key("0f1571c947d9e859")
f1 = take(hexa(sboxes(f"{int(take(ip[8:], al.DES_E), 2) ^ int(k1, 16):012x}")), al.DES_P)
typed("5.10", f"L_1 = R_0 = {ip[8:]}", f"R_1 = {int(ip[:8], 16) ^ int(f1, 2):08x}")
to = {al.DES_P.index(b) + 1 for b in (9, 10, 11, 12)}                                                   # the places of the 4 bits of S3 after P
boxes = {k // 6 + 1 for k, v in enumerate(al.DES_E) if v in to}
ok(boxes == {2, 4, 5, 6, 7, 8}, "5.11")
typed("5.11", *[f"S_{b}" for b in boxes], "S_7 (bit 9)", "S_5 (bit 10)", "S_8 (bit 11)", "S_2 (bit 12)")
ok([sorted({k // 6 + 1 for k, v in enumerate(al.DES_E) if v == al.DES_P.index(b) + 1}) for b in (9, 10, 11, 12)] == [[6, 7], [4, 5], [8], [2]], "5.11: every bit")
typed("5.12", "K_1 = 0x" + first_key("bccee66789992222"))
typed("5.13", "0x" + hexa(take("abcdeffedcba0110", al.DES_PC1)))
typed("5.14", "K_1 = 0x" + first_key(None, "12344321acddca"))
typed("5.15", "K_1 = 0x" + first_key("12bcde8932781121"))


# ------------------------------------------------------------------ 06 and 08: RSA, signatures, Diffie-Hellman, DSA
def rsa(p, q, e, M):
    """the private key by trying all numbers, C and M with plain multiplication"""
    ok(isprime(p) and isprime(q) and math.gcd(e, (p - 1) * (q - 1)) == 1, f"RSA {p} {q} {e}: allowed")
    d = slow_inverse(e, (p - 1) * (q - 1))
    C = slow_pow(M, e, p * q)
    ok(slow_pow(C, d, p * q) == M, f"RSA {p} {q} {e} {M}: back")
    return d, C


d, C = rsa(7, 13, 5, 2)
typed("6.1", f"C = {C}", "M = 2")
shown("6.1", d)
d, C = rsa(7, 13, 5, 5)
shown("6.2", f"5^5 mod 91 = {C}", f"{C}^{d} mod 91 = 5")
d, C = rsa(7, 13, 29, 2)
ok(d == 5, "6.3")
shown("6.3", f"mod 91 = {C}")
d, C = rsa(17, 11, 7, 88)
typed("6.4", f"d = {d}", f"C = {C}", "M = 88")
typed("6.5", "(7,55)", f"({rsa(11, 5, 7, 2)[0]},55)")
d, C = rsa(11, 5, 3, 16)
typed("6.6", f"16^3 mod 55 = {C}", f"{C}^{d} mod 55 = 16")
d, C = rsa(11, 7, 7, 2)
typed("6.7", "p = 11", "q = 7", "= 60", "e = 7", f"d = {d}", f"C = {C}", "back: 2")
d, C = rsa(17, 19, 173, 11)
typed("6.8", f"11^173 mod 323 = {C}", f"{C}^{d} mod 323 = 11")


def sign(p, q, private, h, M):
    N, public = p * q, slow_inverse(private, (p - 1) * (q - 1))
    S = slow_pow(h(M), private, N)
    ok(slow_pow(S, public, N) == h(M), f"signature of {M}: check")
    return S, h(M)


for no, p, q, private, h, M in (("8.1", 11, 5, 3, lambda x: x % 11, 16), ("8.2", 13, 5, 29, lambda x: (3 * x + 7) % 11, 4), ("8.3", 17, 19, 5, lambda x: x % 5, 28)):
    S, hv = sign(p, q, private, h, M)
    typed(no, f"signature of M = {M} is S = {S}", f"{hv} = h({M})")
d, C = rsa(11, 5, 23, 12)
typed("8.5", f"K' = {C}", f"{C}^{d} mod 55 = 12")


def dh(q, a, xa, xb):
    ok(len({slow_pow(a, k, q) for k in range(1, q)}) == q - 1, f"{a} is a primitive root of {q}")
    ya, yb = slow_pow(a, xa, q), slow_pow(a, xb, q)
    ok(slow_pow(yb, xa, q) == slow_pow(ya, xb, q), "Diffie-Hellman: same key")
    return ya, yb, slow_pow(yb, xa, q)


ya, yb, K = dh(353, 3, 97, 233)
typed("8.6", f"Y_A = {ya}", f"Y_B = {yb}", f"K = {K}")
ya, yb, K = dh(11, 2, 4, 7)
shown("8.7", "X_A = 4", "X_B = 7")
typed("8.7", f"Y_A = {ya}", f"Y_B = {yb}", f"K = {K}")


def dsa(p, q, h, x, k, H):
    ok(isprime(p) and isprime(q) and (p - 1) % q == 0, "DSA: p and q")
    g = slow_pow(h, (p - 1) // q, p)
    y = slow_pow(g, x, p)
    r = slow_pow(g, k, p) % q
    s = next(s for s in range(1, q) if s * k % q == (H + x * r) % q)                                    # s k = H + x r
    w = slow_inverse(s, q)
    v = slow_pow(g, H * w % q, p) * slow_pow(y, r * w % q, p) % p % q
    ok(v == r, "DSA: v = r")
    return g, y, r, s, v


g, y, r, s, v = dsa(11, 5, 3, 3, 2, 4)
typed("8.8", f"({r},{s})", f"v = {v}")
shown("8.8", g, y)
g, y, r, s, v = dsa(23, 11, 2, 6, 3, 9)
typed("8.9", f"({r},{s})")
shown("8.9", g, y)

# ------------------------------------------------------------------ 07: SHA-512
for _ in range(150):
    m = random.randbytes(random.randrange(0, 400))
    ok(al.sha512_trace(m)["digest"] == hashlib.sha512(m).hexdigest(), "SHA-512 against hashlib")
abc, cbc = (int(hashlib.sha512(t).hexdigest(), 16) for t in (b"abc", b"cbc"))
typed("7.5", f"{abc:0128x}")
typed("7.6", f"{(abc ^ cbc).bit_count()} of 512 bits")
for L in range(0, 3000, 8):
    p, total, blocks = al.sha_padding(L)
    ok(1 <= p <= 1024 and (L + p) % 1024 == 896 and total == L + p + 128 == 1024 * blocks, f"SHA-512 padding for {L} bits")
W = [int.from_bytes((b"abc\x80" + bytes(123) + b"\x18")[8 * t:8 * t + 8], "big") for t in range(16)]
rot = lambda x, n: int((f"{x:064b}"[-n:] + f"{x:064b}"[:-n]), 2)
for t in range(16, 20):
    W.append((W[t - 16] + (rot(W[t - 15], 1) ^ rot(W[t - 15], 8) ^ W[t - 15] >> 7) + W[t - 7] + (rot(W[t - 2], 19) ^ rot(W[t - 2], 61) ^ W[t - 2] >> 6)) % 2 ** 64)
ok(W == al.sha512_trace(b"abc")["blocks"][0]["W"][:20], "7.3: new words")
shown("7.3", f"{W[16]:016x}", f"{W[17]:016x}")

# ------------------------------------------------------------------ 09, 10: networks
for _ in range(150):
    m = random.randbytes(random.randrange(1, 60))
    ok(al.crc32_trace(m)[0] == zlib.crc32(m), "CRC-32 against zlib")
index = (0xFFFFFFFF & 0xFF) ^ 123
typed("9.2", f"{index:X} = {index}")
net = ipaddress.ip_network("192.168.1.100/255.255.255.0", strict=False)
host = ipaddress.ip_address(int(ipaddress.ip_address("192.168.1.100")) - int(net.network_address))
typed("9.4", net.network_address, host)
ok(net.num_addresses - 2 == 254 and has(BODY["9.4"], "254"), "9.4: usable addresses")
right, false = Fraction(99, 100) * 100, Fraction(1, 100) * (10 ** 6 - 100)
typed("10.1", f"about {round(100 * right / (right + false))}%".replace("%", ""))
shown("10.1", right, false)


# ------------------------------------------------------------------ 11: finite fields
def compose(p, q):
    """first q, then p"""
    return tuple(p[q[i] - 1] for i in range(3))


words = {fmt(a): a for a in ((2, 1, 3), (1, 3, 2), (3, 2, 1), (2, 3, 1), (3, 1, 2))}
ok(compose((2, 1, 3), (1, 3, 2)) != compose((1, 3, 2), (2, 1, 3)), "11.1: not abelian")
rules = [f for f in (compose, lambda p, q: compose(q, p)) if f((2, 1, 3), (1, 3, 2)) == (3, 1, 2) and f((3, 2, 1), (1, 3, 2)) == (2, 3, 1)]
ok(len(rules) == 1 and rules[0]((2, 3, 1), (3, 1, 2)) == (1, 2, 3), "11.1: products and inverse")
typed("11.1", "(213)(132)=(312)", "(321)(132)=(231)", "(231)^-1=(312)")

x = symbols("x")


def poly(s, n):
    """'x^3+x+1' -> list of coefficients mod n, lowest first"""
    p = Poly(re.sub(r"(\d)x", r"\1*x", s.replace("^", "**")), x)
    return [int(c) % n for c in reversed(p.all_coeffs())]


def show_poly(c):
    out = []
    for k in range(len(c) - 1, -1, -1):
        if c[k]:
            out.append((("" if c[k] == 1 and k else str(c[k])) + ("" if k == 0 else "x" if k == 1 else f"x^{k}")))
    return "+".join(out) or "0"


def mul_mod(a, b, m, n):
    """multiply everything, then take away m again and again (m starts with 1)"""
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] = (out[i + j] + u * v) % n
    while len(out) >= len(m):
        top = out[-1]
        for i, v in enumerate(reversed(m)):
            out[-1 - i] = (out[-1 - i] - top * v) % n
        out.pop()
    return out


typed("11.7", show_poly(mul_mod(poly("x^2+3x+1", 6), poly("x^4-2x^3+2", 6), poly("x^5+2x+1", 6), 6)))
f, g = Poly(x ** 3 + x ** 2 + 2), Poly(x ** 2 - x + 1)
q, r = f.div(g)
ok((f + g, f - g, f * g, q, r) == (Poly(x ** 3 + 2 * x ** 2 - x + 3), Poly(x ** 3 + x + 1), Poly(x ** 5 + 3 * x ** 2 - 2 * x + 2), Poly(x + 2), Poly(x, x)), "11.5")
shown("11.5", "x^3+2x^2-x+3", "x^3+x+1", "x^5+3x^2-2x+2")
f, g = Poly(x ** 7 + x ** 5 + x ** 4 + x ** 3 + x + 1, x, modulus=2), Poly(x ** 3 + x + 1, x, modulus=2)
q, r = f.div(g)
ok(r.is_zero and show_poly([int(c) % 2 for c in reversed(q.all_coeffs())]) == "x^4+1", "11.6")
shown("11.6", "x^4+1", show_poly([int(c) % 2 for c in reversed((f * g).all_coeffs())]))
gc = Poly(x ** 6 + x ** 5 + x ** 4 + x ** 3 + x ** 2 + x + 1, x, modulus=2).gcd(Poly(x ** 4 + x ** 2 + x + 1, x, modulus=2))
typed("11.9", show_poly([int(c) % 2 for c in reversed(gc.all_coeffs())]))
ok(Poly(x ** 4 + 5 * x ** 2 + 4, x, modulus=7) == Poly((x ** 2 + 1) * (x ** 2 + 4), x, modulus=7), "11.8: over Z7")
ok(Poly(x ** 5 + x ** 3 + x ** 2 + 1, x, modulus=2) == Poly((x ** 2 + 1) * (x ** 3 + 1), x, modulus=2), "11.8: over Z2")


def gf(a, b, m):
    """product in GF(2^n): the numbers without carry, then the rest"""
    r = 0
    for i in range(b.bit_length()):
        r ^= (a << i) * (b >> i & 1)
    while r.bit_length() >= m.bit_length():
        r ^= m << r.bit_length() - m.bit_length()
    return r


def gf_inverse(a, m):
    return next(b for b in range(1, 1 << m.bit_length() - 1) if gf(a, b, m) == 1)


def bits_poly(v):
    return show_poly([v >> k & 1 for k in range(v.bit_length())])


ok(all(al.gmul(a, b) == gf(a, b, 0x11B) for a in range(256) for b in range(256)), "all products of GF(2^8)")
ok(all(al.ginv(a) == gf_inverse(a, 0x11B) for a in range(1, 256)), "all inverses of GF(2^8)")
ok(all(al.gmul(a, b, 0b1011) == gf(a, b, 0b1011) for a in range(8) for b in range(8)), "all products of GF(2^3)")
typed("11.12", "4^-1 =", f"{gf_inverse(4, 11):03b} = {gf_inverse(4, 11)}", bits_poly(gf_inverse(4, 11)))
ok(gf(2, 5, 11) == 1, "11.13")
typed("11.13", "5^-1 =", f"{gf_inverse(5, 11):03b} = {gf_inverse(5, 11)}")
typed("11.14", f"{0x57 ^ 0x83:02X}", bits_poly(0x57 ^ 0x83))
for no, a, b in (("11.15", 0x26, 0x9E), ("11.17", 0x5A, 0x7B)):
    typed(no, f"{gf(a, b, 0x11B):02X}", bits_poly(gf(a, b, 0x11B)))
shown("11.16", f"{gf(0x26, 0x9E, 0x11B):02X}")
for no, a in (("11.18", 0x45), ("11.19", 0x83)):
    typed(no, f"({bits_poly(a)})^-1 = {bits_poly(gf_inverse(a, 0x11B))} = {gf_inverse(a, 0x11B):02X}")

# ------------------------------------------------------------------ 12: AES
for _ in range(200):
    key, block = random.randbytes(16), random.randbytes(16)
    ok(al.unstate(al.aes_trace(block.hex(), key.hex())[1][-1]["end"]).replace(" ", "").lower() == AES.new(key, AES.MODE_ECB).encrypt(block).hex(), "AES against pycryptodome")
rol = lambda b, n: (b << n | b >> 8 - n) & 255
affine = lambda b: b ^ rol(b, 1) ^ rol(b, 2) ^ rol(b, 3) ^ rol(b, 4) ^ 0x63
SB = [affine(gf_inverse(a, 0x11B) if a else 0) for a in range(256)]
ok(SB == al.SBOX and [SB[v] for v in al.INV_SBOX] == list(range(256)), "S-box in a second way")
shown("12.1", f"{SB[0x95]:02X}", f"{SB[0xAB]:02X}", f"{SB.index(0xAB):02X}")
by = lambda v: f"{v:08b} = {v:02X}"
typed("12.2", f"95^-1 = {bits_poly(gf_inverse(0x95, 0x11B))} = {by(gf_inverse(0x95, 0x11B))}")
typed("12.3", f"S(95) = {by(SB[0x95])}")
typed("12.4", "S(37) = b'_7", by(SB[0x37]))
typed("12.5", f"S(22) = {by(SB[0x22])}")
shown("12.5", f"{gf_inverse(0x22, 0x11B):02X}")
typed("12.6", f"25^-1 = {bits_poly(gf_inverse(0x25, 0x11B))} = {by(gf_inverse(0x25, 0x11B))}")
typed("12.7", f"{affine(0x32):02X}")
shown("12.7", f"{SB[0x32]:02X}", f"{gf_inverse(0x32, 0x11B):02X}")
typed("12.8", f"S-1(2A) = {SB.index(0x2A):02X}", f"{gf_inverse(SB.index(0x2A), 0x11B):02X}^-1 = {SB.index(0x2A):02X}")
MIX, IMIX = (2, 3, 1, 1), (14, 11, 13, 9)


def column(col, row0):
    out = []
    for r in range(4):
        v = 0
        for c in range(4):
            v ^= gf(row0[(c - r) % 4], col[c], 0x11B)
        out.append(v)
    return out


new = column([0x87, 0x6E, 0x46, 0xA6], MIX)
typed("12.10", *[f"{v:02X}" for v in new])
ok(column(new, IMIX) == [0x87, 0x6E, 0x46, 0xA6], "12.13: back")
typed("12.13", "= 87")
typed("12.11", f"{column([0xF2, 0x4C, 0xE7, 0x8C], MIX)[0]:02X}", *[f"{gf(a, b, 0x11B):02X}" for a, b in ((2, 0xF2), (3, 0x4C))])
typed("12.12", f"{gf(14, 2, 0x11B) ^ gf(11, 1, 0x11B) ^ gf(13, 1, 0x11B) ^ gf(9, 3, 0x11B):02X}", *[f"{gf(a, b, 0x11B):02X}" for a, b in ((14, 2), (11, 1), (13, 1), (9, 3))])
typed("12.14", f"{0xAB ^ 0xCD:02X}")
w = ["EAD27321", "B58DBAD2", "312BF560", "7F8D292F"]                                                   # round key 8; now round key 9
t = bytes.fromhex(w[3])
rc = 1
for _ in range(8):
    rc = gf(rc, 2, 0x11B)
last = int.from_bytes(bytes([SB[t[1]] ^ rc, SB[t[2]], SB[t[3]], SB[t[0]]]), "big")
for i in range(4):
    last ^= int(w[i], 16)
    typed("12.15", f"{last:08X}")
fips = AES.new(bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c"), AES.MODE_ECB).encrypt(bytes.fromhex("3243f6a8885a308d313198a2e0370734"))
ok(fips.hex() == "3925841d02dc09fbdc118597196a0b32", "12.16: FIPS 197, appendix B")
shown("12.16", *[f"{fips[r + 4 * c]:02X}" for r in range(4) for c in range(4)])


# ------------------------------------------------------------------ 13: elliptic curves (sympy for GF(p); for GF(2^4) all lines are tried)
class C2:
    """y^2 = x^3 + ax + b mod p with the additions of sympy"""

    def __init__(self, p, a, b):
        self.p, self.a, self.b, self.E = p, a, b, EllipticCurve(a, b, modulus=p)

    def add(self, *points):
        s = None
        for P in points:
            s = self.E(*P) if s is None else s + self.E(*P)
        return None if s.z == 0 else (int(s.x), int(s.y))

    def mul(self, k, P):
        """P + P + ... + P, k times"""
        s, one = self.E(*P), self.E(*P)
        for _ in range(k - 1):
            s = s + one
        return None if s.z == 0 else (int(s.x), int(s.y))

    def points(self):
        return [(u, v) for u in range(self.p) for v in range(self.p) if (v * v - u ** 3 - self.a * u - self.b) % self.p == 0]


pt = lambda P: f"({P[0]},{P[1]})"
E1 = C2(23, 1, 1)
ok((9, 7) in E1.points(), "13.2")
typed("13.2", 7 * 7 % 23)
typed("13.3", len(E1.points()), len(E1.points()) + 1)
ok(sorted(E1.points()) == sorted(al.Curve(23, 1, 1).points()), "13.3: all points")
ok(E1.add((13, 7), (13, 16)) is None, "13.4")
typed("13.4", "-P = (13,16)")
typed("13.5", "P + Q = " + pt(E1.add((3, 10), (9, 7))))
typed("13.6", "2P = " + pt(E1.add((3, 10), (3, 10))))
E9 = C2(23, 9, 17)
kk = next(k for k in range(1, 40) if E9.mul(k, (16, 5)) == (4, 5))
typed("13.10", f"k = {kk}")
ok(E9.mul(32, (16, 5)) is None and all(E9.mul(k, (16, 5)) for k in range(1, 32)), "13.10: order 32")
E211 = C2(211, 0, -4)
PA, PB = E211.mul(121, (2, 2)), E211.mul(203, (2, 2))
ok(E211.mul(121, PB) == E211.mul(203, PA) and E211.mul(241, (2, 2)) is None, "13.11")
typed("13.11", pt(E211.mul(121, PB)))
shown("13.11", pt(PA), pt(PB))
PA, PB = E9.mul(3, (16, 5)), E9.mul(5, (16, 5))
typed("13.12", "K = 15G = " + pt(E9.mul(3, PB)))
ok(E9.mul(3, PB) == E9.mul(5, PA) == E9.mul(15, (16, 5)), "13.12")
shown("13.12", pt(PA), pt(PB))


def encrypt(E, G, PB, Pm, k):
    return E.mul(k, G), E.add(Pm, E.mul(k, PB))


E257 = C2(257, 0, -4)
PB = E257.mul(101, (2, 2))
c1, c2 = encrypt(E257, (2, 2), PB, (112, 26), 41)
typed("13.13", pt(c1), pt(c2), "(112,26)")
back = E257.mul(101, c1)
ok(E257.add(c2, (back[0], -back[1] % 257)) == (112, 26), "13.13: back")
E751 = C2(751, -1, 188)
c1, c2 = encrypt(E751, (0, 376), (201, 5), (562, 201), 386)
typed("13.14", pt(c1), pt(c2))
c1, c2 = encrypt(E9, (16, 5), E9.mul(5, (16, 5)), (20, 20), 3)
ok(E9.mul(2, (16, 5)) == (20, 20), "13.15: message = 2G")
typed("13.15", pt(c1), pt(c2), "2G = (20,20)")
r = E211.mul(57, (2, 2))[0] % 241
s = next(s for s in range(1, 241) if s * 57 % 241 == (100 + r * 121) % 241)
typed("13.16", f"({r},{s})")
u1, u2 = 100 * slow_inverse(s, 241) % 241, r * slow_inverse(s, 241) % 241
ok(E211.add(E211.mul(u1, (2, 2)), E211.mul(u2, E211.mul(121, (2, 2))))[0] % 241 == r, "13.16: check")
G16 = [1]
for _ in range(14):
    G16.append(gf(G16[-1], 2, 0b10011))                                                                 # powers of g


def line_add(P, Q, a, b, m=0b10011):
    """try every line through P and Q (P = Q: it must touch the curve there), take the third point, then the negative of it"""
    hits = []
    for lam in range(16):
        nu = P[1] ^ gf(lam, P[0], m)
        if gf(lam, Q[0], m) ^ nu != Q[1]:
            continue
        for u in range(16):                                                                             # (X+xP)(X+xQ)(X+u) = the equation on the line?
            two, one, zero = P[0] ^ Q[0] ^ u, gf(P[0], Q[0], m) ^ gf(P[0], u, m) ^ gf(Q[0], u, m), gf(gf(P[0], Q[0], m), u, m)
            if (two, one, zero) == (a ^ gf(lam, lam, m) ^ lam, nu, b ^ gf(nu, nu, m)):
                hits.append((u, u ^ gf(lam, u, m) ^ nu))
    ok(len(hits) == 1, f"13: one line for {P} and {Q}")
    return hits[0]


name = lambda v: "0" if v == 0 else "1" if v == 1 else f"g^{G16.index(v)}" if G16.index(v) > 1 else "g"
on = lambda P: gf(P[1], P[1], 19) ^ gf(P[0], P[1], 19) == gf(P[0], gf(P[0], P[0], 19), 19) ^ gf(G16[4], gf(P[0], P[0], 19), 19) ^ 1
P, Q = (G16[5], G16[3]), (G16[9], G16[13])
ok(on(P) and on(Q) and sum(on((u, v)) for u in range(16) for v in range(16)) == 15, "13.7: points of the curve")
typed("13.7", f"{gf(P[1], P[1], 19) ^ gf(P[0], P[1], 19):04b}")
R = line_add(P, P, G16[4], 1)
typed("13.8", f"2P = ({name(R[0])},{name(R[1])})")
R = line_add(P, Q, G16[4], 1)
typed("13.9", f"({name(R[0])},{name(R[1])})")

# ------------------------------------------------------------------ 14: authentication
f1 = lambda s: sum(s.encode("ascii")) % 256
f2 = lambda s: (2 * sum(s.encode("ascii")) + 1) % 256
one = f1("EMU" + "12" + "1" + "3")
typed("14.1", f"Protected1 = {one}", f"Protected2 = {f2(str(one) + '2' + '4')}")
for no, h, p0 in (("14.2", lambda v: (3 * v + 4) ** 2 % 19, 2), ("14.3", lambda v: (3 * v + 2) ** 3 % 13, 1)):
    chain = [p0]
    while len(chain) < 7:
        chain.append(h(chain[-1]))
    typed(no, f"First record (A,6,{chain[6]})", f"First password {chain[5]}", f"New record (A,5,{chain[5]})")
ok(round(27 ** (1 / 3)) ** 3 == 27 < 33, "14.5: cube root of 27")
moduli = (33, 85, 46)
cube, _ = crt(moduli, [pow(10, 3, n) for n in moduli])
ok(cube == 1000, "14.5: the number that fits to all three")
ok(len({pow(10, k, 11) for k in range(1, 40)}) == 2, "14.5: two keys")
typed("14.5", "m = 3", "m = 10", f"d = {slow_inverse(17993, 238 * 378)}")
B, C, D = 0b11010, 0b00101, 0b11101
typed("14.6", "".join(str(int(c if b else d)) for b, c, d in zip(*[[int(v) for v in f"{z:05b}"] for z in (B, C, D)])))


# ------------------------------------------------------------------ the lists and the links
own = [k for k, c in da.PROBLEMS.items() if c[0][1].startswith("own")]
ok(set(own) <= set(da.EXTRA), f"own problems without the violet label: {sorted(set(own) - set(da.EXTRA))}")
ok(set(da.EXTRA) <= set(da.PROBLEMS), "data.EXTRA: a problem that does not exist")
for paper, q, what, places in da.EXAMS:
    ok(paper in da.PAPERS, f"data.EXAMS: paper {paper}")
    for target in places:
        ok(da.place(target)[1] in da.TEXT, f"data.EXAMS: {target}")
FILES = {}                                                                                              # every file that is really used -> its text
for start in [t[0] for t in da.TOPICS] + ["all_in_one", "cards"]:
    FILES[start] = da.tex(start)
    todo = [start]
    while todo:
        for f in re.findall(r"\\c?fig\{([^}\\]*)\}", FILES[todo.pop()]):
            path = da.HERE / "gen" / f"{f}.tex"
            ok(path.exists(), f"{start}: there is no picture {f}")
            if path.exists() and f not in FILES:
                FILES[f] = path.read_text(encoding="utf-8")
                todo.append(f)
for f, t in FILES.items():
    for m in re.finditer(r"[Pp]roblems?[~ ](\d+\.\d+)", t):
        ok(m[1] in da.PROBLEMS, f"{f}: Problem {m[1]} does not exist")
    for m in re.finditer(r"[Tt]opic[~ ](\d+)", t):
        ok(1 <= int(m[1]) <= len(da.TOPICS), f"{f}: topic {m[1]} does not exist")


# ------------------------------------------------------------------ every simple equation in every formula and picture: a = b, if both sides are only numbers
def value(s):
    """the value of '3^{7}\\cdot5+1', 'a\\bmod n' or '\\gcd(a,b)'; None if there is more in it than numbers"""
    s = re.sub(r"(?<=\d)\\,(?=\d{3})", "", s)
    s = re.sub(r"\\(mathbf|now|good|bad|rd|textbf|text|boldsymbol|muted)\s*(?=[{\d])", "", s)
    s = re.sub(r"\\(?:[,;! ]|(?:enspace|quad|qquad|left|right|displaystyle|small|footnotesize|scriptsize|big|Big)(?![a-zA-Z]))", " ", s)
    s = re.sub(r"\\gcd\s*\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)", lambda m: str(math.gcd(int(m[1]), int(m[2]))), s)
    s = s.replace("\\cdot", "*").replace("\\times", "*").replace("\\bmod", "%").replace("{", "(").replace("}", ")").replace("^", "**")
    s = re.sub(r"\\d?frac\(([^()]*)\)\(([^()]*)\)", r"((\1)/(\2))", s)
    s = re.sub(r"\\d?frac(\d)(\d)", r"(\1/\2)", s).strip()
    if not re.fullmatch(r"[\d.\s()+*%/-]+", s) or not re.search(r"\d", s) or s.count("%") > 1 or re.search(r"\d\s+\d|\)\s*\d|\d\s*\(|\)\s*\(|\.(?!\d)", s):
        return None
    try:
        if "%" in s:
            a, n = s.split("%")
            m = re.fullmatch(r"\s*(\d+)\s*\*\*\s*\(?(-?\d+)\)?\s*", a)
            return pow(int(m[1]), int(m[2]), int(n)) if m else eval(a) % int(n)
        if re.search(r"\*\*\s*\(?\d{4}", s):
            return None
        return eval(re.sub(r"(\d+(?:\.\d+)?)", r"Fraction('\1')", s)) if re.search(r"[/.]", s) else eval(s)
    except (SyntaxError, TypeError, ValueError, ZeroDivisionError):
        return None


class F:
    """an element of GF(2^8) or GF(2^3): + is XOR, * is the product mod m(x)"""

    def __init__(self, v, m):
        self.v, self.m = v, m

    def __add__(self, o):
        return F(self.v ^ o.v, self.m)

    def __mul__(self, o):
        return F(gf(self.v, o.v, self.m), self.m)

    def __pow__(self, k):
        return F(gf_inverse(self.v, self.m), self.m)


def field_value(s, m):
    """the value of '\\hex{57}\\oplus\\hex{83}', '(x^6+x)(x+1)' or '0100\\,1101' in the field with m(x)"""
    s = re.sub(r"\\(mathbf|now|good|bad|rd|textbf|text|boldsymbol)\s*(?=[{\d\\])", "", s)
    s = re.sub(r"\\(?:[,;! ]|(?:enspace|quad|qquad|small|footnotesize)(?![a-zA-Z]))", "", s)
    s = re.sub(r"\\hex\{([0-9A-F]{2})\}", r"<\1>", s)
    s = re.sub(r"(?<![\dx^{])[01]{8}(?!\d)", lambda k: f"<{int(k[0], 2):02X}>", s) if m > 255 else re.sub(r"(?<![\dx^{])[01]{3}(?!\d)", lambda k: f"<{int(k[0], 2):02X}>", s)
    s = re.sub(r"x\^\{?(\d+)\}?", lambda k: f"[{k[1]}]", s)
    s = re.sub(r"x", "[1]", s)
    if m < 255 and "<" in s and re.search(r"<(?!0[0-7]>)", s):
        return None
    if m > 255:
        s = re.sub(r"(?<![\d<\[A-F^{-])1(?![\dA-F>\]])", "<01>", s)
    else:
        s = re.sub(r"(?<![\d<\[A-F^{-])([0-7])(?![\dA-F>\]])", r"<0\1>", s)
    s = s.replace("\\oplus", "+").replace("\\otimes", "*").replace("\\cdot", "*").replace("^{-1}", "**2").replace("{", "").replace("}", "")
    if not re.fullmatch(r"(?:<[0-9A-F]{2}>|\[\d+\]|\*\*2|[+*()\s])+", s) or not re.search(r"[<\[]", s):
        return None
    s = re.sub(r"(?<=[>\])])\s*(?=[<\[(])", "*", s)
    s = re.sub(r"<([0-9A-F]{2})>", r"F(0x\1,m)", s)
    s = re.sub(r"\[(\d+)\]", lambda k: f"F({gf(1 << int(k[1]), 1, m)},m)", s)
    try:
        return eval(s, {"F": F, "m": m}).v
    except (SyntaxError, TypeError, StopIteration):
        return None


def matrix_value(s):
    """the product of one or two tables of numbers"""
    s = re.sub(r"\\(small|footnotesize|mathbf)|\s*\\,|[ \n]+$", "", s)
    blocks = re.findall(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", s, re.S)
    if not blocks or re.sub(r"\\begin\{pmatrix\}.*?\\end\{pmatrix\}", "", s, flags=re.S).strip():
        return None
    out = None
    for t in blocks:
        rows = [[c.strip() for c in r.split("&")] for r in t.split("\n") if r.strip()]
        if not all(re.fullmatch(r"-?\d+", c) for r in rows for c in r) or len({len(r) for r in rows}) != 1:
            return None
        M = Matrix([[int(c) for c in r] for r in rows])
        if out is not None and out.cols != M.rows:
            return None
        out = M if out is None else out * M
    return out


def fits(f, u, v):
    """equal as numbers, or equal in the field of this picture (a fraction is a product with the inverse)"""
    if u == v:
        return True
    n = MODULUS.get(f)
    residue = lambda z: Fraction(z).numerator * pow(Fraction(z).denominator, -1, n) % n
    return n is not None and residue(u) == residue(v)


MODULUS = {"13_dlog": 23, "13_elliptic_curves": 23}
# right in the notes, but not as whole numbers: slips that we quote, sums in GF(2) and GF(2^3), inverses mod 7, 8 and 26, one power mod 65
KNOWN = {"-11\\bmod8=-5\\bmod8", "-4\\bmod8=-4", "8\\cdot16+4=152", "1+1=0", "1+1+1=1", "-1=1", "-3=3", "4^{-1}=7", "2^{-1}=5", "3^{-1}=6", "3^{-1}=5",
         "5/3=5\\cdot3^{-1}=5\\cdot5=25\\bmod7=\\mathbf4", "9^{-1}=\\mathbf{3}", "23^{-1}=\\mathbf{17}", "5^{-1}=\\mathbf3", "5^{-1}=\\mathbf5", "8^4=(-1)^2=1"}
ok(gf(4, 7, 11) == gf(2, 5, 11) == gf(3, 6, 11) == 1 == 9 * 3 % 26 == 23 * 17 % 26 == 5 * 3 % 7 == 5 * 5 % 8 == 8 ** 4 % 65 and 5 * 5 % 7 == 4, "the list KNOWN")
sums, bytes_, tables, seen, not_equal = 0, 0, 0, set(), []
for f, t in FILES.items():
    parts = re.split(r"(?<!\\)\$", t.replace("\\\\", "\n"))
    ok(len(parts) % 2 == 1, f"{f}: a $ is missing")
    for formula in [c for p in parts for c in re.split(r"\\to(?![a-z])", p)]:                           # an arrow is no "="
        sides = formula.split("=")
        for a, b in zip(sides, sides[1:]):
            u, v = value(a), value(b)
            if u is not None and v is not None and re.search(r"[*+^/-]|\\cdot|\\bmod|\\times|frac|gcd", a + b):
                sums += 1
                mod = re.search(r"\\bmod\s*\{?(\d+)", b)                                                # a = b mod n: a is written before "mod n"
                if formula in KNOWN:
                    seen.add(formula)
                else:
                    ok(fits(f, u, v) or mod and formula.count("\\bmod") == 1 and value(a + mod[0]) == v, f"{f}: {formula}")
            elif f[:2] in ("11", "12") and re.search(r"\\hex|\\oplus|\\otimes|x", a + b) and a.strip() not in ("x", "x^4"):     # "put in x=1"; x^4=1 in MixColumns
                u, v = [[field_value(side, m) for m in (0x11B, 0b1011)] for side in (a, b)]
                pair = [(p, q) for p, q in zip(u, v) if p is not None and q is not None]
                if pair:
                    bytes_ += 1
                    if not any(p == q for p, q in pair):
                        not_equal.append((f, a, b))
            elif "pmatrix" in a and "pmatrix" in b:
                u, v = matrix_value(a), matrix_value(b)
                if u is not None and v is not None:
                    tables += 1
                    ok(u == v, f"{f}: {formula}")
for f, a, b in not_equal:
    ok(False, f"{f}: {a} = {b}")
ok(seen == KNOWN, f"not in the notes any more: {KNOWN - seen}")

if "--sums" in sys.argv:
    print(sums, "equations with numbers,", bytes_, "with bytes or polynomials,", tables, "with matrices")
if errors:
    print(f"{len(errors)} of {done} checks failed:")
    for e in errors[:60]:
        print("  -", e[:300])
    sys.exit(1)
print(f"check_answers: {done} checks, all right")
