"""Pictures of topic 11 (groups, rings, fields, polynomials, GF(2^n))."""
import algos as al
from algos import P, bits2p, deg, p2bits, padd, pdiv, peea, pgcd, pmul, pred, pstr
from figs import Grid, bitrow, eea_abc, eea_tex, pic, steps, tab

OUT = {}


def m(p):
    return "$" + pstr(p) + "$"


# ------------------------------------------------------------------ polynomials written in columns
def cells(p, top, mark=None, col="c-now", bold=None):
    out, first = [], True
    for e in range(top, -1, -1):
        c = p.get(e, 0)
        if not c:
            out.append("")
            continue
        body = pstr({e: abs(c)})
        s = ("-" if c < 0 else "" if first else "+")
        t = f"${s}{body}$"
        if e == mark:
            t = f"\\textcolor{{{col}}}{{$\\mathbf{{{s}{body}}}$}}"
        elif bold:
            t = f"\\textcolor{{{bold}}}{{$\\mathbf{{{s}{body}}}$}}"
        out.append(t)
        first = False
    return out


def longdiv(a, b, n=None, bname="b(x)", size="\\footnotesize", end="rest"):
    """long division in columns; the terms that cancel are orange, the rest is green"""
    q, r, rows = pdiv(a, b, n)
    top = deg(a)
    sign = "$\\oplus$" if n == 2 else "$-$"
    out = [f"{{{size}\\renewcommand{{\\arraystretch}}{{1.1}}\\setlength{{\\tabcolsep}}{{1.1pt}}\\begin{{tabular}}{{@{{}}r@{{\\ }}{'r' * (top + 1)}@{{\\hspace{{3mm}}}}l@{{}}}}\n"]
    cur = pred(a, n)
    out.append(" & " + " & ".join(cells(cur, top, deg(cur))) + " & \\\\\n")
    for i, (left, (c, e), t, new) in enumerate(rows):
        out.append(f"{sign} & " + " & ".join(cells(t, top, deg(t))) + f" & \\rd{{$\\mathbf{{{pstr({e: c})}}}\\cdot {bname}$}}\\\\\n\\cmidrule(lr){{2-{top + 2}}}\n")
        last = i == len(rows) - 1
        if new:
            out.append(" & " + " & ".join(cells(new, top, None if last else deg(new), bold="c-good" if last else None)) + f" & {'\\good{' + end + '}' if last else ''}\\\\\n")
        else:
            out.append(" & " + " & " * top + f"\\good{{0}} & \\good{{{end} 0}}\\\\\n")
    return "".join(out) + "\\end{tabular}}", q, r


def longmul(f, g, n=None, gname="g(x)", size="\\footnotesize"):
    """f times g: one row for every term of f, then the sum"""
    top = deg(f) + deg(g)
    out = [f"{{{size}\\renewcommand{{\\arraystretch}}{{1.1}}\\setlength{{\\tabcolsep}}{{1.1pt}}\\begin{{tabular}}{{@{{}}{'r' * (top + 1)}@{{\\hspace{{3mm}}}}l@{{}}}}\n"]
    for e in sorted(f, reverse=True):
        t = pmul({e: f[e]}, g, None if n is None or n != 2 else 2)
        out.append(" & ".join(cells(t, top)) + f" & \\rd{{$\\mathbf{{{pstr({e: f[e]})}}}\\cdot {gname}$}}\\\\\n")
    s = pmul(f, g, n if n == 2 else None)
    out.append(f"\\cmidrule(lr){{1-{top + 1}}}\n" + " & ".join(cells(s, top, bold="c-good")) + " & \\good{sum}\\\\\n")
    return "".join(out) + "\\end{tabular}}", s


# ------------------------------------------------------------------ groups, rings, fields
lv = [("group", "A1--A4", "one operation: closed, associative, has 0, every $a$ has $-a$", "c-soft"), ("abelian group", "A5", "$a+b=b+a$", "k1"),
      ("ring", "M1--M3", "a second operation $\\cdot$: closed, associative, $a(b+c)=ab+ac$", "k5"), ("commutative ring", "M4", "$ab=ba$", "k2"),
      ("integral domain", "M5, M6", "has 1; if $ab=0$ then $a=0$ or $b=0$", "k4"), ("field", "M7", "every $a\\ne0$ has an inverse $a^{-1}$", "c-goodbg")]
b = []
for i, (n_, ax, t, c) in enumerate(lv):
    w = 11.8 - 0 * i
    b.append(f"\\draw[draw=c-mute,fill={c},line width=.6pt,rounded corners=.6mm] ({.45 * i:.2f},{-.62 * i:.2f}) rectangle (15.9,{-.62 * i - .56:.2f});\n"
             f"\\node[small,anchor=west] at ({.45 * i + .1:.2f},{-.62 * i - .28:.2f}){{\\textbf{{{n_}}}}};\\node[small,text=c-name] at (5.9,{-.62 * i - .28:.2f}){{{ax}}};\\node[small,anchor=west] at (6.9,{-.62 * i - .28:.2f}){{{t}}};\n")
b.append("\\draw[msg] (-.55,-.1)--(-.55,-3.6);\\node[tiny,rotate=90,anchor=south] at (-.6,-1.85){more and more rules};\n")
OUT["11_ladder"] = pic("".join(b))
OUT["11_examples"] = tab([
    ["Set", "Group (+)", "Ring", "Field", "Why"],
    ["integers $\\dots,-1,0,1,2,\\dots$", "\\good{yes}", "\\good{yes}", "\\bad{no}", "2 has no inverse ($1/2$ is not an integer)"],
    ["even integers", "\\good{yes}", "\\good{yes}", "\\bad{no}", "there is no 1"],
    ["$n\\times n$ matrices", "\\good{yes}", "\\good{yes}", "\\bad{no}", "$AB\\ne BA$"],
    ["$Z_n=\\{0,\\dots,n-1\\}$ mod $n$", "\\good{yes}", "\\good{yes}", "only if $n$ is prime", "mod 8: 2 has no inverse"],
    ["rational, real, complex numbers", "\\good{yes}", "\\good{yes}", "\\good{yes}", "we can always divide (not by 0)"],
], "lcccl", size="\\footnotesize")


def perm3(p, r):
    """(p o r): p[i] says which element of r comes to place i"""
    out = [r[i - 1] for i in p]
    b_ = []
    for i in range(3):
        b_.append(f"\\node[gW] (a{i}) at ({i * 1.1},1.1){{{p[i]}}};\\node[gW] (r{i}) at ({i * 1.1},0){{{r[i]}}};\\node[gT] (o{i}) at ({i * 1.1},-1.1){{{out[i]}}};\n")
    for i in range(3):
        col = ("c-now", "c-read", "c-bad")[i]
        b_.append(f"\\draw[line width=1pt,draw={col},-{{Stealth[length=1.6mm]}}] (a{i})--(r{p[i] - 1});\n\\draw[line width=1pt,draw={col},-{{Stealth[length=1.6mm]}}] (r{p[i] - 1})--(o{i});\n")
    b_.append("\\node[small,anchor=east] at (-.45,1.1){$p$};\\node[small,anchor=east] at (-.45,0){$r$};\\node[small,anchor=east] at (-.45,-1.1){$p\\circ r$};\n")
    return pic("".join(b_)), out


p1, o1 = perm3([2, 1, 3], [1, 3, 2])
p2, o2 = perm3([3, 2, 1], [1, 3, 2])
p3, o3 = perm3([2, 3, 1], [3, 1, 2])
assert (o1, o2, o3) == ([3, 1, 2], [2, 3, 1], [1, 2, 3])
OUT["11_perm"] = steps(3, [
    ("$(2\\,1\\,3)\\circ(1\\,3\\,2)$", p1 + "\\capt{First number of $p$ is 2: take the \\textbf{2nd} element of $r$, that is 3. Result $(3\\,1\\,2)$.}"),
    ("$(3\\,2\\,1)\\circ(1\\,3\\,2)$", p2 + "\\capt{Result $(2\\,3\\,1)$.}"),
    ("The inverse of $(2\\,3\\,1)$", p3 + "\\capt{$(3\\,1\\,2)$ brings back $(1\\,2\\,3)$. So it is the inverse.}"),
])


# ------------------------------------------------------------------ tables
def optable(n, f, mark=None, head="$\\times$", cw=.55, names=None):
    g = Grid(cw, .44)
    g.cell(-1, -1, head, "c-head!12", None, True)
    for i in range(n):
        g.cell(-1, i, names[i] if names else str(i), "c-head!8", None, True)
        g.cell(i, -1, names[i] if names else str(i), "c-head!8", None, True)
        for j in range(n):
            v = f(i, j)
            hot = mark is not None and v == mark
            g.cell(i, j, names[v] if names else str(v), "c-goodbg" if hot else None, "c-good" if hot else None, hot)
    return g.tex("baseline=(current bounding box.center)")


OUT["11_gf2"] = optable(2, lambda i, j: i ^ j, head="$+$", cw=.6) + "\\hspace{8mm}" + optable(2, lambda i, j: i & j, cw=.6)
OUT["11_gf7"] = optable(7, lambda i, j: i * j % 7, 1)
OUT["11_gf7inv"] = tab([["$w$", "1", "2", "3", "4", "5", "6"], ["$w^{-1}$"] + [f"\\good{{{pow(w, -1, 7)}}}" for w in range(1, 7)], ["$-w$"] + [str(-w % 7) for w in range(1, 7)]], "lcccccc", size="\\small")
OUT["11_z8"] = tab([["$x$", *map(str, range(8))], ["$2x\\bmod8$"] + [str(2 * x % 8) for x in range(8)]], "l" + "c" * 8, size="\\small")

# ------------------------------------------------------------------ inverse in GF(p)
g_, i550, r550 = al.eea_table(1759, 550)
assert i550 == 355 and 550 * 355 == 111 * 1759 + 1
OUT["11_inv550"] = eea_abc(1759, 550)
g_, i20, r20 = al.eea_table(73, 20)
assert i20 == 11 and 20 * 11 == 3 * 73 + 1
OUT["11_inv20"] = steps(2, [("Class table", eea_tex(r20, 73, 20, i20) + "\\capt{Stop when $b=1$. The answer is $t_2=11$.}"),
                            ("The same with $A$ and $B$", eea_abc(73, 20) + "\\capt{Stop when $B_3=1$. The answer is $B_2=11$.}")])
g123, i123, r123 = al.eea_table(321, 123)
assert g123 == 3 and i123 is None
OUT["11_inv123"] = tab([["$q$", "$m$", "$b$", "$r$", "", "$t_1$", "$t_2$", "$t_3$"]] + [[str(q), str(a), (f"\\bad{{{bb}}}" if r == 0 else str(bb)), str(r), "", f"${t1}$", f"${t2}$", f"${t3}$"] for q, a, bb, r, t1, t2, t3 in r123], "rrrr@{\\hspace{6mm}}c@{}rrr", size="\\small", stretch=1.1)
assert r123[-1][2] == 3

# ------------------------------------------------------------------ ordinary polynomials
f, g = P("x^3+x^2+2"), P("x^2-x+1")
s_, d_, pr = padd(f, g), padd(f, g, None, -1), pmul(f, g)
assert (pstr(s_, False), pstr(d_, False), pstr(pr, False)) == ("x^3+2x^2-x+3", "x^3+x+1", "x^5+3x^2-2x+2")
ld, q, r = longdiv(f, g, None, "g(x)")
assert (pstr(q, False), pstr(r, False)) == ("x+2", "x")
lm, _ = longmul(g, f, None, "f(x)")
OUT["11_ordinary"] = steps(2, [
    ("$f(x)+g(x)$", f"\\small $({pstr(f)})+({pstr(g)})$\\\\[1mm]$=\\mathbf{{{pstr(s_)}}}$\\capt{{Add the numbers in front of the same power.}}"),
    ("$f(x)-g(x)$", f"\\small $({pstr(f)})-({pstr(g)})$\\\\[1mm]$=\\mathbf{{{pstr(d_)}}}$\\capt{{Careful: $-(-x)=+x$ and $2-1=1$.}}"),
    ("$f(x)\\cdot g(x)$", lm + "\\capt{Every term of $g$ times $f$, then add.}"),
    ("$f(x):g(x)$", ld + f"\\capt{{Quotient $\\mathbf{{{pstr(q)}}}$, rest $\\mathbf{{{pstr(r)}}}$.}}"),
])
OUT["11_z7div"] = tab([["$x$", *map(str, range(1, 7))], ["$3x\\bmod7$"] + [f"\\good{{{3 * x % 7}}}" if 3 * x % 7 == 1 else str(3 * x % 7) for x in range(1, 7)]], "l" + "c" * 6, size="\\small")

# over GF(2), figure 4.4
f, g = P("x^7+x^5+x^4+x^3+x+1"), P("x^3+x+1")
ld, q, r = longdiv(f, g, 2, "g(x)")
assert pstr(q, False) == "x^4+1" and not r
lm, pr = longmul(g, f, 2, "f(x)")
assert pstr(pr, False) == "x^10+x^4+x^2+1"
sm = padd(f, g, 2)
assert pstr(sm, False) == "x^7+x^5+x^4"
OUT["11_gf2poly"] = steps(2, [
    ("$f(x)+g(x)$ and $f(x)-g(x)$ are the same", f"\\small ${pstr(sm)}$\\capt{{$x^3+x^3=0$, $x+x=0$, $1+1=0$.}}"),
    ("$f(x):g(x)$", ld + f"\\capt{{Quotient $\\mathbf{{{pstr(q)}}}$, rest 0. So $g(x)$ divides $f(x)$.}}"),
    ("$f(x)\\cdot g(x)$", lm + "\\capt{A column with two equal terms gives 0.}", "raster multicolumn=2"),
])

# exam: over Z6
f, g, mo = P("x^2+3x+1"), P("x^4-2x^3+2"), P("x^5+2x+1")
lm, raw = longmul(f, g, 6, "(x^4-2x^3+2)")
pr = pred(raw, 6)
assert pstr(raw, False) == "x^6+x^5-5x^4-2x^3+2x^2+6x+2" and pstr(pr, False) == "x^6+x^5+x^4+4x^3+2x^2+2"
ld, q, r = longdiv(pr, mo, 6, "(x^5+2x+1)")
assert pstr(r, False) == "x^4+4x^3+3x+1"
OUT["11_z6"] = steps(1, [
    ("1. Multiply every term with every term", lm),
    ("2. Take all coefficients mod 6", f"\\small $-5\\bmod6=1$,\\quad $-2\\bmod6=4$,\\quad $6\\bmod6=0$\\qquad$\\Rightarrow\\qquad\\mathbf{{{pstr(pr)}}}$"),
    ("3. The degree is 6, too high. Divide by $x^5+2x+1$ and keep the rest (always mod 6)", ld + "\\capt{First step: $2x^2-2x^2=0$ and $0x-x=-x=5x$.\\quad Second step: $5x-2x=3x$ and $2-1=1$.}"),
])
OUT["11_z6_ans"] = f"$\\mathbf{{{pstr(r)}}}$"

# irreducible
OUT["11_irr"] = steps(3, [
    ("$x^4+1$ over GF(2)", "\\small $x=1$: $1+1=0$ \\bad{zero}\\\\[1mm]So $(x+1)$ is a factor:\\\\$x^4+1=(x+1)(x^3+x^2+x+1)$\\\\[1mm]\\bad{reducible}"),
    ("$x^3+x+1$ over GF(2)", "\\small $x=0$: $0+0+1=1$\\\\$x=1$: $1+1+1=1$\\\\[1mm]No zero, so no factor of degree 1.\\\\Degree 3 = 1 + 2 is not possible.\\\\[1mm]\\good{irreducible}"),
    ("$x^2+2x+1$ and $x^2+2x+2$ over $Z_3$", tab([["$x$", "0", "1", "2"], ["$x^2+2x+1$", "1", "$4\\to1$", "$9\\to\\bad{0}$"], ["$x^2+2x+2$", "2", "$5\\to2$", "$10\\to1$"]], "lccc", size="\\footnotesize") + "\\capt{First: $(x+1)^2$, \\bad{reducible}.\\\\Second: no zero, \\good{irreducible}.}"),
])
assert pmul(P("x+1"), P("x^3+x^2+x+1"), 2) == P("x^4+1") and pmul(P("x+1"), P("x+1"), 3) == P("x^2+2x+1")
assert [sum(c * x ** e for e, c in P("x^2+2x+2").items()) % 3 for x in range(3)] == [2, 2, 1]

# gcd
a, b_ = P("x^6+x^5+x^4+x^3+x^2+x+1"), P("x^4+x^2+x+1")
gg, rows = pgcd(a, b_, 2)
assert pstr(gg, False) == "x^3+x^2+1" and len(rows) == 2
OUT["11_gcd"] = steps(2, [
    ("1. Divide $a(x)$ by $b(x)$", longdiv(a, b_, 2, "b(x)", end="rest $r$")[0]),
    ("2. Divide $b(x)$ by the rest $r(x)$", longdiv(b_, gg, 2, "r(x)")[0] + "\\capt{Rest 0: stop. The gcd is the \\textbf{last rest that was not 0}.}"),
])
a2, b2_ = P("x^6+1"), P("x^4+x^3+x^2")
g2, rows2 = pgcd(a2, b2_, 2)
assert pstr(g2, False) == "x^2+x+1"
OUT["11_gcd2"] = tab([["Divide", "by", "quotient", "rest"]] + [[m(x), m(y), m(q), (m(r) if r else "0")] for x, y, q, r in rows2], "llll", size="\\small")

# ------------------------------------------------------------------ GF(2^3)
NAMES = [pstr(bits2p(v)) if v else "0" for v in range(8)]
OUT["11_gf8names"] = tab([["number", *map(str, range(8))], ["bits", *[f"\\texttt{{{v:03b}}}" for v in range(8)]], ["polynomial", *[f"${n}$" for n in NAMES]]], "l" + "c" * 8, size="\\small")
mul3 = lambda i, j: al.gmul(i, j, 0b1011)
assert [mul3(6, 6), mul3(7, 5), mul3(5, 2), mul3(7, 4), mul3(6, 4)] == [2, 6, 1, 1, 5]
OUT["11_gf8"] = optable(8, lambda i, j: i ^ j, head="$\\oplus$", cw=.5) + "\\hspace{10mm}" + optable(8, mul3, 1, head="$\\otimes$", cw=.5)
OUT["11_gf8add"] = steps(4, [(f"${x}\\oplus{y}={x ^ y}$", bitrow(f"{x:03b}", left=str(x), lw=.5) + "\\\\[-.3mm]" + bitrow(f"{y:03b}", left=str(y), lw=.5) + "\\\\[-.3mm]" + bitrow(f"{x ^ y:03b}", dict.fromkeys(range(3), "c-goodbg"), left=str(x ^ y), lw=.5)) for x, y in ((2, 7), (6, 5), (7, 6), (4, 3))])


def mulpanel(x, y, mod=0b1011):
    X, Y_, M = bits2p(x), bits2p(y), bits2p(mod)
    raw_ = pmul(X, Y_, 2)
    dv, q_, r_ = longdiv(raw_, M, 2, "m(x)")
    allterms = "+".join(pstr({e1 + e2: 1}) for e1 in sorted(X, reverse=True) for e2 in sorted(Y_, reverse=True))
    v = p2bits(r_)
    return (f"${x}\\otimes{y}={v}$", f"\\small $({pstr(X)})({pstr(Y_)})$\\\\$={allterms}$" + (f"\\\\$={pstr(raw_)}$" if allterms != pstr(raw_) else "") + "\\\\[1mm]" + dv + f"\\capt{{rest ${pstr(r_)}$ = \\texttt{{{v:03b}}} = \\good{{{v}}}}}")


OUT["11_gf8mul"] = steps(3, [mulpanel(6, 6), mulpanel(7, 5), mulpanel(6, 4)])


def eeapoly(mv, bv, names=("m(x)", "b(x)")):
    """extended Euclid for polynomials: one panel per iteration and the class table"""
    M, B_ = bits2p(mv), bits2p(bv)
    inv, rows_ = peea(M, B_)
    pan = []
    for i in range(1, len(rows_)):
        Q, A, B = rows_[i]
        pA, pB = rows_[i - 1][1], rows_[i - 1][2]
        dv, q_, r_ = longdiv(pA[2], pB[2], 2, "B_3")
        assert q_ == Q and r_ == B[2]
        t2raw = f"{pstr(pA[1])}+({pstr(Q)})\\cdot({pstr(pB[1])})" if pB[1] != {0: 1} else f"{pstr(pA[1])}+({pstr(Q)})\\cdot1"
        pan.append((f"Iteration {i}: $A_3:B_3$, quotient $Q={pstr(Q)}$", f"\\begin{{adjustbox}}{{max width=\\linewidth}}{dv}\\end{{adjustbox}}" + f"\\\\[1.2mm]\\small new $B_2=A_2+Q\\cdot B_2$\\\\$={t2raw}$\\\\$={'\\mathbf{' if i == len(rows_) - 1 else ''}{pstr(B[1])}{'}' if i == len(rows_) - 1 else ''}$"))
    t = [["", "$Q$", "$A_2$", "$A_3$", "$B_2$", "$B_3$"]]
    for i, (Q, A, B) in enumerate(rows_):
        last = i == len(rows_) - 1
        t.append([("start" if i == 0 else str(i)), m(Q) if Q else "", m(A[1]), m(A[2]), (f"\\colorbox{{c-goodbg}}{{$\\mathbf{{{pstr(B[1])}}}$}}" if last else m(B[1])), (f"$\\mathbf{{{pstr(B[2])}}}$" if last else m(B[2]))])
    assert al.gmul(p2bits(inv), bv, mv) == 1
    return pan, tab(t, "llllll", size="\\small"), inv


pan4, tab4, inv4 = eeapoly(0b1011, 4)
assert p2bits(inv4) == 7
OUT["11_inv4"] = steps(2, pan4)
OUT["11_inv4_tab"] = tab4
# the same for 5 (problem sessions 2019 and 2022): one iteration is enough
pan5, tab5, inv5 = eeapoly(0b1011, 5)
assert p2bits(inv5) == 2 and al.gmul(2, 5, 0b1011) == 1 and len(pan5) == 1
OUT["11_inv5"] = steps(2, [mulpanel(2, 5), pan5[0]])
OUT["11_inv5_tab"] = tab5
# Z_10 is no field: 2, 4, 5, 6, 8 have no inverse
assert [b for b in range(1, 10) if al.euclid(10, b)[0] != 1] == [2, 4, 5, 6, 8]
OUT["11_z10"] = tab([["$x$", *map(str, range(1, 10))], ["$2x\\bmod10$"] + [str(2 * x % 10) for x in range(1, 10)]], "l" + "c" * 9, size="\\footnotesize")
OUT["11_z7inv"] = tab([["$x$", *map(str, range(1, 7))], ["$x^{-1}\\bmod7$"] + [f"\\good{{{pow(x, -1, 7)}}}" for x in range(1, 7)]], "l" + "c" * 6, size="\\footnotesize")

# ------------------------------------------------------------------ GF(2^8)
x57, x83 = 0x57, 0x83
OUT["11_byte"] = bitrow("01000101", {1: "c-nowbg", 5: "c-nowbg", 7: "c-nowbg"}, cw=.8, ch=.5, top=[f"$x^{7 - i}$" if i < 6 else ("$x$" if i == 6 else "1") for i in range(8)], left="\\{45\\}", lw=1.2).replace("\\tiny", "\\footnotesize")
assert x57 ^ x83 == 0xD4


def rows_xor(*lines, left=None, group=4):
    return "\\\\[-.3mm]\n".join(lines)


OUT["11_add57"] = bitrow(f"{x57:08b}", left="\\{57\\}", group=4) + "\\\\[-.3mm]" + bitrow(f"{x83:08b}", left="\\{83\\}", group=4) + "\\\\[-.3mm]" + bitrow(f"{x57 ^ x83:08b}", dict.fromkeys(range(8), "c-goodbg"), left="\\{D4\\}", group=4)


def xt(a):
    """one doubling as bits"""
    sh = a << 1
    r_ = al.xtime(a)
    top = a >> 7
    s = [bitrow(f"{a:08b}", {0: "c-nowbg"}, left=f"\\{{{a:02X}\\}}", group=4, lw=1.5), bitrow(f"{sh & 255:08b}", left="shift", group=4, lw=1.5)]
    if top:
        s.append(bitrow("00011011", {3: "c-readbg", 4: "c-readbg", 6: "c-readbg", 7: "c-readbg"}, left="$\\oplus$ \\hex{1B}", group=4, lw=1.5))
    s.append(bitrow(f"{r_:08b}", dict.fromkeys(range(8), "c-goodbg"), left=f"\\{{{r_:02X}\\}}", group=4, lw=1.5))
    return "\\\\[-.3mm]\n".join(s), r_


p_, r1 = xt(0x9E)
q_, r2 = xt(0x27)
assert (r1, r2) == (0x27, 0x4E)
OUT["11_xtime"] = steps(2, [
    ("$x\\cdot\\hex{9E}$: the first bit is \\now{1}", p_ + "\\capt{A 1 falls out on the left. It stands for $x^8$. So add \\{1B\\}.}"),
    ("$x\\cdot\\{27\\}$: the first bit is \\now{0}", q_ + "\\capt{Nothing falls out: only shift.}"),
])
# {26} x {9E}
f, g, MX = bits2p(0x26), bits2p(0x9E), bits2p(0x11B)
lm, pr = longmul(f, g, 2, "g(x)")
assert pstr(pr, False) == "x^12+x^7+x^2"
ld, q, r = longdiv(pr, MX, 2, "m(x)")
assert p2bits(r) == 0x2F
OUT["11_mul26a"] = steps(1, [("1. Multiply: one row for every term of $f(x)=x^5+x^2+x$", lm), ("2. Divide by $m(x)=x^8+x^4+x^3+x+1$ and keep the rest", ld)])
# {5A} x {7B} = {1B} (midterm 2022, Q4)
f5, g7 = bits2p(0x5A), bits2p(0x7B)
lm5, pr5 = longmul(f5, g7, 2, "g(x)")
assert pr5 == P("x^12+x^11+x^9+x^6+x^4+x^3+x^2+x")
ld5, q5, r5 = longdiv(pr5, MX, 2, "m(x)")
assert p2bits(r5) == 0x1B == al.gmul(0x5A, 0x7B) and q5 == P("x^4+x^3+x+1")
OUT["11_mul5a"] = steps(1, [("1. Multiply: one row for every term of $f(x)=x^6+x^4+x^3+x$", lm5), ("2. Divide by $m(x)=x^8+x^4+x^3+x+1$ and keep the rest", ld5)])
xs, v = [], 0x9E
for i in range(8):
    xs.append(v)
    v = al.xtime(v)
assert xs[:6] == [0x9E, 0x27, 0x4E, 0x9C, 0x23, 0x46] and xs[5] ^ xs[2] ^ xs[1] == 0x2F
used = [i for i in range(8) if 0x26 >> i & 1]
OUT["11_mul26b"] = tab([["", *[("$x^%d$" % i if i > 1 else ("$x$" if i else "$1$")) for i in range(6)]],
                        ["times \\{9E\\}", *[f"\\hex{{{w:02X}}}" if i not in used else f"\\colorbox{{c-goodbg}}{{\\textbf{{\\{{{w:02X}\\}}}}}}" for i, w in enumerate(xs[:6])]],
                        ["bits", *[f"\\texttt{{{w >> 4:04b} {w & 15:04b}}}" for w in xs[:6]]],
                        ["first bit above was 1?", "", *["\\now{yes}, $\\oplus\\hex{1B}$" if xs[i - 1] >> 7 else "no" for i in range(1, 6)]]], "lcccccc", size="\\footnotesize")
red = {e: p2bits(pdiv({e: 1}, MX, 2)[1]) for e in range(8, 15)}
assert [f"{red[e]:02X}" for e in range(8, 15)] == ["1B", "36", "6C", "D8", "AB", "4D", "9A"]
OUT["11_reduce"] = tab([["power", *[f"$x^{{{e}}}$" for e in red]], ["polynomial", *[m(bits2p(v)) for v in red.values()]], ["byte", *[f"\\hex{{{v:02X}}}" for v in red.values()]]], "lccccccc", size="\\scriptsize", stretch=1.25, sep="3.6pt")

pan, t_, inv = eeapoly(0x11B, 0x45)
assert p2bits(inv) == 0x31
OUT["11_inv45"], OUT["11_inv45_tab"] = steps(2, pan), t_
chk = pmul(bits2p(0x45), inv, 2)
OUT["11_inv45_check"] = longdiv(chk, MX, 2, "m(x)")[0]
OUT["11_inv45_prod"] = pstr(chk)
pan, t_, inv = eeapoly(0x11B, 0x83)
assert p2bits(inv) == 0x80 and len(pan) == 3
pan[2] = (pan[2][0], pan[2][1], "raster multicolumn=2")
OUT["11_inv83"], OUT["11_inv83_tab"] = steps(2, pan), t_
assert pmul(P("x^2+1"), P("x^2+4"), 7) == P("x^4+5x^2+4") and pmul(P("x^2+1"), P("x^3+1"), 2) == P("x^5+x^3+x^2+1")
OUT["11_card"] = "\\begin{tabular}{@{}r@{}}" + bitrow("01010111", left="\\{57\\}", group=4) + "\\\\[-.3mm]" + bitrow("10000011", left="$\\oplus$\\{83\\}", group=4) + "\\\\[-.3mm]" + bitrow("11010100", dict.fromkeys(range(8), "c-goodbg"), left="\\{D4\\}", group=4) + "\\end{tabular}"
