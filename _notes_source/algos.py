"""The algorithms of the course, written out so that every step can be drawn.

Everything here is computed from the definition (no crypto library). check_answers.py compares
the results with hashlib, pycryptodome and sympy, and with the answers in the class material.
"""
from fractions import Fraction
from math import gcd, isqrt


# ================================================================ whole numbers
def primes(n):
    """the first n primes"""
    out, k = [], 2
    while len(out) < n:
        if all(k % p for p in out if p * p <= k):
            out.append(k)
        k += 1
    return out


def euclid(a, b):
    """gcd(a,b): rows (a, b, q, r) with a = q*b + r"""
    rows = []
    while b:
        rows.append((a, b, a // b, a % b))
        a, b = b, a % b
    return a, rows


def eea_table(m, b):
    """the class table q m b r t1 t2 t3; returns (gcd, inverse or None, rows)"""
    m0, t1, t2, rows = m, 0, 1, []
    while b:
        q, r = m // b, m % b
        t3 = t1 - t2 * q
        rows.append((q, m, b, r, t1, t2, t3))
        m, b, t1, t2 = b, r, t2, t3
    return m, (t1 % m0 if m == 1 else None), rows


def eea_rows(m, b):
    """the class form with A=(A1,A2,A3), B=(B1,B2,B3): rows (Q, A, B)"""
    A, B, Q, rows = (1, 0, m), (0, 1, b), None, []
    while True:
        rows.append((Q, A, B))
        if B[2] in (0, 1):
            break
        Q = A[2] // B[2]
        A, B = B, tuple(x - Q * y for x, y in zip(A, B))
    return (B[1] % m if B[2] == 1 else None), rows


def power_steps(base, e, n):
    """square and multiply as on the board: squares [(exponent, value)], the exponents that are used, products"""
    squares, k, v = [], 1, base % n
    while k <= e:
        squares.append((k, v))
        k, v = 2 * k, v * v % n
    used = [(k, v) for k, v in squares if e & k]
    prods, acc = [], None
    for k, v in used:
        if acc is None:
            acc = v
        else:
            prods.append((acc, v, acc * v % n))
            acc = acc * v % n
    return squares, used, prods, (1 % n if acc is None else acc)


def rsa_keys(p, q, e):
    phi = (p - 1) * (q - 1)
    g, d, rows = eea_table(phi, e)
    assert g == 1
    return dict(p=p, q=q, N=p * q, phi=phi, e=e, d=d, rows=rows)


def powers(g, n):
    """g^1, g^2, ... g^(n-1) mod n"""
    return [pow(g, k, n) for k in range(1, n)]


# ================================================================ SHA-512
M64 = (1 << 64) - 1


def _root_frac(p, k):
    """first 64 bits of the fraction part of the k-th root of p (k = 2 or 3)"""
    x = p << (64 * k)
    if k == 2:
        r = isqrt(x)
    else:
        lo, hi = 0, 1 << (x.bit_length() // k + 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid ** k <= x:
                lo = mid
            else:
                hi = mid - 1
        r = lo
    return r & M64


SHA_H0 = [_root_frac(p, 2) for p in primes(8)]
SHA_K = [_root_frac(p, 3) for p in primes(80)]


def rotr(x, n, w=64):
    return ((x >> n) | (x << (w - n))) & ((1 << w) - 1)


def shr(x, n):
    return x >> n


def Ch(e, f, g, mask=M64):
    return (e & f) ^ (~e & mask & g)


def Maj(a, b, c):
    return (a & b) ^ (a & c) ^ (b & c)


def Sigma0(x):
    return rotr(x, 28) ^ rotr(x, 34) ^ rotr(x, 39)


def Sigma1(x):
    return rotr(x, 14) ^ rotr(x, 18) ^ rotr(x, 41)


def sigma0(x):
    return rotr(x, 1) ^ rotr(x, 8) ^ shr(x, 7)


def sigma1(x):
    return rotr(x, 19) ^ rotr(x, 61) ^ shr(x, 6)


def sha_padding(bits):
    """message of `bits` bits: (number of padding bits, total bits, blocks)"""
    p = (896 - bits) % 1024 or 1024
    total = bits + p + 128
    return p, total, total // 1024


def sha512_trace(msg):
    """all numbers of a one-block message"""
    L = 8 * len(msg)
    p, total, n = sha_padding(L)
    data = msg + b"\x80" + bytes(p // 8 - 1) + L.to_bytes(16, "big")
    assert len(data) * 8 == total
    H, blocks = SHA_H0[:], []
    for i in range(n):
        W = [int.from_bytes(data[128 * i + 8 * t:128 * i + 8 * t + 8], "big") for t in range(16)]
        for t in range(16, 80):
            W.append((sigma1(W[t - 2]) + W[t - 7] + sigma0(W[t - 15]) + W[t - 16]) & M64)
        a, b, c, d, e, f, g, h = H
        rounds = []
        for t in range(80):
            T1 = (h + Ch(e, f, g) + Sigma1(e) + W[t] + SHA_K[t]) & M64
            T2 = (Sigma0(a) + Maj(a, b, c)) & M64
            rounds.append(dict(t=t, before=(a, b, c, d, e, f, g, h), T1=T1, T2=T2, Ch=Ch(e, f, g), Maj=Maj(a, b, c),
                               S0=Sigma0(a), S1=Sigma1(e), W=W[t], K=SHA_K[t]))
            a, b, c, d, e, f, g, h = (T1 + T2) & M64, a, b, c, (d + T1) & M64, e, f, g
            rounds[-1]["after"] = (a, b, c, d, e, f, g, h)
        new = [(x + y) & M64 for x, y in zip(H, (a, b, c, d, e, f, g, h))]
        blocks.append(dict(W=W, rounds=rounds, H_in=H, H_out=new))
        H = new
    return dict(data=data, pad=p, blocks=blocks, digest="".join(f"{x:016x}" for x in H))


# ================================================================ Diffie-Hellman, DSA
def dsa_sign(p, q, g, x, H, k):
    r = pow(g, k, p) % q
    kinv = pow(k, -1, q)
    return r, kinv, kinv * (H + x * r) % q


def dsa_verify(p, q, g, y, H, r, s):
    w = pow(s, -1, q)
    u1, u2 = H * w % q, r * w % q
    return w, u1, u2, pow(g, u1, p) * pow(y, u2, p) % p % q


# ================================================================ CRC-32
def crc_table_entry(i):
    """rows of the 8 shift steps for one table entry"""
    c, rows = i, []
    for _ in range(8):
        low = c & 1
        n = (c >> 1) ^ (0xEDB88320 if low else 0)
        rows.append((c, low, n))
        c = n
    return c, rows


def crc32_trace(data):
    crc, rows = 0xFFFFFFFF, []
    for byte in data:
        idx = (crc ^ byte) & 0xFF
        entry = crc_table_entry(idx)[0]
        new = (crc >> 8) ^ entry
        rows.append((crc, byte, idx, entry, new))
        crc = new
    return crc ^ 0xFFFFFFFF, rows


# ================================================================ polynomials: {power: number}, over Z (n=None) or Z_n
def P(s):
    """'x^4-2x^3+2' -> {4:1, 3:-2, 0:2}"""
    s = s.replace(" ", "").replace("-", "+-")
    out = {}
    for t in s.split("+"):
        if not t:
            continue
        if "x" in t:
            c, e = t.split("x")
            c = {"": 1, "-": -1}.get(c, None) if c in ("", "-") else int(c)
            e = int(e[1:]) if e else 1
        else:
            c, e = int(t), 0
        out[e] = out.get(e, 0) + c
    return {k: v for k, v in out.items() if v}


def pred(a, n):
    return {k: v % n if n else v for k, v in a.items() if (v % n if n else v)}


def padd(a, b, n=None, sign=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + sign * v
    return pred(out, n)


def pmul(a, b, n=None):
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            out[i + j] = out.get(i + j, 0) + u * v
    return pred(out, n)


def deg(a):
    return max(a) if a else -1


def pdiv(a, b, n=None):
    """long division; returns (quotient, rest, rows); a row = (what is left, quotient term (c,e), what is taken away, new rest)"""
    a, q, rows = pred(a, n), {}, []
    db, lb = deg(b), b[deg(b)]
    while a and deg(a) >= db:
        e = deg(a) - db
        if n:
            c = a[deg(a)] * pow(lb, -1, n) % n
        else:
            c = Fraction(a[deg(a)], lb)
            c = int(c) if c.denominator == 1 else c
        t = pmul({e: c}, b, n)
        new = padd(a, t, n, -1)
        rows.append((a, (c, e), t, new))
        q[e] = c
        a = new
    return q, a, rows


def pstr(a, tex=True, n=None):
    """polynomial as text: x^{8}+x^{4}+1"""
    if not a:
        return "0"
    s = ""
    for e in sorted(a, reverse=True):
        c = a[e]
        sg = "-" if c < 0 else "+"
        m = abs(c)
        body = "" if (m == 1 and e > 0) else str(m)
        if e > 0:
            body += "x" + ("" if e == 1 else (f"^{{{e}}}" if tex else f"^{e}"))
        s += (sg if s or sg == "-" else "") + body
    return s


def bits2p(v):
    return {i: 1 for i in range(v.bit_length()) if v >> i & 1}


def p2bits(a):
    return sum(1 << e for e, c in a.items() if c % 2)


def pgcd(a, b, n):
    """Euclid for polynomials over Z_n (n prime); rows (a, b, q, r)"""
    rows = []
    while b:
        q, r, _ = pdiv(a, b, n)
        rows.append((a, b, q, r))
        a, b = b, r
    return a, rows


def peea(m, b, n=2):
    """extended Euclid for polynomials over GF(2), class form: rows (Q, A, B)"""
    one, A, B, Q, rows = {0: 1}, ({0: 1}, {}, m), ({}, {0: 1}, b), None, []
    while True:
        rows.append((Q, A, B))
        if not B[2] or B[2] == one:
            break
        Q, _, _ = pdiv(A[2], B[2], n)
        A, B = B, tuple(padd(x, pmul(Q, y, n), n, -1) for x, y in zip(A, B))
    return (B[1] if B[2] == one else None), rows


# ================================================================ GF(2^m) on numbers whose bits are the polynomial
AES_M = 0x11B


def gmul(a, b, m=AES_M):
    d, r = m.bit_length() - 1, 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> d & 1:
            a ^= m
    return r


def ginv(a, m=AES_M):
    for b in range(1, 1 << (m.bit_length() - 1)):
        if gmul(a, b, m) == 1:
            return b
    return 0


def xtime(a):
    return gmul(a, 2)


# ================================================================ AES
def affine(b, c=0x63):
    out = 0
    for i in range(8):
        v = (b >> i ^ b >> (i + 4) % 8 ^ b >> (i + 5) % 8 ^ b >> (i + 6) % 8 ^ b >> (i + 7) % 8 ^ c >> i) & 1
        out |= v << i
    return out


def affine_inv(b, d=0x05):
    out = 0
    for i in range(8):
        v = (b >> (i + 2) % 8 ^ b >> (i + 5) % 8 ^ b >> (i + 7) % 8 ^ d >> i) & 1
        out |= v << i
    return out


SBOX = [affine(ginv(x)) for x in range(256)]
INV_SBOX = [0] * 256
for _i, _v in enumerate(SBOX):
    INV_SBOX[_v] = _i
MIX = [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]]
IMIX = [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]]


def state(hexs):
    """16 bytes -> 4 rows, filled column by column"""
    b = bytes.fromhex(hexs.replace(" ", ""))
    return [[b[r + 4 * c] for c in range(4)] for r in range(4)]


def unstate(s):
    return "".join(f"{s[r][c]:02x}" for c in range(4) for r in range(4))


def sub_bytes(s, box=SBOX):
    return [[box[v] for v in row] for row in s]


def shift_rows(s, sign=1):
    return [s[r][(sign * r) % 4:] + s[r][:(sign * r) % 4] for r in range(4)]


def mix_columns(s, m=MIX):
    return [[gmul(m[r][0], s[0][c]) ^ gmul(m[r][1], s[1][c]) ^ gmul(m[r][2], s[2][c]) ^ gmul(m[r][3], s[3][c]) for c in range(4)] for r in range(4)]


def add_key(s, k):
    return [[a ^ b for a, b in zip(x, y)] for x, y in zip(s, k)]


RCON = [0x01]
while len(RCON) < 10:
    RCON.append(xtime(RCON[-1]))


def g_steps(w, i):
    """the function g of the key expansion for w[i], i a multiple of 4: (RotWord, SubWord, Rcon, result)"""
    rot = w[1:] + w[:1]
    sub = [SBOX[x] for x in rot]
    rc = [RCON[i // 4 - 1], 0, 0, 0]
    return rot, sub, rc, [a ^ b for a, b in zip(sub, rc)]


def key_expansion(hexkey):
    k = bytes.fromhex(hexkey.replace(" ", ""))
    w = [list(k[4 * i:4 * i + 4]) for i in range(4)]
    for i in range(4, 44):
        t = w[i - 1]
        if i % 4 == 0:
            t = g_steps(t, i)[3]
        w.append([a ^ b for a, b in zip(w[i - 4], t)])
    return w


def round_key(w, r):
    return [[w[4 * r + c][row] for c in range(4)] for row in range(4)]


def aes_trace(plain, key):
    """every state of AES-128 encryption"""
    w, s, out = key_expansion(key), state(plain), []
    s2 = add_key(s, round_key(w, 0))
    out.append(dict(round=0, start=s, key=round_key(w, 0), end=s2))
    s = s2
    for r in range(1, 11):
        sb = sub_bytes(s)
        sr = shift_rows(sb)
        mc = mix_columns(sr) if r < 10 else None
        k = round_key(w, r)
        e = add_key(mc if mc else sr, k)
        out.append(dict(round=r, start=s, sub=sb, shift=sr, mix=mc, key=k, end=e))
        s = e
    return w, out


# ================================================================ elliptic curves over GF(p): y^2 = x^3 + ax + b
class Curve:
    def __init__(self, p, a, b):
        self.p, self.a, self.b = p, a, b

    def on(self, P):
        return P is None or (P[1] ** 2 - (P[0] ** 3 + self.a * P[0] + self.b)) % self.p == 0

    def points(self):
        roots = {}
        for y in range(self.p):
            roots.setdefault(y * y % self.p, []).append(y)
        return [(x, y) for x in range(self.p) for y in roots.get((x ** 3 + self.a * x + self.b) % self.p, [])]

    def neg(self, P):
        return None if P is None else (P[0], -P[1] % self.p)

    def step(self, P, Q):
        """dict with every number of P + Q"""
        p = self.p
        if P == Q:
            top, bot, kind = (3 * P[0] ** 2 + self.a), 2 * P[1], "double"
        else:
            top, bot, kind = Q[1] - P[1], Q[0] - P[0], "add"
        inv = pow(bot % p, -1, p)
        lam = top * inv % p
        x = (lam * lam - P[0] - Q[0]) % p
        y = (lam * (P[0] - x) - P[1]) % p
        return dict(kind=kind, P=P, Q=Q, top=top, bot=bot, topm=top % p, botm=bot % p, inv=inv, lam=lam, x=x, y=y, R=(x, y))

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        if P == self.neg(Q):
            return None
        return self.step(P, Q)["R"]

    def mul(self, k, P):
        R = None
        while k:
            if k & 1:
                R = self.add(R, P)
            P, k = self.add(P, P), k >> 1
        return R

    def multiples(self, P):
        out, R = [], P
        while R is not None:
            out.append(R)
            R = self.add(R, P)
        return out

    def order(self, P):
        return len(self.multiples(P)) + 1


class BinCurve:
    """y^2 + xy = x^3 + a x^2 + b over GF(2^m); numbers = bits of the polynomial"""

    def __init__(self, m, a, b):
        self.m, self.a, self.b, self.size = m, a, b, 1 << (m.bit_length() - 1)

    def mul_(self, *v):
        r = 1
        for x in v:
            r = gmul(r, x, self.m)
        return r

    def on(self, P):
        if P is None:
            return True
        x, y = P
        M = self.mul_
        return M(y, y) ^ M(x, y) == M(x, x, x) ^ M(self.a, x, x) ^ self.b

    def points(self):
        return [(x, y) for x in range(self.size) for y in range(self.size) if self.on((x, y))]

    def neg(self, P):
        return (P[0], P[0] ^ P[1])

    def step(self, P, Q):
        M = self.mul_
        if P == Q:
            lam = P[0] ^ M(P[1], ginv(P[0], self.m))
            x = M(lam, lam) ^ lam ^ self.a
            y = M(P[0], P[0]) ^ M(lam ^ 1, x)
            return dict(kind="double", lam=lam, R=(x, y))
        lam = M(P[1] ^ Q[1], ginv(P[0] ^ Q[0], self.m))
        x = M(lam, lam) ^ lam ^ P[0] ^ Q[0] ^ self.a
        y = M(lam, P[0] ^ x) ^ x ^ P[1]
        return dict(kind="add", lam=lam, R=(x, y))

    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        if P == self.neg(Q):
            return None
        return self.step(P, Q)["R"]

    def mul(self, k, P):
        R = None
        for _ in range(k):
            R = self.add(R, P)
        return R


# ================================================================ one-time password (Lamport)
def otp(h, p0, N):
    """p0, p1 = h(p0), ... pN"""
    out = [p0]
    for _ in range(N):
        out.append(h(out[-1]))
    return out


# ================================================================ DES
DES_IP = [58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4, 62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8,
          57, 49, 41, 33, 25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3, 61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7]
DES_E = [32, 1, 2, 3, 4, 5, 4, 5, 6, 7, 8, 9, 8, 9, 10, 11, 12, 13, 12, 13, 14, 15, 16, 17, 16, 17, 18, 19, 20, 21, 20, 21, 22, 23, 24, 25,
         24, 25, 26, 27, 28, 29, 28, 29, 30, 31, 32, 1]
DES_P = [16, 7, 20, 21, 29, 12, 28, 17, 1, 15, 23, 26, 5, 18, 31, 10, 2, 8, 24, 14, 32, 27, 3, 9, 19, 13, 30, 6, 22, 11, 4, 25]
DES_PC1 = [57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18, 10, 2, 59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36,
           63, 55, 47, 39, 31, 23, 15, 7, 62, 54, 46, 38, 30, 22, 14, 6, 61, 53, 45, 37, 29, 21, 13, 5, 28, 20, 12, 4]
DES_PC2 = [14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10, 23, 19, 12, 4, 26, 8, 16, 7, 27, 20, 13, 2,
           41, 52, 31, 37, 47, 55, 30, 40, 51, 45, 33, 48, 44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32]
DES_SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
DES_S = [
    [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7], [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
     [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0], [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
    [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10], [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
     [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15], [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
    [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8], [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
     [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7], [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
    [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15], [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
     [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4], [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
    [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9], [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
     [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14], [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
    [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11], [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
     [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6], [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
    [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1], [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
     [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2], [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
    [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7], [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
     [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8], [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]]]


def h2b(h, n=None):
    h = h.replace(" ", "")
    return bin(int(h, 16))[2:].zfill(n or 4 * len(h))


def b2h(b):
    return f"{int(b, 2):0{len(b) // 4}x}"


def perm(bits, table):
    """new position j gets the old bit number table[j]"""
    return "".join(bits[i - 1] for i in table)


def inverse_perm(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v - 1] = i + 1
    return out


def xorb(a, b):
    return "".join("1" if x != y else "0" for x, y in zip(a, b))


def sbox(i, six):
    """S-box number i (1..8), 6 bits in: (row, column, value, 4 bits)"""
    r, c = int(six[0] + six[5], 2), int(six[1:5], 2)
    v = DES_S[i - 1][r][c]
    return r, c, v, f"{v:04b}"


def des_f(R, K):
    e = perm(R, DES_E)
    x = xorb(e, K)
    sb = [sbox(i + 1, x[6 * i:6 * i + 6]) for i in range(8)]
    s = "".join(v[3] for v in sb)
    return dict(E=e, X=x, S=sb, Sout=s, out=perm(s, DES_P))


def des_keys(hexkey):
    k = perm(h2b(hexkey, 64), DES_PC1)
    C, D, out = k[:28], k[28:], []
    for s in DES_SHIFTS:
        C, D = C[s:] + C[:s], D[s:] + D[:s]
        out.append(dict(C=C, D=D, K=perm(C + D, DES_PC2)))
    return k, out


def des_encrypt(hexplain, hexkey, decrypt=False):
    _, ks = des_keys(hexkey)
    if decrypt:
        ks = ks[::-1]
    x = perm(h2b(hexplain, 64), DES_IP)
    L, R, rows = x[:32], x[32:], [("IP", None, x[:32], x[32:])]
    for i, k in enumerate(ks):
        L, R = R, xorb(L, des_f(R, k["K"])["out"])
        rows.append((i + 1, k["K"], L, R))
    return b2h(perm(R + L, inverse_perm(DES_IP))), rows


# ================================================================ old ciphers
ABC = "abcdefghijklmnopqrstuvwxyz"


def caesar(t, k):
    return "".join(ABC[(ABC.index(c) + k) % 26] if c in ABC else c for c in t.lower())


def keyword_alphabet(phrase):
    out = ""
    for c in phrase.lower() + ABC:
        if c in ABC and c not in out:
            out += c
    return out


def substitute(t, table):
    return "".join(table[ABC.index(c)] if c in ABC else c for c in t.lower())


def unsubstitute(t, table):
    return "".join(ABC[table.index(c)] if c in ABC else c for c in t.lower())


def hill(t, K, n=26):
    """columns times: C = K P mod n"""
    m = len(K)
    out = ""
    for i in range(0, len(t), m):
        v = [ABC.index(c) for c in t[i:i + m]]
        out += "".join(ABC[sum(K[r][j] * v[j] for j in range(m)) % n] for r in range(m))
    return out


def rail_fence(t, rails=2):
    return "".join(t[i::rails] for i in range(rails))


def columnar(t, key, fill="x"):
    n = len(key)
    while len(t) % n:
        t += fill
    rows = [t[i:i + n] for i in range(0, len(t), n)]
    order = sorted(range(n), key=lambda j: key[j])
    return "".join("".join(r[j] for r in rows) for j in order), rows, order
