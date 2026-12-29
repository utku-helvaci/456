"""Pictures of topic 04 (modular arithmetic): rests, congruence, tables, powers, primes, Euclid, inverses, permutations."""
from math import gcd, isqrt

import algos as al
from figs import Grid, eea_abc, eea_tex, pic, power_box, signed, steps, tab

OUT = {}


# ------------------------------------------------------------------ what is a mod n?
def dots(a, n, u=.36):
    """a dots in rows of n; the rest is orange"""
    q, r = divmod(a, n)
    b = []
    for i in range(a):
        x, y = i % n * u, -(i // n) * u * 1.15
        now = i >= q * n
        b.append(f"\\fill[{'c-now' if now else 'c-read!55'}] ({x:.2f},{y:.2f}) circle (.11);\n")
    if q:
        b.append(f"\\draw[c-read,line width=.7pt,rounded corners=1mm] (-.19,{.19:.2f}) rectangle ({(n - 1) * u + .19:.2f},{-(q - 1) * u * 1.15 - .19:.2f});\n"
                 f"\\node[small,anchor=west,text=c-read] at ({(n - 1) * u + .28:.2f},{-(q - 1) * u * .575:.2f}){{{q} full row{'s' if q > 1 else ''} of {n}}};\n")
    if r:
        b.append(f"\\node[small,anchor=west,text=c-now] at ({(n - 1) * u + .28:.2f},{-q * u * 1.15:.2f}){{rest \\textbf{{{r}}}}};\n")
    return pic("".join(b))


def line(points, n, lo, hi, u=.52):
    """number line with the multiples of n; every point goes left to the next multiple"""
    b = [f"\\draw[wire] ({lo * u - .3:.2f},0)--({hi * u + .3:.2f},0);\n"]
    for v in range(lo, hi + 1):
        m = v % n == 0
        b.append(f"\\draw[{'c-read,line width=1.4pt' if m else 'c-mute!60,line width=.5pt'}] ({v * u:.2f},{.16 if m else .08})--({v * u:.2f},{-.16 if m else -.08});\n")
        if m:
            b.append(f"\\node[small,text=c-read,anchor=north] at ({v * u:.2f},-.2){{$\\mathbf{{{v}}}$}};\n")
    for a in points:
        q, r = divmod(a, n)
        b.append(f"\\fill[c-now] ({a * u:.2f},0) circle (.1);\\node[small,anchor=north] at ({a * u:.2f},-.2){{${a}$}};\n"
                 f"\\draw[msg] ({a * u:.2f},.14) to[bend right=38] node[small,above]{{$r={r}$}} ({q * n * u:.2f},.2);\n")
    return pic("".join(b))


OUT["04_mod"] = steps(2, [
    ("$11\\bmod7$: put 11 things into rows of 7", dots(11, 7) + "\\capt{$11=1\\cdot7+\\now{4}$\\enspace so\\enspace $11\\bmod7=\\now{4}$}"),
    ("$-11\\bmod7$: go \\emph{down} to the next multiple of 7", line([-11, 11], 7, -14, 14, .262) + "\\capt{$-11=-2\\cdot7+\\now{3}$\\enspace so\\enspace $-11\\bmod7=\\now{3}$ (not $-4$)}"),
])
rows = [["$a$", "$n$", "$a/n$", "$q=\\lfloor a/n\\rfloor$", "$a=q\\cdot n+r$", "$a\\bmod n$"]]
for a, n in ((11, 7), (-11, 7), (-9, 10), (29, 13), (13, 13), (-1, 13), (7, 3), (-7, 3)):
    q, r = divmod(a, n)
    assert a == q * n + r and 0 <= r < n
    rows.append([f"${a}$", str(n), f"${a / n:.2f}$" if a % n else f"${a // n}$", f"${q}$", f"${a}={signed(q)}\\cdot{n}+{r}$", f"\\now{{{r}}}"])
OUT["04_modtab"] = tab(rows, "rrrrlc", size="\\small", stretch=1.12)

# the strip of numbers coloured by their class mod 4
g = Grid(.62, .56, "\\small")
cols = ["k1", "k2", "k5", "k4"]
for i, v in enumerate(range(-9, 13)):
    g.cell(0, i, f"${v}$", cols[v % 4], None, 0 <= v < 4)
g.frame(0, 9, "c-now", 1.6, 1, 4)
OUT["04_classes"] = g.tex()

rows = [["", "difference $a-b$", "$a\\bmod n$", "$b\\bmod n$"]]
for a, b_, n in ((73, 4, 23), (21, -9, 10), (17, 5, 3), (30, 12, 9), (23, 8, 5), (-11, 5, 8), (81, 0, 27)):
    assert (a - b_) % n == 0 and a % n == b_ % n
    rows.append([f"${a}\\equiv{b_}\\pmod{{{n}}}$", f"${a}-{signed(b_)}={a - b_}={signed((a - b_) // n)}\\cdot{n}$", f"\\good{{{a % n}}}", f"\\good{{{b_ % n}}}"])
OUT["04_congr"] = tab(rows, "llcc", size="\\small", stretch=1.12)

# ------------------------------------------------------------------ calculate with rests
assert (11 % 8, 15 % 8) == (3, 7) and (11 + 15) % 8 == 2 and (11 - 15) % 8 == 4 and 11 * 15 % 8 == 5
OUT["04_ops"] = steps(3, [
    ("Plus", "$(11+15)\\bmod8=26\\bmod8=\\mathbf2$\\\\[1mm]or with the rests:\\\\$3+7=10\\to\\mathbf2$"),
    ("Minus", "$(11-15)\\bmod8=-4\\bmod8=\\mathbf4$\\\\[1mm]or with the rests:\\\\$3-7=-4\\to-4+8=\\mathbf4$"),
    ("Times", "$(11\\cdot15)\\bmod8=165\\bmod8=\\mathbf5$\\\\[1mm]or with the rests:\\\\$3\\cdot7=21\\to\\mathbf5$"),
])


def optable(n, f, mark, head, cw=.5, ch=.42):
    g = Grid(cw, ch)
    g.cell(-1, -1, head, "c-head!12", None, True)
    for i in range(n):
        g.cell(-1, i, str(i), "c-head!8", None, True)
        g.cell(i, -1, str(i), "c-head!8", None, True)
        for j in range(n):
            v = f(i, j)
            g.cell(i, j, str(v), "c-goodbg" if v == mark else None, "c-good" if v == mark else None, v == mark)
    return g.tex("baseline=(current bounding box.center)")


OUT["04_add8"] = optable(8, lambda i, j: (i + j) % 8, 0, "$+$")
OUT["04_mul8"] = optable(8, lambda i, j: i * j % 8, 1, "$\\times$")
inv8 = {w: next((v for v in range(8) if w * v % 8 == 1), None) for w in range(8)}
assert inv8 == {0: None, 1: 1, 2: None, 3: 3, 4: None, 5: 5, 6: None, 7: 7}
g = Grid(.62, .42)
for c, t in enumerate(("$w$", "$-w$", "$w^{-1}$")):
    g.cell(-1, c, t, "c-head!8", None, True)
for w in range(8):
    g.cell(w, 0, str(w), "c-head!8", None, True)
    g.cell(w, 1, str(-w % 8))
    g.cell(w, 2, str(inv8[w]) if inv8[w] else "--", "c-goodbg" if inv8[w] else None, "c-good" if inv8[w] else "c-bad", True)
OUT["04_inv8"] = g.tex("baseline=(current bounding box.center)")


def times(k, n):
    """x -> k*x mod n as arrows between two rows of numbers"""
    hit = {k * x % n for x in range(n)}
    b = []
    for x in range(n):
        b.append(f"\\node[gW] (a{x}) at ({x * .92:.2f},1.35){{{x}}};\\node[{'gT' if x in hit else 'gR'}] (b{x}) at ({x * .92:.2f},0){{{x}}};\n")
    for x in range(n):
        b.append(f"\\draw[line width=.9pt,draw={'c-good' if k * x % n in hit and gcd(k, n) == 1 else 'c-now'},-{{Stealth[length=1.6mm]}}] (a{x})--(b{k * x % n});\n")
    return pic("".join(b))


assert [5 * x % 8 for x in range(8)] == [0, 5, 2, 7, 4, 1, 6, 3] and [6 * x % 8 for x in range(8)] == [0, 6, 4, 2, 0, 6, 4, 2]
OUT["04_times"] = steps(2, [
    ("$x\\to5x\\bmod8$,\\enspace $\\gcd(5,8)=1$", times(5, 8) + "\\capt{\\good{Every} number below is hit once. So 1 is hit: $5\\cdot5=25\\to1$. We can go back, so 5 has an inverse.}"),
    ("$x\\to6x\\bmod8$,\\enspace $\\gcd(6,8)=2$", times(6, 8) + "\\capt{Only 0, 2, 4, 6 are hit, each two times. 1 is \\bad{never} hit. 6 has no inverse.}"),
])

# ------------------------------------------------------------------ powers
OUT["04_pow7"] = pic("".join(
    f"\\node[flow,minimum width=1.7cm] (p{i}) at ({i * 4.3:.1f},0){{$11^{{{k}}}\\to\\mathbf{{{v}}}$}};\n" for i, (k, v) in enumerate(((1, 11), (2, 4), (4, 3))))
    + "\\draw[msg] (p0)--node[small,above]{square}node[small,below]{$11^2=121\\to4$}(p1);\\draw[msg] (p1)--node[small,above]{square}node[small,below]{$4^2=16\\to3$}(p2);\n")
assert pow(11, 2, 13) == 4 and pow(11, 4, 13) == 3 and 11 * 4 * 3 == 132 == 10 * 13 + 2
OUT["04_pow_a"] = steps(2, [("$5^{40}\\bmod7$", power_box(5, 40, 7)), ("$17^{35}\\bmod19$", power_box(17, 35, 19))])
OUT["04_pow_b"] = steps(2, [("$31^{31}\\bmod54$", power_box(31, 31, 54)), ("$21^{37}\\bmod25$", power_box(21, 37, 25))])
assert (pow(5, 40, 7), pow(17, 35, 19), pow(31, 31, 54), pow(21, 37, 25)) == (2, 9, 13, 16)

# ------------------------------------------------------------------ primes
b = []
divs = [d for d in range(1, 37) if 36 % d == 0]
for i, d in enumerate(divs):
    x = i * 1.15
    b.append(f"\\node[{'gN' if d == 6 else 'gT' if d < 6 else 'gW'}] (d{i}) at ({x:.2f},0){{{d}}};\n")
for i in range(4):
    j = len(divs) - 1 - i
    assert divs[i] * divs[j] == 36
    b.append(f"\\draw[c-read,line width=.8pt] (d{i}) to[bend left={34 + 0 * i}] (d{j});\n")
b.append(f"\\node[small,text=c-now,anchor=north] at ({4 * 1.15:.2f},-.36){{$\\sqrt{{36}}=6$}};\\node[small,text=c-good,anchor=north] at (1.7,-.36){{small ones}};\\node[small,text=c-mute,anchor=north] at (7.5,-.36){{their partners}};\n")
OUT["04_pairs"] = pic("".join(b))


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


assert is_prime(59) and not is_prime(91) and al.primes(17) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
OUT["04_primetest"] = steps(2, [
    ("Is 59 a prime number?\\enspace $\\sqrt{59}=7.7$", tab([["$d$", "2", "3", "5", "7"], ["$59\\bmod d$"] + [str(59 % d) for d in (2, 3, 5, 7)]], "lcccc", head=False, size="\\small") + "\\capt{Never 0. So 59 is \\good{prime}.}"),
    ("Is 91 a prime number?\\enspace $\\sqrt{91}=9.5$", tab([["$d$", "2", "3", "5", "7"], ["$91\\bmod d$"] + [str(91 % d) if 91 % d else "\\bad{0}" for d in (2, 3, 5, 7)]], "lcccc", head=False, size="\\small") + "\\capt{$91=7\\cdot13$. So 91 is \\bad{not prime}.}"),
])

# ------------------------------------------------------------------ greatest common divisor
g = Grid(.62, .52, "\\small")
common = {1, 2, 3, 6}
for r, (n, ds) in enumerate(((18, [1, 2, 3, 6, 9, 18]), (30, [1, 2, 3, 5, 6, 10, 15, 30]))):
    assert ds == [d for d in range(1, n + 1) if n % d == 0]
    g.text(r * 1.25, -.75, f"divisors of {n}", "c-mute", anchor="east")
    for i, d in enumerate(ds):
        g.cell(r * 1.25, i, str(d), "c-nowbg" if d == 6 else "k2" if d in common else None, "c-now" if d == 6 else None, d == 6)
OUT["04_divs"] = g.tex()


def squares(a, b_, u):
    """the rectangle a x b, cut into the biggest squares again and again"""
    out, x, y, w, h, k = [], 0, 0, a, b_, 0
    cs = ["k1", "k2", "k5", "k4", "k3"]
    while w and h:
        s = min(w, h)
        lab = f"${s}\\times{s}$" if s * u > .95 else str(s)
        out.append(f"\\draw[fill={cs[k]},draw=c-mute,line width=.7pt] ({x * u:.3f},{y * u:.3f}) rectangle ({(x + s) * u:.3f},{(y + s) * u:.3f});\n"
                   f"\\node[small] at ({(x + s / 2) * u:.3f},{(y + s / 2) * u:.3f}){{{lab}}};\n")
        if w > h:
            x, w = x + s, w - s
            if w < h:
                k += 1
        else:
            y, h = y + s, h - s
            if h < w:
                k += 1
    out.append(f"\\node[small,anchor=north] at ({a * u / 2:.2f},-.05){{{a}}};\\node[small,anchor=east] at (-.05,{b_ * u / 2:.2f}){{{b_}}};\n")
    return pic("".join(out))


OUT["04_squares"] = squares(21, 12, .2)


def euclid_tab(a, b_, size="\\footnotesize", gap="3mm"):
    """a = q*b + r in every line, then the next pair"""
    g_, rows = al.euclid(a, b_)
    assert g_ == gcd(a, b_)
    t = []
    for i, (x, y, q, r) in enumerate(rows):
        last = i == len(rows) - 1
        yy = f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{y}}}$}}" if last else f"\\rd{{{y}}}"
        rr = "0" if last else f"\\now{{{r}}}"
        t.append([str(x), "$=$", str(q), "$\\cdot$", yy, "$+$", rr, "$\\gcd(" + (f"{y},0)={y}$" if last else f"{y},{r})$")])
    return tab(t, "r@{\\,}c@{\\,}r@{\\,}c@{\\,}r@{\\,}c@{\\,}r@{\\hspace{" + gap + "}}l", head=False, size=size, rules=False, stretch=1.14)


OUT["04_euclid21"] = euclid_tab(21, 12, "\\small", "6mm")
OUT["04_euclid_big"] = euclid_tab(1970, 1066, "\\small", "6mm")
OUT["04_euclid_a"] = steps(3, [("$\\gcd(45,10)$", euclid_tab(45, 10) + "\\capt{$\\gcd=5$}"), ("$\\gcd(412,260)$", euclid_tab(412, 260) + "\\capt{$\\gcd=4$}"), ("$\\gcd(12345,678)$", euclid_tab(12345, 678) + "\\capt{$\\gcd=3$}")])
OUT["04_euclid_b"] = steps(3, [("$\\gcd(3768,1701)$", euclid_tab(3768, 1701) + "\\capt{$\\gcd=3$}"), ("$\\gcd(123,34)$", euclid_tab(123, 34) + "\\capt{$\\gcd=1$: relatively prime}"), ("$\\gcd(103,24)$", euclid_tab(103, 24) + "\\capt{$\\gcd=1$: relatively prime}")])
assert [gcd(*p) for p in ((45, 10), (412, 260), (12345, 678), (3768, 1701), (123, 34), (103, 24), (1970, 1066))] == [5, 4, 3, 3, 1, 1, 2]


# ------------------------------------------------------------------ inverses
def tries(b_, n):
    t = [["$x$"] + [str(x) for x in range(1, n)], [f"${b_}x$"] + [str(b_ * x) for x in range(1, n)],
         [f"$\\bmod{{{n}}}$"] + [f"\\colorbox{{c-goodbg}}{{$\\mathbf{{1}}$}}" if b_ * x % n == 1 else str(b_ * x % n) for x in range(1, n)]]
    return tab(t, "l" + "c" * (n - 1), head=False, size="\\footnotesize", stretch=1.15, sep="3.4pt")


assert pow(5, -1, 7) == 3 and pow(5, -1, 8) == 5 and gcd(6, 8) == 2
OUT["04_inv_small"] = steps(3, [
    ("$5^{-1}\\bmod7$", tries(5, 7) + "\\capt{$5\\cdot3=15=2\\cdot7+1$\\\\so $5^{-1}=\\mathbf3$}"),
    ("$5^{-1}\\bmod8$", tries(5, 8) + "\\capt{$5\\cdot5=25=3\\cdot8+1$\\\\so $5^{-1}=\\mathbf5$}"),
    ("$6^{-1}\\bmod8$", tries(6, 8) + "\\capt{Never 1, because $\\gcd(6,8)=2$.\\\\\\bad{No inverse.}}"),
])

# every rest is written with 73 and 20
inv, rows = al.eea_rows(73, 20)
t = [["", "times 73", "", "times 20", "", "", "how we got this line"]]
AB = [(None, (1, 0, 73))] + [(q, B) for q, A, B in rows]
for i, (q, (x, y, z)) in enumerate(AB):
    assert x * 73 + y * 20 == z
    last = z == 1
    how = "start" if i == 0 else "start" if i == 1 else f"line {i - 1} $-$ \\now{{{q}}} $\\cdot$ line {i}\\enspace\\muted{{because ${AB[i - 2][1][2]}={q}\\cdot{AB[i - 1][1][2]}+{z}$}}"
    t.append([f"\\muted{{{i + 1}}}", f"${signed(x)}\\cdot73$", "$+$", f"$\\mathbf{{{signed(y)}}}\\cdot20$" if last else f"${signed(y)}\\cdot20$", "$=$", f"\\good{{{z}}}" if last else str(z), how])
OUT["04_combi"] = tab(t, "l@{\\hspace{4mm}}r@{\\,}c@{\\,}r@{\\,}c@{\\,}r@{\\hspace{8mm}}l", size="\\small")
assert AB[-1][1] == (-3, 11, 1)


def eea_rounds(m, b_):
    """the eight steps of the class algorithm, one panel for every round"""
    inv, rows = al.eea_rows(m, b_)
    out = []
    for i in range(1, len(rows)):
        _, A, B = rows[i - 1]
        q, A2, B2 = rows[i]
        T = tuple(x - q * y for x, y in zip(A, B))
        assert T == B2 and A2 == B

        def v(t):
            return "(" + ",".join(str(x) for x in t) + ")"
        work = ",\\ ".join(f"{x}-{q}\\cdot{signed(y)}" for x, y in zip(A, B))
        out.append((f"Round {i}:\\enspace $A={v(A)}$,\\enspace $B={v(B)}$",
                    f"$B_3={B[2]}$ is not 0 and not 1: go on\\\\[.6mm]"
                    f"$Q=\\lfloor{A[2]}/{B[2]}\\rfloor=\\mathbf{{{q}}}$\\\\[.6mm]"
                    f"$T=({work})$\\\\[.4mm]$=\\mathbf{{{v(T)}}}$\\\\[.6mm]"
                    f"\\rd{{new}} $A$ = old $B$ $={v(B)}$\\\\\\rd{{new}} $B=T={v(T)}$"))
    return steps(2, out), inv


OUT["04_inv20"], i20 = eea_rounds(73, 20)
assert i20 == 11 and 20 * 11 == 220 == 3 * 73 + 1


def both(m, b_, extra=""):
    g_, inv, rows = al.eea_table(m, b_)
    # the class table stops at b = 1
    keep = []
    for r in rows:
        keep.append(r)
        if r[2] == 1:
            break
    a = eea_tex(keep, m, b_, inv).replace("\\small", "\\footnotesize").replace("@{\\hspace{6mm}}", "@{\\hspace{4mm}}")
    b = eea_abc(m, b_).replace("\\small", "\\footnotesize").replace("@{\\hspace{5mm}}", "@{\\hspace{3mm}}")
    return steps(12, [("Class table", a, "raster multicolumn=7"), ("The same with $A$ and $B$", b, "raster multicolumn=5")]), inv


OUT["04_inv34"], i34 = both(123, 34)
OUT["04_inv11"], i11 = both(122, 11)
OUT["04_inv131"], i131 = both(200, 131)
OUT["04_inv550"], i550 = both(1759, 550)
assert (i34, i11, i131, i550) == (76, 111, 171, 355)
assert 34 * 76 == 2584 == 21 * 123 + 1 and 11 * 111 == 1221 == 10 * 122 + 1 and 131 * 171 == 22401 == 112 * 200 + 1 and 131 * -29 == -3799 == -19 * 200 + 1 and 550 * 355 == 195250 == 111 * 1759 + 1


# ------------------------------------------------------------------ permutations
def compose(p, x):
    """place i of the result gets element p[i] of x"""
    return [x[i - 1] for i in p]


def invert(p):
    out = [0] * len(p)
    for place, v in enumerate(p, 1):
        out[v - 1] = place
    return out


def perm_pic(p, x, names=("$x$", "$P$", "$P(x)$"), hot=(1, 2, 3)):
    """places, x, P and the result; arrows for the first places"""
    n, y = len(p), compose(p, x)
    g = Grid(.98, .5, "\\small")
    for i in range(n):
        g.text(-.85, i, str(i + 1), "c-mute", font="\\scriptsize")
        g.cell(0, i, str(x[i]), "k1" if i + 1 in [p[h - 1] for h in hot] else None)
        g.cell(2.3, i, str(p[i]), "c-nowbg" if i + 1 in hot else None, "c-now", True)
        g.cell(3.3, i, str(y[i]), "c-goodbg" if i + 1 in hot else None, "c-good", True)
    g.text(-.85, -.8, "place", "c-mute", anchor="east", font="\\scriptsize")
    for r, t in zip((0, 2.3, 3.3), names):
        g.text(r, -.8, t, "c-mute", anchor="east")
    s = g.tex()
    ar = "".join(f"\\draw[line width=.9pt,draw=c-now,-{{Stealth[length=1.6mm]}}] ({(p[h - 1] - 1) * .98:.2f},{-.29})--({(h - 1) * .98:.2f},{-2.3 * .5 + .28:.2f});\n" for h in hot)
    return s.replace("\\end{tikzpicture}", ar + "\\end{tikzpicture}")


def inverse_pic(p, name="$P$"):
    """write places above, numbers below; sort by the numbers"""
    n, q = len(p), invert(p)
    g = Grid(.98, .5, "\\small")
    for i in range(n):
        g.cell(0, i, str(i + 1), "c-soft", "c-mute")
        g.cell(1, i, str(p[i]), "c-nowbg", "c-now", True)
        g.cell(3.2, i, str(i + 1), "c-nowbg", "c-now", True)
        g.cell(4.2, i, str(q[i]), "c-goodbg", "c-good", True)
    for r, t in ((0, "place"), (1, name), (3.2, "number, sorted"), (4.2, f"its place $={name[1:-1]}^{{-1}}$")):
        g.text(r, -.8, t, "c-mute", anchor="east")
    s = g.tex()
    ar = "".join(f"\\draw[line width=.7pt,draw=c-read!70,-{{Stealth[length=1.4mm]}}] ({i * .98:.2f},{-1.5 * .5 - .02:.2f})--({(p[i] - 1) * .98:.2f},{-2.7 * .5 + .02:.2f});\n" for i in range(n))
    return s.replace("\\end{tikzpicture}", ar + "\\end{tikzpicture}")


def d(s):
    return [int(c) for c in s]


Pa, xa = d("159742638"), d("578632149")
assert invert(Pa) == d("168527493") and compose(Pa, xa) == d("539167284") and compose(invert(Pa), compose(Pa, xa)) == xa
OUT["04_perm_apply"] = perm_pic(Pa, xa)
OUT["04_perm_inv"] = inverse_pic(Pa)
OUT["04_perm_back"] = perm_pic(invert(Pa), compose(Pa, xa), ("$P(x)$", "$P^{-1}$", "$x$"))
P5 = [1, 3, 5, 2, 4]                                       # final 2018, Q5
assert invert(P5) == [1, 4, 2, 5, 3] and compose(P5, invert(P5)) == [1, 2, 3, 4, 5]
OUT["04_perm_5"] = inverse_pic(P5, "$p$")
OUT["04_perm_5b"] = perm_pic(P5, invert(P5), ("$p^{-1}$", "$p$", "$p\\cdot p^{-1}$"), hot=(2,))
Pb, Pc = [3, 8, 5, 10, 9, 4, 6, 1, 7, 2], [2, 8, 5, 10, 9, 4, 6, 1, 7, 3]
assert invert(Pb) == [8, 10, 1, 6, 3, 7, 9, 2, 5, 4] and invert(Pc) == [8, 1, 10, 6, 3, 7, 9, 2, 5, 4]
idn = list(range(1, 11))
assert compose(Pb, invert(Pb)) == idn == compose(Pc, invert(Pc)) == compose(invert(Pc), Pc)
assert invert([1, 4, 3, 2]) == [1, 4, 3, 2] and invert([2, 3, 4, 5, 1]) == [5, 1, 2, 3, 4]


def pt(p, c="", h=()):
    return [f"\\{c}{{{v}}}" if c else str(v) for v in p]


OUT["04_perm_ten"] = tab([["place"] + pt(idn), ["$P$"] + pt(Pb, "now"), ["$P^{-1}$"] + pt(invert(Pb), "good")], "l" + "c" * 10, size="\\small", stretch=1.1)
OUT["04_perm_ex"] = tab([["place"] + pt(idn), ["$P$"] + pt(Pc, "now"), ["$P^{-1}$"] + pt(invert(Pc), "good")], "l" + "c" * 10, size="\\small", stretch=1.1)


# ------------------------------------------------------------------ the picture for the home page
def wheel(n, k, r=1.05):
    b = [f"\\draw[c-line,line width=.8pt] (0,0) circle ({r});\n"]
    for i in range(n):
        a = 90 - 360 * i / n
        b.append(f"\\node[{'gN' if i == k else 'gW'},minimum size=5.6mm] at ({a:.1f}:{r}){{{i}}};\n")
    return "".join(b)


OUT["04_card"] = pic(wheel(7, 4) + "\\draw[msg] (90:.62) arc (90:-115.7:.62);\\node[font=\\large,anchor=west] at (1.7,.45){$11\\bmod7=4$};\\node[font=\\large,anchor=west] at (1.7,-.4){$34^{-1}\\bmod123=\\mathbf{76}$};\n")
