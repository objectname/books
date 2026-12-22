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
