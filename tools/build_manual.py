#!/usr/bin/env python3
"""
Builds a single-file sdrtrunk User Manual (HTML, and optionally PDF) from the wiki markdown pages.

Usage (from the wiki repository root):
    python3 tools/build_manual.py              # writes manual/sdrtrunk-User-Manual.html
    python3 tools/build_manual.py --pdf        # also writes manual/sdrtrunk-User-Manual.pdf (needs Chrome/Chromium)

Requires: python3-markdown (pip install markdown).
"""
import argparse
import datetime
import html
import pathlib
import re
import shutil
import subprocess
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "manual"

# Chapter order for the printed manual: (wiki page name, chapter title)
CHAPTERS = [
    ("Home", "Introduction"),
    ("User-Manual", "About This Manual"),
    ("Getting-Started", "Getting Started"),
    ("Primary-Application", "Primary Application Window"),
    ("Tuners", "Tuners and SDRs"),
    ("Playlist-Editor", "Playlist Editor"),
    ("Aliases", "Aliases"),
    ("Streaming", "Streaming"),
    ("Radio-Reference", "Radio Reference"),
    ("Settings", "Settings"),
    ("Database-and-Web-Server", "Database and Web Server"),
    ("Icon-Manager", "Icon Manager"),
    ("How-To-Guides", "How-To Guides"),
    ("FAQ", "Frequently Asked Questions"),
    ("Support", "Help and Support"),
    ("Developing", "Developers"),
    ("Change-Log", "Change Log"),
]
PAGES = {name for name, _ in CHAPTERS}


def github_slug(text):
    """Heading anchor the way GitHub generates it."""
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def preprocess(md):
    # Per-page TOC blocks are replaced by the manual's own table of contents.
    md = re.sub(r"<!-- TOC -->.*?<!-- TOC -->", "", md, flags=re.S)
    # Expand <details> blocks so their content prints (and renders as markdown).
    md = re.sub(r"<details[^>]*>\s*<summary>(.*?)</summary>", r"\n**\1**\n", md, flags=re.S)
    md = md.replace("</details>", "\n")
    # The page title duplicates the chapter heading.
    md = re.sub(r"\A\s*# [^\n]*\n", "", md)
    # Python-Markdown (unlike GitHub) needs a blank line before a list that follows a paragraph line.
    out, in_code = [], False
    for line in md.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
        is_item = re.match(r"^(\*|-|\d+\.) ", line)
        prev = out[-1] if out else ""
        if (not in_code and is_item and prev.strip() and not re.match(r"^\s*(\*|-|\d+\.) ", prev)
                and not prev.startswith((" ", "\t", "|", "#"))):
            out.append("")
        out.append(line)
    return "\n".join(out)


def rewrite_links(page, body):
    """Prefix ids with the page name and point wiki links at in-document anchors."""
    body = re.sub(r'id="([^"]+)"', lambda m: f'id="{page}--{m.group(1)}"', body)

    def fix_href(m):
        href = m.group(1)
        if re.match(r"^(https?:|mailto:)", href):
            return m.group(0)
        target, _, anchor = href.partition("#")
        target = target or page
        if target in PAGES:
            return f'href="#{target}--{anchor}"' if anchor else f'href="#{target}"'
        return m.group(0)

    return re.sub(r'href="([^"]+)"', fix_href, body)


def render_page(page):
    md = (ROOT / f"{page}.md").read_text(encoding="utf-8")
    conv = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"slugify": lambda value, sep: github_slug(value)}},
    )
    body = conv.convert(preprocess(md))
    body = body.replace('src="images/', 'src="../images/')
    # Demote headings one level so each page sits under its chapter heading.
    body = re.sub(r"<(/?)h([1-5])", lambda m: f"<{m.group(1)}h{int(m.group(2)) + 1}", body)
    return rewrite_links(page, body), conv.toc_tokens


CSS = """
:root { --accent: #c25e00; --ink: #1d1f23; --muted: #5b6270; --rule: #d9dce1; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans", "DejaVu Sans", Arial, sans-serif; color: var(--ink); background: #fff;
       line-height: 1.5; font-size: 11pt; max-width: 960px; margin: 0 auto; padding: 24px 16px; }
h1.chapter { font-size: 22pt; color: var(--accent); border-bottom: 3px solid var(--accent); padding-bottom: 6px;
             margin-top: 0; break-before: page; }
h2 { font-size: 16pt; border-bottom: 1px solid var(--rule); padding-bottom: 4px; margin-top: 1.6em; }
h3 { font-size: 13pt; margin-top: 1.4em; } h4, h5, h6 { font-size: 11.5pt; margin-top: 1.2em; }
h2, h3, h4, h5 { break-after: avoid; }
img { max-width: 100%; height: auto; border: 1px solid var(--rule); border-radius: 4px; display: block;
      margin: 10px 0 14px; break-inside: avoid; }
table { border-collapse: collapse; margin: 10px 0; width: 100%; break-inside: avoid; font-size: 10pt; }
th, td { border: 1px solid var(--rule); padding: 5px 8px; text-align: left; vertical-align: top; }
th { background: #f2f3f5; }
code, pre { font-family: "DejaVu Sans Mono", monospace; font-size: 9.5pt; background: #f4f5f7; border-radius: 3px; }
code { padding: 1px 4px; } pre { padding: 8px 10px; overflow-x: auto; white-space: pre-wrap; }
a { color: #0b5cad; text-decoration: none; }
hr { border: 0; border-top: 1px solid var(--rule); margin: 18px 0; }
.cover { text-align: center; padding-top: 120px; break-after: page; }
.cover h1 { font-size: 34pt; color: var(--accent); margin-bottom: 4px; border: 0; }
.cover .sub { font-size: 16pt; color: var(--muted); }
.cover img { margin: 36px auto; max-width: 90%; }
.cover .meta { color: var(--muted); font-size: 10pt; margin-top: 24px; }
nav.toc { break-after: page; } nav.toc h1 { font-size: 20pt; color: var(--accent); }
nav.toc ol { padding-left: 22px; } nav.toc > ol > li { margin: 6px 0; font-weight: 600; }
nav.toc ol ol { list-style: none; padding-left: 14px; font-weight: 400; font-size: 10pt; columns: 2; margin-bottom: 6px; }
@media print { body { max-width: none; padding: 0; } a { color: inherit; } }
@page { size: Letter; margin: 16mm 14mm; }
"""


def toc_items(page, tokens):
    """Second-level entries for a chapter: the page's top-level sections."""
    flat = []

    def walk(ts):
        for t in ts:
            if t["level"] == 1:
                walk(t["children"])
            else:
                flat.append(t)

    walk(tokens)
    return [f'<li><a href="#{page}--{t["id"]}">{html.escape(html.unescape(t["name"]))}</a></li>' for t in flat]


def build_html(version):
    sections, toc = [], []
    for page, title in CHAPTERS:
        body, tokens = render_page(page)
        sections.append(f'<section id="{page}"><h1 class="chapter">{html.escape(title)}</h1>\n{body}</section>')
        sub = toc_items(page, tokens)
        toc.append(f'<li><a href="#{page}">{html.escape(title)}</a>' + (f"<ol>{''.join(sub)}</ol>" if sub else "") + "</li>")
    today = datetime.date.today().strftime("%B %Y")
    cover = f"""<div class="cover"><h1>sdrtrunk</h1><div class="sub">User Manual</div>
<img src="../images/application_overview.png" alt="sdrtrunk application window">
<div class="meta">{html.escape(version)} &middot; {today}<br>https://github.com/DSheirer/sdrtrunk/wiki</div></div>"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>sdrtrunk User Manual</title>
<style>{CSS}</style></head><body>{cover}
<nav class="toc"><h1>Contents</h1><ol>{''.join(toc)}</ol></nav>
{''.join(sections)}</body></html>"""


def find_chrome():
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", action="store_true", help="also render a PDF with headless Chrome/Chromium")
    ap.add_argument("--version", default="Version 1.0", help="version text for the cover page")
    args = ap.parse_args()

    OUT_DIR.mkdir(exist_ok=True)
    html_path = OUT_DIR / "sdrtrunk-User-Manual.html"
    html_path.write_text(build_html(args.version), encoding="utf-8")
    print(f"wrote {html_path.relative_to(ROOT)}")

    if args.pdf:
        chrome = find_chrome()
        if not chrome:
            sys.exit("Chrome/Chromium not found; cannot render the PDF")
        pdf_path = OUT_DIR / "sdrtrunk-User-Manual.pdf"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_path}", html_path.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"wrote {pdf_path.relative_to(ROOT)} ({pdf_path.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
