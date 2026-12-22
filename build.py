#!/usr/bin/env python3
"""Build index.html (plain HTML 4.01, no JavaScript).
Section 1: Direct links  - external URLs from links.txt / links.csv / links.json
Section 2: Books         - files stored in this repo (epub, pdf, ...), found automatically."""
import csv, json, os, html
from urllib.parse import quote

BOOK_EXT = (".epub", ".pdf", ".mobi", ".azw3", ".txt", ".cbz", ".djvu")
SKIP = {"links.txt", "links.csv", "links.json", "readme.md", "index.html", "build.py"}

def load_links():
    out = []
    if os.path.exists("links.txt"):
        for line in open("links.txt", encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#"):
                url, _, title = line.partition("|")
                out.append((url.strip(), title.strip()))
    if os.path.exists("links.csv"):
        for row in csv.reader(open("links.csv", encoding="utf-8", newline="")):
            if row and row[0].strip() and row[0].strip().lower() != "url" and not row[0].startswith("#"):
                out.append((row[0].strip(), row[1].strip() if len(row) > 1 else ""))
    if os.path.exists("links.json"):
        for item in json.load(open("links.json", encoding="utf-8")):
            out.append((item["url"].strip(), item.get("title", "").strip()))
    seen, res = set(), []
    for u, t in out:
        if u and u not in seen:
            seen.add(u)
            res.append((u, t))
    return res

def esc(s):
    return html.escape(s, quote=True)

def main():
    links = []
    for u, t in load_links():
        href = esc(quote(u, safe=":/?#[]@!$&'()*+,;=%-._~"))
        extra = " - " + esc(t) if t else ""
        links.append('<li><a href="%s">%s</a>%s</li>' % (href, esc(u), extra))
    books = []
    for f in sorted(os.listdir("."), key=str.lower):
        if os.path.isfile(f) and f.lower() not in SKIP and f.lower().endswith(BOOK_EXT):
            books.append('<li><a href="%s">%s</a></li>' % (esc(quote(f)), esc(f)))
    page = """<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8">
<title>Downloads</title>
</head>
<body>
<h1>Downloads</h1>
<h2>Direct links</h2>
<ul>
%s
</ul>
<h2>Books</h2>
<ul>
%s
</ul>
</body>
</html>
""" % ("\n".join(links), "\n".join(books))
    open("index.html", "w", encoding="utf-8", newline="\n").write(page)

if __name__ == "__main__":
    main()
