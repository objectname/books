# books

Minimal download page: plain HTML 4.01, no JavaScript, no CSS - works in old browsers and e-readers.

Two sections:
- **Direct links** - external URLs listed in `links.txt` (or `links.csv` / `links.json`).
- **Books** - files stored in this repo (.epub, .pdf, ...), listed automatically.

## Add a direct link
Edit `links.txt` on GitHub (pencil icon) and add a line:

    https://example.com/file.epub | optional note

CSV: `url,title`. JSON: `[{"url": "...", "title": "..."}]`.

## Add a book
Upload the file to the repo root (Add file > Upload files).

After either commit, a GitHub Action runs `build.py` and rebuilds `index.html`. Locally: `python3 build.py`.

## Quick use
1. Open the site (GitHub Pages URL) - "Direct links" on top, "Books" below.
2. To add a link: repo > `links.txt` > pencil icon > add a line > Commit changes.
3. To add a book: repo > Add file > Upload files > Commit changes.
4. Wait about a minute for the Action (Actions tab) to rebuild `index.html`, then refresh the page.

## Why there is no input box on the page
The page is static HTML with no JavaScript, and GitHub Pages cannot write files. Links are therefore added by editing `links.txt` on GitHub.
