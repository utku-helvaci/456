"""Small lists for the all-in-one PDFs and the cards, made from data.py."""
import re

import data as da

OUT = {}

# which problems get the violet label "not in the lecture notes", which topics get the green badge (cmpe455.sty reads this file)
OUT["00_extra"] = ("".join(f"\\markextra{{{x}}}%\n" for x in da.EXTRA)
                   + "".join(f"\\markfinal{{{int(t[0][:2])}}}%\n" for t in da.FINAL))
# the problem titles with real signs (550⁻¹ mod 1759) for the bookmarks at the side of the PDF viewer
OUT["00_titles"] = "".join(f"\\bmtitle{{{no}.{n}}}{{" + re.sub(r"([{}_%#&])", r"\\\1", title) + "}%\n"
                           for no in da.TEXT for kind, n, title, _, _ in da.outline(no) if kind == "problem")
for _kind, _list in (("final", da.FINAL), ("midterm", da.MIDTERM)):
    OUT[f"00_inputs_{_kind}"] = "".join(f"\\clearpage\\input{{{t[0]}}}\n" for t in _list)
# one picture per topic for the home page of the website (cards.tex makes one PDF page of each)
OUT["00_cards"] = "".join(f"\\begin{{preview}}\\fig{{{t[4]}}}\\end{{preview}}\n" for t in da.TOPICS)

SUP, SUB = "⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "₀₁₂₃₄₅₆₇₈₉ᵢ"


def tex_text(s):
    """the words of data.EXAMS (with ⁻¹ and ₃ in them) for LaTeX"""
    s = s.replace("{", "\\{").replace("}", "\\}")
    s = re.sub(f"[{SUP}]+", lambda m: "$^{" + "".join("0123456789-"[SUP.index(c)] for c in m[0]) + "}$", s)
    s = re.sub(f"[{SUB}]+", lambda m: "$_{" + "".join("0123456789i"[SUB.index(c)] for c in m[0]) + "}$", s)
    s = s.replace("x$^{6}$+x$^{2}$+1", "$x^6+x^2+1$")
    for a, b in (("×", "$\\times$"), ("·", "$\\cdot$"), ("–", "--"), ("’", "'")):
        s = s.replace(a, b)
    assert s.isascii(), s
    return s


def exams(kind):
    """one table per paper: question, what it asks, where the answer is"""
    out = []
    for key, (name, k) in da.PAPERS.items():
        if k != kind:
            continue
        rows = []
        for paper, q, what, places in da.EXAMS:
            if paper != key:
                continue
            seen, where = {}, []
            for pl in places:                               # several answer boxes of one topic: one link to the first of them
                typ, topic, n, final = da.place(pl)
                if typ == "q" and topic in seen:
                    seen[topic][0] = f"answers in topic {topic}"
                    continue
                item = [f"Problem {topic}.{n}" if typ == "p" else f"answer in topic {topic}", f"{typ}:{topic}.{n}", final == (kind == "final")]
                where.append(item)
                if typ == "q":
                    seen[topic] = item
            cell = ", ".join(f"\\hyperref[{label}]{{{text}}} \\muted{{({'from ' if text[:7] == 'answers' else ''}p.~\\pageref{{{label}}})}}" if here else
                             f"\\muted{{{text}, {'midterm' if kind == 'final' else 'final'} PDF}}" for text, label, here in where)
            rows.append(f"{q.replace('–', '--')} & {tex_text(what)} & \\leavevmode {cell or chr(92) + 'muted{not a topic of this year}'}\\\\\n")
        out.append(f"\\begin{{minipage}}{{\\linewidth}}{{\\bfseries {name}\\par}}\\vspace{{1mm}}\n{{\\footnotesize\\renewcommand{{\\arraystretch}}{{1.12}}\\begin{{tabularx}}{{\\linewidth}}{{@{{}}p{{1.25cm}}>{{\\hsize=.92\\hsize}}L>{{\\hsize=1.08\\hsize}}L@{{}}}}\\toprule\n"
                   + "".join(rows) + "\\bottomrule\\end{tabularx}\\par}\\end{minipage}\\par\\vspace{4mm}\n")
    return "".join(out)


OUT["00_exams_final"] = exams("final")
OUT["00_exams_midterm"] = exams("midterm")
