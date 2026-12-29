#!/usr/bin/env python3
"""Makes the website (GitHub Pages) from the notes PDFs, so anyone can read the
notes in a browser: no account, no app.

It writes, in the repository root:
  index.html                  home page: final topics, midterm topics, list of the exam questions
  notes/style.css             the look of all pages
  notes/<slug>.html           reading page: contents list, then the PDF's pages one under the other
  notes/img/<slug>/pNN.webp   one picture per page (header, page number and white rest cut off)
  notes/img/cards/*.webp      the small picture on each card (from gen/cards.pdf)

Usage:
  python3 make_site.py               redraw the pictures of every PDF
  python3 make_site.py 12_aes        redraw only these (names as in build.sh); the others
                                     are redrawn only if their page count changed
All HTML is rewritten every time. build.sh runs this after building the PDFs.
Needs PyMuPDF (import pymupdf) and Pillow with WebP support.
"""
import html
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import quote

import pymupdf
from PIL import Image

import data as da

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "notes"
WIDTH = 1400   # picture width in pixels: sharp on phones, small enough to load fast
QUALITY = 75   # WebP quality
# The part of an A4 page (595 x 842 pt) that can hold text: below the header line, above the page
# number, with 0.3 cm of white left and right (margins: see cmpe455.sty). The empty rest of a page is
# cut off too, so on a phone the notes read like one long page.
BAND = pymupdf.Rect(39.7, 65, 555.6, 780)
AIR = 7        # pt of white kept above and below the printed part

COURSE = "CMPE455 / CMSE456 · Security of Computer Systems and Networks · 2026–27 Fall"
ALL_PDF = {kind: f"00_Course_Info/CMPE455_All_{kind.title()}_Topics_Lecture_Notes.pdf" for kind in ("final", "midterm")}

# topic: name in build.sh, slug, PDF, number, title, one line, kind = "final" or "midterm" (list TOPICS in data.py)
DOCS = [dict(name=name, slug=name.replace("_", "-"), pdf=f"{folder}/{folder}_Lecture_Notes.pdf", num=int(name[:2]), title=title, line=line, kind=kind)
        for name, folder, title, line, _, kind in da.TOPICS]
ORDER = [d for d in DOCS if d["kind"] == "final"] + [d for d in DOCS if d["kind"] == "midterm"]            # the final topics come first
BADGE = {"final": '<span class="badge fin">FINAL EXAM</span>', "midterm": '<span class="badge mid">midterm topic</span>'}
EXTRA_TAG = '<span class="extra">not in the lecture notes</span>'
SHORT = {"final session 2026": "Final session 2026", "final 2019": "Final 2019", "final 2018": "Final 2018", "midterm session": "Midterm session 2025",
         "midterm 2022": "Midterm 2022", "midterm 2019": "Midterm 2019", "midterm 2018": "Midterm 2018"}

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%2314365d'/%3E"
           "%3Cpath d='M21 30v-8a11 11 0 0 1 22 0v8' fill='none' stroke='%237ddc9a' stroke-width='5'/%3E"
           "%3Crect x='14' y='29' width='36' height='24' rx='5' fill='white'/%3E"
           "%3Ccircle cx='32' cy='39' r='4' fill='%23e07a00'/%3E%3Cpath d='M32 40v7' stroke='%23e07a00' stroke-width='4' stroke-linecap='round'/%3E%3C/svg%3E")

CSS = """\
:root {
  --bg: #f5f7fa; --card: #ffffff; --ink: #1b2430; --muted: #556270; --line: #dbe2ea;
  --navy: #14365d; --link: #1f5fa8; --btn: #14365d; --soft: #eef3f9;
  --now: #b45f00; --good: #15803d; --good-soft: #eaf6ee;
  --extra-bg: #6b3fa0; --mid: #55657a; --note: #fff6ea;
  --paper: 0 1px 3px rgba(20,40,70,.14), 0 6px 16px rgba(20,40,70,.08);
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0e151d; --card: #16202b; --ink: #e6edf3; --muted: #a3b3c2; --line: #2a3747;
    --navy: #0b2440; --link: #8cc4ff; --btn: #2f6db3; --soft: #1b2733;
    --now: #ffb45e; --good: #1c8a48; --good-soft: #14291d;
    --extra-bg: #7b4fb5; --mid: #54667c; --note: #2a2115;
    --paper: 0 0 0 1px #2a3747;
  }
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body { margin: 0; background: var(--bg); color: var(--ink);
       font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
a { color: var(--link); }
:focus-visible { outline: 3px solid var(--now); outline-offset: 2px; }
.nb { white-space: nowrap; }
.wrap { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
.badge { flex: none; display: inline-block; color: #fff; font-size: .74rem; font-weight: 700; line-height: 1.6;
         padding: 0 8px; border-radius: 6px; white-space: nowrap; letter-spacing: .02em; }
.fin { background: var(--good); } .mid { background: var(--mid); }
.extra { display: inline-block; background: var(--extra-bg); color: #fff; font-size: .74rem; font-weight: 700;
         line-height: 1.5; padding: 0 8px; border-radius: 6px; white-space: nowrap; }
.reading { display: inline-block; background: var(--mid); color: #fff; font-size: .72rem; font-weight: 700;
           line-height: 1.5; padding: 0 7px; border-radius: 6px; white-space: nowrap; }

/* home page */
.top { background: var(--navy); color: #fff; padding: 34px 0 28px; }
.top .course { margin: 0; font-size: .95rem; opacity: .85; letter-spacing: .02em; }
.top h1 { margin: 6px 0 8px; font-size: clamp(1.8rem, 5vw, 2.6rem); line-height: 1.15; }
.top p { margin: 0; max-width: 46em; opacity: .92; }
.tag { display: inline-block; margin-top: 14px; padding: 3px 10px; border: 1px solid rgba(255,255,255,.5);
       border-radius: 999px; font-size: .82rem; }
main.wrap { padding-top: 26px; padding-bottom: 8px; }
section { margin: 0 0 38px; }
h2 { font-size: 1.35rem; margin: 0 0 14px; }
h2.kind { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 12px; margin-bottom: 4px; }
.under { margin: 0 0 14px; max-width: 52em; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(290px, 1fr)); gap: 16px; }
.card { position: relative; display: flex; flex-direction: column; background: var(--card); color: inherit; overflow: hidden;
        text-decoration: none; border: 1px solid var(--line); border-radius: 12px; }
.card.final { border-top: 4px solid var(--good); } .card.midterm { border-top: 4px solid var(--mid); }
.card:hover { border-color: var(--link); }
.card .badge { position: absolute; top: 8px; right: 8px; }
.card .pic { background: #fff; border-bottom: 1px solid var(--line); height: 158px; padding: 26px 16px 8px;
             display: flex; align-items: center; justify-content: center; }
.card .pic img { max-width: 100%; max-height: 100%; width: auto; height: auto; display: block; }
.card .page { padding: 0; align-items: flex-start; overflow: hidden; }
.card .page img { width: 100%; max-height: none; }
.card .page ~ .badge { display: none; }
.card .text { display: flex; flex-direction: column; gap: 6px; padding: 13px 16px 14px; flex: 1; }
.card .head { display: flex; align-items: center; gap: 10px; }
.num { flex: none; width: 2rem; height: 2rem; border-radius: 50%; background: var(--soft);
       display: inline-flex; align-items: center; justify-content: center; font-weight: 700; font-size: .95rem; }
.card h3 { margin: 0; font-size: 1.06rem; line-height: 1.3; }
.card p { margin: 0; color: var(--muted); font-size: .94rem; }
.card .foot { margin-top: auto; padding-top: 6px; display: flex; align-items: center; gap: 10px;
              font-size: .9rem; color: var(--muted); }
.card .read { margin-left: auto; background: var(--btn); color: #fff; font-weight: 600;
              padding: 6px 14px; border-radius: 8px; }
.box { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 16px 20px; }
.box h2 { margin-bottom: 8px; }
.note { color: var(--muted); font-size: .92rem; max-width: 52em; }
.tables { display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 18px; align-items: start; }
table.exams { width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--line); border-radius: 10px; font-size: .95rem; }
.exams caption { text-align: left; font-weight: 700; padding: 0 0 6px; }
.exams td { text-align: left; padding: 6px 12px; border-top: 1px solid var(--line); vertical-align: baseline; line-height: 1.4; }
.exams tr:first-child > * { border-top: 0; }
.exams td:first-child { white-space: nowrap; width: 3.6rem; font-weight: 600; }
.exams a { white-space: nowrap; }
.exams .w { display: block; }
.exams .none { color: var(--muted); }
.legend { list-style: none; margin: 8px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 6px 18px; }
.legend li { display: flex; align-items: center; gap: 7px; font-size: .95rem; }
.sw { flex: none; width: 22px; height: 14px; border-radius: 3px; border: 2px solid; }
.sw.now { background: #ffe2bd; border-color: #e07a00; } .sw.old { background: #d3e5fa; border-color: #1d62b5; }
.sw.good { background: #cdefd6; border-color: #15803d; } .sw.bad { background: #fbd9d7; border-color: #c62828; }
footer { border-top: 1px solid var(--line); padding: 18px 0 34px; color: var(--muted); font-size: .9rem; }
footer p { margin: 6px 0; }

/* reading pages */
.bar { position: sticky; top: 0; z-index: 10; background: var(--navy); color: #fff;
       box-shadow: 0 2px 8px rgba(0,0,0,.18); }
.bar .wrap { max-width: 980px; height: 52px; display: flex; align-items: center; gap: 8px; padding: 0 12px; }
.bar a { color: #fff; text-decoration: none; white-space: nowrap; }
.bar .back { font-weight: 600; padding: 5px 4px; }
.bar .badge { box-shadow: 0 0 0 1px rgba(255,255,255,.6); }
.bar .title { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
              font-size: .95rem; opacity: .9; }
.bar .btn { padding: 5px 11px; border-radius: 8px; font-size: .9rem; font-weight: 600;
            background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.35); }
.bar .btn:hover { background: rgba(255,255,255,.24); }
.intro { max-width: 980px; margin: 0 auto; padding: 18px 20px 4px; }
.intro h1 { font-size: 1.45rem; margin: 0 0 4px; line-height: 1.25; }
.intro p { margin: 0; color: var(--muted); font-size: .93rem; }
.intro .remark { margin: 10px 0; padding: 9px 14px; color: var(--ink); font-size: 1rem;
                 background: var(--note); border: 2px dashed var(--now); border-radius: 8px; }
.toc { max-width: 956px; margin: 12px auto 4px; background: var(--card); border: 1px solid var(--line);
       border-radius: 10px; padding: 10px 18px 12px; scroll-margin-top: 62px; }
.toc h2 { font-size: 1rem; margin: 0 0 4px; }
.toc ul { list-style: none; margin: 0; padding: 0; columns: 2 300px; column-gap: 30px; }
.toc li { break-inside: avoid; }
.toc a { display: flex; gap: 10px; padding: 3px 0; text-decoration: none; line-height: 1.35; }
.toc a:hover .n { text-decoration: underline; }
.toc .n { flex: 1; min-width: 0; overflow-wrap: anywhere; }
.toc .p { color: var(--muted); font-size: .88rem; font-variant-numeric: tabular-nums; }
.toc .section a { font-weight: 600; margin-top: 3px; }
.toc .subsection a, .toc .problem a, .toc .qa a { padding-left: 14px; font-size: .95rem; }
.toc .subsection .n { font-style: italic; }
.toc .qa .n::before { content: "? "; font-weight: 700; color: var(--now); }
.pill { display: inline-block; font-size: .72rem; font-weight: 700; color: var(--now); border: 1px solid currentColor;
        border-radius: 999px; padding: 0 7px; white-space: nowrap; }
.toc .legend { margin-top: 8px; padding-top: 8px; border-top: 1px solid var(--line); columns: auto; }
.pages { max-width: 980px; margin: 0 auto; padding: 12px 12px 8px; display: flex; flex-direction: column; gap: 12px; }
.pg { background: #fff; box-shadow: var(--paper); border-radius: 3px; scroll-margin-top: 60px; }
.pg .im { position: relative; }
.pg img { display: block; width: 100%; height: auto; }
.pg .no { display: block; text-align: center; color: #5c6976; font-size: .78rem; line-height: 1; padding: 2px 0 7px; }
.pg .t { position: absolute; left: 0; width: 1px; height: 1px; scroll-margin-top: 60px; }
.pn { max-width: 980px; margin: 0 auto; padding: 14px 12px 44px; display: flex; flex-wrap: wrap; gap: 10px;
      justify-content: space-between; }
.pn a { flex: 1 1 200px; background: var(--card); border: 1px solid var(--line); border-radius: 10px;
        padding: 10px 14px; text-decoration: none; font-weight: 600; }
.pn a:hover { border-color: var(--link); }
.pn .next { text-align: right; }
.pn small { display: block; font-weight: 400; color: var(--muted); }
@media (max-width: 600px) {
  .pages { padding: 8px 6px; gap: 8px; }
  .toc { margin-left: 6px; margin-right: 6px; padding: 10px 14px 12px; }
  .exams td { padding: 6px 9px; }
}
@media (max-width: 520px) {
  .bar .title, .bar .badge { display: none; }
  .bar .back { margin-right: auto; }
}
"""

LEGEND = [("now", "this step; a message on its way"), ("old", "a value we read; a public key"), ("good", "the answer; right, allowed"), ("bad", "wrong; an attacker; a private key")]


def e(text):
    """for HTML; words like Wi-Fi and SHA-512 are never split over two lines"""
    return re.sub(r"\b(Wi-Fi|SHA-512|CRC-32|S-box(?:es)?|PC-[12]|[A-Z]-[A-Z0-9])\b", r'<span class="nb">\1</span>', html.escape(text))


plain = html.escape             # inside of attributes


def url(path):
    return plain(quote(path))


def legend(pad, labels=False):
    items = [f'<span class="sw {c}"></span>{t}' for c, t in LEGEND]
    if labels:
        items += [EXTRA_TAG + "a problem or remark that we added", '<span class="reading">for reading</span>the lecturer calls this part “for reading”']
    return f'<ul class="legend">\n' + "".join(f"{pad}  <li>{t}</li>\n" for t in items) + f"{pad}</ul>"


def nice(text):
    """a title from data.words() as HTML: X_A gets a real small A, and a line does not end inside of "k = 3" or "mod 7\""""
    text = re.sub(r"(?<![A-Za-z0-9])([A-Za-z])_([A-Za-z0-9]+)", r"\1<sub>\2</sub>", e(text))
    return re.sub(r" (=|mod|⊕|·) ", "&nbsp;\\1&nbsp;", text)


def head(title, description, css_href):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{plain(title)}</title>
<meta name="description" content="{plain(description)}">
<meta property="og:title" content="{plain(title)}">
<meta property="og:description" content="{plain(description)}">
<meta property="og:type" content="website">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{css_href}">
</head>
"""


def strip(page):
    """The printed part of a page, as a rectangle over the full width of BAND."""
    z = 1.0
    band = pymupdf.Rect(0, BAND.y0, page.rect.width, BAND.y1)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=band, colorspace=pymupdf.csGRAY, alpha=False)
    img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
    x0, y0, x1, y1 = (v / z for v in img.point(lambda v: 255 if v < 245 else 0).getbbox())
    y0, y1 = y0 + BAND.y0, y1 + BAND.y0
    if x0 < BAND.x0 or x1 > BAND.x1 or y1 > BAND.y1 - 2:
        print(f"  warning: page {page.number + 1} prints outside the kept area ({x0:.0f}, {y0:.0f}, {x1:.0f}, {y1:.0f}); widen BAND in make_site.py")
    return pymupdf.Rect(BAND.x0, max(BAND.y0, y0 - AIR), BAND.x1, min(BAND.y1, y1 + AIR))


def picture(page, clip, width, path):
    zoom = width / clip.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=clip, alpha=False)
    Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(path, "WEBP", quality=QUALITY, method=6)


def render(doc):
    """All page pictures of one topic."""
    folder = OUT / "img" / doc["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("p*.webp"):
        old.unlink()
    with pymupdf.open(ROOT / doc["pdf"]) as pdf:
        for i, page in enumerate(pdf):
            picture(page, strip(page), WIDTH, folder / f"p{i + 1:02d}.webp")
        return f"pictures: {doc['slug']} ({pdf.page_count} pages)"


def render_cards():
    """gen/cards.pdf has one small picture per topic, in the order of data.TOPICS."""
    folder = OUT / "img" / "cards"
    folder.mkdir(parents=True, exist_ok=True)
    pics = {}
    with pymupdf.open(HERE / "gen" / "cards.pdf") as pdf:
        assert pdf.page_count == len(DOCS), "cards.pdf must have one page per topic"
        for doc, page in zip(DOCS, pdf):
            path = folder / f"{doc['num']:02d}.webp"
            r = page.rect
            picture(page, r, r.width * min(520 / r.width, 250 / r.height), path)                # twice the size on the page: sharp on phones
            with Image.open(path) as im:
                pics[doc["slug"]] = (path.name, *im.size)
    for kind, name in ALL_PDF.items():
        path = folder / f"all-{kind}.webp"
        with pymupdf.open(ROOT / name) as pdf:                                                  # top of its contents page
            picture(pdf[0], pymupdf.Rect(42, 62, 553, 300), 520, path)
            pics[kind] = (pdf.page_count, path.name, *Image.open(path).size)
    return pics


def contents(pdf, strips, no):
    """Headings, problems and exam questions of a topic: (kind, number, title, label, page, place in % of the picture, id)."""
    marks = [(level, " ".join(text.split()), page, dest["to"].y) for level, text, page, dest in pdf.get_toc(simple=False)]
    names = pdf.resolve_names()
    items = da.outline(no)
    heads = iter(marks)
    out = []
    for kind, n, title, _, label in items:
        if kind == "qa":
            dest = names[f"q.{no}.{n}"]
            page, y, tid = dest["page"] + 1, dest["to"][1], f"question-{no}-{n}"
        else:
            level, text, page, y = next(heads)
            assert (level == 1) == (kind == "section") and (kind != "problem" or text.startswith(f"Problem {no}.{n}: {title}")), (no, kind, title, text)
            tid = {"section": "part", "subsection": "sub", "problem": f"problem-{no}"}[kind] + f"-{n}"
        r = strips[page - 1]
        y = pdf[page - 1].rect.height - y                                                       # the PDF counts from the page bottom
        out.append((kind, n, title, label, page, max(0.0, min(100.0, (y - 3 - r.y0) / r.height * 100)), tid))
    assert next(heads, None) is None, f"topic {no}: more bookmarks than headings"
    return out


ASKED = {}                      # ("p", 9, 2) -> ["Final 2019, Q10"]
for _paper, _q, _, _places in da.EXAMS:
    for _pl in _places:
        _kind, _no, _n, _ = da.place(_pl)
        ASKED.setdefault((_kind, _no, _n), []).append(f"{SHORT[_paper]}, {_q}")


def reader_html(doc, toc, sizes, prev_doc, next_doc):
    n_pages, slug, num, title = len(sizes), doc["slug"], doc["num"], doc["title"]
    what = "Final exam topic" if doc["kind"] == "final" else "Midterm topic"
    out = [head(f"{num} · {title} – CMPE455 notes", f"CMPE455 / CMSE456 Security of Computer Systems and Networks, study notes. {what}. {title}: {doc['line']}", "style.css")]
    remark = "".join(f'  <p class="remark"><strong>{e(a)}</strong> {e(b)}</p>\n' for a, b in [da.NOTES[num]]) if num in da.NOTES else ""
    out.append(f"""<body>
<header class="bar"><div class="wrap">
  <a class="back" href="../index.html">‹ All topics</a>
  {BADGE[doc["kind"]]}<span class="title">{num} · {e(title)}</span>
  <a class="btn" href="#contents">Contents</a>
  <a class="btn" href="../{url(doc['pdf'])}" download>PDF</a>
</div></header>
<div class="intro">
  <h1>{num} · {e(title)}</h1>
  <p>{BADGE[doc["kind"]]} {n_pages} pages. On a phone, turn it sideways or pinch to zoom.</p>
{remark}
</div>
<nav class="toc" id="contents" aria-label="Contents">
  <h2>Contents</h2>
  <ul>
""")
    for kind, n, text, label, page, _, tid in toc:
        tags = [f'<span class="pill">{e(x)}</span>' for x in ASKED.get(("p" if kind == "problem" else "q", num, n), [])] if kind in ("problem", "qa") else []
        if kind == "problem" and f"{num}.{n}" in da.EXTRA:
            tags.append(EXTRA_TAG)
        if label:
            tags.append(f'<span class="reading">{e(label)}</span>')
        name = f"{num}.{n} {nice(text)}" if kind == "problem" else nice(text)
        out.append(f'    <li class="{kind}"><a href="#{tid}"><span class="n">{" ".join([name] + tags)}</span><span class="p">{page}</span></a></li>\n')
    out.append("  </ul>\n  " + legend("  ") + '\n</nav>\n<main class="pages">\n')
    for i in range(1, n_pages + 1):
        lazy = "" if i < 2 else ' loading="lazy"'
        here = [t for t in toc if t[4] == i]
        alt = f"Page {i} of {n_pages}" + (": " + "; ".join((f"Problem {num}.{t[1]} " if t[0] == "problem" else "") + t[2] for t in here) if here else "")
        w, h = sizes[i - 1]
        out.append(f'  <div class="pg" id="p{i}"><div class="im"><img src="img/{slug}/p{i:02d}.webp" width="{w}" height="{h}" alt="{plain(alt)}"{lazy} decoding="async">'
                   + "".join(f'<span class="t" id="{t[6]}" style="top:{t[5]:.2f}%"></span>' for t in here)
                   + f'</div><span class="no" aria-hidden="true">{i}</span></div>\n')
    out.append('</main>\n<nav class="pn" aria-label="Other topics">\n')
    if prev_doc:
        out.append(f'  <a href="{prev_doc["slug"]}.html"><small>‹ Previous</small>{prev_doc["num"]} · {e(prev_doc["title"])}</a>\n')
    out.append('  <a href="../index.html"><small>Back to</small>All topics</a>\n')
    if next_doc:
        out.append(f'  <a class="next" href="{next_doc["slug"]}.html"><small>Next ›</small>{next_doc["num"]} · {e(next_doc["title"])}</a>\n')
    out.append("</nav>\n</body>\n</html>\n")
    return "".join(out)


def card(href, pic, number, title, line, n_pages, kind, button="Read", attr="", page=False):
    name, w, h = pic
    num = f'<span class="num">{number}</span>' if number else ""
    return (f'      <a class="card {kind}" href="{href}"{attr}>\n'
            f'        <div class="pic{" page" if page else ""}"><img src="notes/img/cards/{name}" width="{w}" height="{h}" alt=""></div>\n'
            f'        {BADGE[kind]}\n'
            f'        <div class="text">\n'
            f'          <div class="head">{num}<h3>{e(title)}</h3></div>\n'
            f'          <p>{e(line)}</p>\n'
            f'          <div class="foot"><span>{n_pages} pages</span><span class="read">{button}</span></div>\n'
            f'        </div>\n      </a>\n')


def exam_table(paper, known):
    slug = {d["num"]: d["slug"] for d in DOCS}
    rows = []
    for key, q, what, places in da.EXAMS:
        if key != paper:
            continue
        links, boxes = [], [da.place(pl)[1] for pl in places if da.place(pl)[0] == "q"]
        for pl in places:
            kind, no, n, _ = da.place(pl)
            tid = f"problem-{no}-{n}" if kind == "p" else f"question-{no}-{n}"
            if (no, tid) not in known:
                sys.exit(f"data.EXAMS points to {pl!r}, but no PDF has it")
            text = f"Problem {no}.{n}" if kind == "p" else f"Answer in topic {no}" if boxes.count(no) == 1 else f"Answers in topic {no}"
            if not any(text in a for a in links):                                               # several answers one under the other: a link to the first one
                links.append(f'<a href="notes/{slug[no]}.html#{tid}">{text}</a>')
        where = ", ".join(links) or '<span class="none">not a topic of this year</span>'
        rows.append(f'        <tr><td>{e(q)}</td><td><span class="w">{nice(what)}</span>{where}</td></tr>\n')
    return f'      <table class="exams">\n        <caption>{e(da.PAPERS[paper][0])}</caption>\n{"".join(rows)}      </table>\n'


def home_html(pages, pics, known):
    grid = {}
    for kind in ("final", "midterm"):
        grid[kind] = "".join(card(f"notes/{d['slug']}.html", pics[d["slug"]], d["num"], d["title"], d["line"], pages[d["slug"]], kind) for d in DOCS if d["kind"] == kind)
        n_all, *pic = pics[kind]
        grid[kind] += card(url(ALL_PDF[kind]), pic, None, f"All {kind} topics in one PDF", "With a contents list and the table of the exam questions.", n_all, kind, "Download", " download", True)
    tables = {kind: "".join(exam_table(p, known) for p, (_, k) in da.PAPERS.items() if k == kind) for kind in ("final", "midterm")}
    return head("CMPE455 / CMSE456 Security of Computer Systems and Networks – study notes",
                "Study notes for CMPE455 / CMSE456 Security of Computer Systems and Networks: every method as a picture, step by step, "
                "with solved questions of old exams. The final exam topics are marked. Read them in your browser.",
                "notes/style.css") + f"""<body>

<header class="top">
  <div class="wrap">
    <p class="course">{e(COURSE)}</p>
    <h1>Study notes</h1>
    <p>Few words, many pictures. Every method is shown step by step, then used in the solved questions of old exams
       and problem sessions. Tap a topic to read it here.</p>
    <span class="tag">Unofficial student notes, not an official course page</span>
  </div>
</header>

<main class="wrap">

  <section aria-labelledby="final">
    <h2 class="kind" id="final">Topics of the final exam {BADGE["final"]}</h2>
    <p class="under">The nine topics of the lecturer’s list for the final, and topic 11: the mathematics inside AES and elliptic curves.</p>
    <div class="grid">
{grid["final"]}    </div>
  </section>

  <section aria-labelledby="midterm">
    <h2 class="kind" id="midterm">Midterm topics</h2>
    <p class="under">They are not in this year’s list for the final. But the finals of 2018 and 2019 also had questions from them,
       and the last final problem session asks about physical security (topic 2).</p>
    <div class="grid">
{grid["midterm"]}    </div>
  </section>

  <section class="box">
    <h2>What the colours mean</h2>
    {legend("    ", True)}
  </section>

  <section aria-labelledby="exams">
    <h2 id="exams">Final exam questions: where are the answers?</h2>
    <div class="tables">
{tables["final"]}    </div>
  </section>

  <section aria-labelledby="mexams">
    <h2 id="mexams">Midterm exam questions: where are the answers?</h2>
    <div class="tables">
{tables["midterm"]}    </div>
    <p class="note">Older problem sessions (2019 to 2023) ask many of the same questions. Their names stand at the problems.</p>
  </section>

</main>

<footer>
  <div class="wrap">
    <p>Unofficial study notes, written from the slides, handouts, examples, problem sessions and old exams of the course.
       Everything with the label {EXTRA_TAG} is an own example or comes from another book.
       Every number was calculated again by a program.</p>
  </div>
</footer>

</body>
</html>
"""


def main(names):
    all_names = {d["name"] for d in DOCS}
    for n in names:
        if n not in all_names:
            sys.exit(f"unknown name {n!r}; use one of: {', '.join(sorted(all_names))}")
    OUT.mkdir(exist_ok=True)
    (OUT / "style.css").write_text(CSS, encoding="utf-8")
    todo = []
    for doc in DOCS:
        with pymupdf.open(ROOT / doc["pdf"]) as pdf:
            if not names or doc["name"] in names or len(list((OUT / "img" / doc["slug"]).glob("p*.webp"))) != pdf.page_count:
                todo.append(doc)
    with ProcessPoolExecutor() as pool:                                                          # one topic per processor core
        for line in pool.map(render, todo):
            print(line)
    pages, known = {}, set()
    for k, doc in enumerate(ORDER):
        slug = doc["slug"]
        with pymupdf.open(ROOT / doc["pdf"]) as pdf:
            strips = [strip(page) for page in pdf]
            toc = contents(pdf, strips, doc["num"])
        sizes = [Image.open(OUT / "img" / slug / f"p{i:02d}.webp").size for i in range(1, len(strips) + 1)]
        known |= {(doc["num"], t[6]) for t in toc}
        prev_doc = ORDER[k - 1] if k > 0 else None
        next_doc = ORDER[k + 1] if k + 1 < len(ORDER) else None
        (OUT / f"{slug}.html").write_text(reader_html(doc, toc, sizes, prev_doc, next_doc), encoding="utf-8")
        pages[slug] = len(strips)
    (ROOT / "index.html").write_text(home_html(pages, render_cards(), known), encoding="utf-8")
    print(f"website: index.html and notes/ ({sum(pages.values())} pages)")


if __name__ == "__main__":
    main(sys.argv[1:])
