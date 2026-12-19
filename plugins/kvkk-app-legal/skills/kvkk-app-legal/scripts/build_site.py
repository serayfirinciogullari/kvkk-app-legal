"""Turn the legal Markdown files into a small static site for GitHub Pages (or any host).

Input: a folder with legal.json and the Markdown files it lists, e.g.

  legal/
    legal.json
    tr/gizlilik-politikasi.md
    tr/kullanim-kosullari.md
    en/privacy-policy.md
    en/terms-of-use.md

legal.json:
  {
    "app_name": "MyApp",
    "tagline": {"tr": "Kısa açıklama", "en": "Short description"},
    "contact_email": "privacy@example.com",
    "accent": "#2952E3",
    "pages": [
      {"lang": "tr", "slug": "gizlilik", "title": "Gizlilik Politikası", "src": "tr/gizlilik-politikasi.md"},
      {"lang": "tr", "slug": "kosullar", "title": "Kullanım Koşulları", "src": "tr/kullanim-kosullari.md"},
      {"lang": "en", "slug": "privacy", "title": "Privacy Policy", "src": "en/privacy-policy.md"},
      {"lang": "en", "slug": "terms", "title": "Terms of Use", "src": "en/terms-of-use.md"}
    ]
  }

Output (default <folder>/site): index.html plus <lang>/<slug>/index.html for each page,
so URLs look like https://<user>.github.io/<repo>/tr/gizlilik/ . Light and dark mode,
mobile friendly, no external requests (system fonts), no JavaScript.

Usage: python build_site.py <folder> [--out DIR]
Supports the Markdown the templates use: #/## headings, paragraphs, - lists,
| tables |, **bold**, _italic_, [links](url), e-mail addresses. HTML comments are dropped.
"""

import argparse
import html
import json
import os
import re
import sys

CSS = """
:root{--bg:#F7F8FA;--surface:#FFF;--ink:#0F1B2E;--muted:#55637A;--border:#E4E7EC;--accent:ACCENT;--soft:#EEF1F6}
@media (prefers-color-scheme:dark){:root{--bg:#0C1526;--surface:#16233F;--ink:#EAF0FB;--muted:#93A2BE;--border:#24304A;--soft:#1D2C4D;--accent:color-mix(in srgb,ACCENT 55%,#fff)}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:760px;margin:0 auto;padding:32px 18px 72px}
h1,h2{line-height:1.25;letter-spacing:-.01em}
h1{font-size:30px;margin:12px 0 4px}
h2{font-size:20px;margin:34px 0 8px}
em{color:var(--muted);font-style:normal;font-size:14px}
a{color:var(--accent)}
nav{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:15px;padding-bottom:14px;border-bottom:1px solid var(--border)}
nav a{font-weight:600;text-decoration:none}
nav .lang{margin-left:auto;color:var(--muted)}
.wrap{overflow-x:auto;border:1px solid var(--border);border-radius:12px;background:var(--surface);margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--border);vertical-align:top}
th{background:var(--soft)}
tr:last-child td{border-bottom:0}
@media (max-width:600px){table{min-width:600px}main{padding:22px 14px 56px}h1{font-size:25px}}
.cards a{display:block;padding:14px 16px;margin:10px 0;border:1px solid var(--border);border-radius:12px;background:var(--surface);text-decoration:none;font-weight:600}
"""


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])_(.+?)_(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+|[^)\s]*)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"(?<![\w/\":@.])([\w.+-]+@[\w-]+\.[\w.-]+)(?![^<]*</a>)", r'<a href="mailto:\1">\1</a>', text)
    return text


def convert(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("# "):
            out.append(f"<h1>{inline(line[2:])}</h1>"); i += 1
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>"); i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head = rows[0]
            body = [r for r in rows[1:] if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
            t = '<div class="wrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table></div>")
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "- ")):
                para.append(lines[i].strip()); i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def page(cfg, lang, title, body, depth):
    up = "../" * depth
    langs = sorted({p["lang"] for p in cfg["pages"]})
    links = "".join(f'<a href="{up}{p["lang"]}/{p["slug"]}/">{html.escape(p["title"])}</a>'
                    for p in cfg["pages"] if p["lang"] == lang)
    other = [l for l in langs if l != lang]
    switch = ""
    if other:
        first = next(p for p in cfg["pages"] if p["lang"] == other[0])
        switch = f'<a class="lang" href="{up}{first["lang"]}/{first["slug"]}/">{other[0].upper()}</a>'
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · {html.escape(cfg['app_name'])}</title>
<style>{CSS.replace('ACCENT', cfg.get('accent', '#2952E3'))}</style></head>
<body><main><nav>{links}{switch}</nav>
{body}
</main></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--out")
    args = ap.parse_args()
    root = os.path.abspath(args.folder)
    cfg = json.load(open(os.path.join(root, "legal.json"), encoding="utf-8"))
    out = os.path.abspath(args.out or os.path.join(root, "site"))
    for p in cfg["pages"]:
        md = open(os.path.join(root, p["src"]), encoding="utf-8").read()
        if "{{" in md:
            sys.exit(f"Unfilled placeholder in {p['src']}: fill every {{{{...}}}} before building.")
        target = os.path.join(out, p["lang"], p["slug"])
        os.makedirs(target, exist_ok=True)
        with open(os.path.join(target, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page(cfg, p["lang"], p["title"], convert(md), 2))
    first_lang = cfg["pages"][0]["lang"]
    tagline = (cfg.get("tagline") or {}).get(first_lang, "")
    cards = "".join(f'<a href="{p["lang"]}/{p["slug"]}/">{html.escape(p["title"])} <em>({p["lang"].upper()})</em></a>' for p in cfg["pages"])
    contact = cfg.get("contact_email", "")
    index_body = (f"<h1>{html.escape(cfg['app_name'])}</h1>" + (f"<p>{html.escape(tagline)}</p>" if tagline else "")
                  + f'<div class="cards">{cards}</div>' + (f'<p><a href="mailto:{contact}">{contact}</a></p>' if contact else ""))
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page(cfg, first_lang, cfg["app_name"], index_body, 0))
    open(os.path.join(out, ".nojekyll"), "w").close()
    print("ok:", out)
    for p in cfg["pages"]:
        print(f"  {p['lang']}/{p['slug']}/  <- {p['src']}")


if __name__ == "__main__":
    main()
