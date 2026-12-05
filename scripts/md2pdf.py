#!/usr/bin/env python3
"""Render bench-lab Markdown docs (case studies, SOPs) to PDF, next to the .md file.

Usage (from the repo root):
    python3 scripts/md2pdf.py sop/psu-cable-verification.md [more.md ...]
        -> PDF next to each .md
    python3 scripts/md2pdf.py docs/pdf-src/<name>.md -o case-studies/<name>.pdf
        -> one source, PDF written where you say

Case studies have two sources: the working log in case-studies/ (kept as it happened)
and a finalized report in docs/pdf-src/ (each step with its result). The PDF in
case-studies/ is built from the report.

Needs: pandoc, and Python Playwright with Chromium
    pip install playwright && playwright install chromium

What it does beyond a plain conversion:
- Relative links (e.g. ../docs/img/x.jpg) are turned into plain text, because they
  cannot work inside a PDF.
- If the doc has an "Evidence" table whose first column links to images, those images
  are added as a photo appendix with their captions.
The .md stays the source of truth: re-run this after editing it.
"""
import html
import pathlib
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

CSS = """
@page { size: Letter; margin: 16mm 14mm 18mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans", "Segoe UI", "Liberation Sans", Arial, sans-serif;
       font-size: 10.2pt; line-height: 1.42; color: #1b1f24; margin: 0; }
h1 { font-size: 20pt; line-height: 1.2; margin: 0 0 6pt; padding-bottom: 6pt;
     border-bottom: 2px solid #1b1f24; }
h2 { font-size: 14pt; margin: 18pt 0 6pt; padding-bottom: 3pt; border-bottom: 1px solid #c9d1d9; }
h3 { font-size: 11.8pt; margin: 14pt 0 4pt; }
h4 { font-size: 10.6pt; margin: 12pt 0 4pt; color: #24456b; }
h1, h2, h3, h4 { break-after: avoid; }
p { margin: 5pt 0; }
ul, ol { margin: 4pt 0; padding-left: 18pt; }
li { margin: 2pt 0; }
ul.task-list { list-style: none; padding-left: 4pt; }
input[type=checkbox] { margin: 0 5pt 0 0; vertical-align: -1pt; }
blockquote { margin: 8pt 0; padding: 4pt 10pt; border-left: 3px solid #8b949e;
             background: #f6f8fa; color: #3d444d; }
code { font-family: "DejaVu Sans Mono", Consolas, monospace; font-size: 8.8pt;
       background: #eef1f4; padding: 0 3px; border-radius: 3px;
       white-space: pre-wrap; word-break: break-word; }
pre { background: #f6f8fa; border: 1px solid #d0d7de; border-radius: 4px; padding: 7pt;
      white-space: pre-wrap; word-break: break-word; break-inside: avoid; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 7pt 0; font-size: 9pt; }
th, td { border: 1px solid #c9d1d9; padding: 3pt 5pt; vertical-align: top;
         overflow-wrap: break-word; }
th { background: #eef1f4; text-align: left; }
tr { break-inside: avoid; }
img { max-width: 100%; max-height: 8.2in; display: block; margin: 6pt auto; }
td img { margin: 0 auto; max-height: 3.4in; }
hr { border: 0; border-top: 1px solid #c9d1d9; margin: 10pt 0; }
a { color: #0b57a4; text-decoration: none; }
.appendix { break-before: page; }
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10pt 12pt; }
figure { margin: 0; break-inside: avoid; border: 1px solid #d0d7de; padding: 5pt;
         border-radius: 4px; }
figure img { max-height: 3.55in; margin: 0 auto 4pt; }
figcaption { font-size: 8.6pt; color: #3d444d; }
figcaption b { color: #1b1f24; }
"""

FOOTER = """<div style="font-size:7.5pt;color:#57606a;width:100%;padding:0 14mm;
display:flex;justify-content:space-between;font-family:sans-serif;">
<span>bench-lab · {title}</span>
<span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>"""

IMG_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp")


def evidence_rows(md_text):
    """Rows of a table whose first cell is [ID](image path): (id, path, caption)."""
    rows = []
    for line in md_text.splitlines():
        m = re.match(r"\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*(.*?)\s*\|", line)
        if m and m.group(2).lower().endswith(IMG_EXT):
            rows.append((m.group(1), m.group(2), m.group(3)))
    return rows


def build(md_path: pathlib.Path, out_path: pathlib.Path = None):
    md_text = md_path.read_text(encoding="utf-8")
    title_m = re.search(r"^#\s+(.+)$", md_text, re.M)
    title = re.sub(r"^(Case study|SOP):\s*", "", title_m.group(1)) if title_m else md_path.stem

    body = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"],
        input=md_text, capture_output=True, text=True, check=True).stdout

    # relative links cannot work in a PDF: keep the text, drop the link
    body = re.sub(r'<a href="(?!https?:|mailto:|#)[^"]*">(.*?)</a>', r"\1", body, flags=re.S)

    rows = evidence_rows(md_text)
    embedded = set(re.findall(r'<img[^>]+src="([^"]+)"', body))
    appendix = ""
    if rows and any(p not in embedded for _, p, _ in rows):
        figs = "".join(
            f'<figure><img src="{html.escape(p)}"><figcaption><b>{html.escape(i)}</b> '
            f"{html.escape(c)}</figcaption></figure>" for i, p, c in rows)
        appendix = f'<section class="appendix"><h2>Photo appendix</h2><div class="grid">{figs}</div></section>'

    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
           f"<style>{CSS}</style></head><body>{body}{appendix}</body></html>")
    tmp = md_path.with_suffix(".pdfbuild.html")   # same folder, so relative image paths resolve
    tmp.write_text(doc, encoding="utf-8")
    out = out_path or md_path.with_suffix(".pdf")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(tmp.resolve().as_uri(), wait_until="load")
            page.pdf(path=str(out), format="Letter", print_background=True,
                     display_header_footer=True, header_template="<span></span>",
                     footer_template=FOOTER.format(title=html.escape(title)),
                     margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})
            browser.close()
    finally:
        tmp.unlink(missing_ok=True)
    print(f"{md_path} -> {out}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    args = sys.argv[1:]
    if "-o" in args:
        i = args.index("-o")
        if len(args) != 3 or i != 1:
            sys.exit("with -o give exactly: SOURCE.md -o OUTPUT.pdf")
        build(pathlib.Path(args[0]), pathlib.Path(args[2]))
    else:
        for arg in args:
            build(pathlib.Path(arg))
