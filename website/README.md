# Website source

What the site at witnessmark.org is made from. The finished pages are in [`docs/`](../docs/README.md). The site is a set of static files: it needs no server program, database or key, sends nothing and stores nothing. Its institutions, records and statements are fictional.

## Point the site at the framework

[`site-config.json`](site-config.json) holds the framework's repository address and the exact commit the site shows. When the framework changes or moves to a new repository, those two values are changed and the site is rebuilt. Every page, example, source link and AI bundle follows them.

## Rebuild

Needs Python 3, Node.js, and a clone of this repository that contains the commit.

```sh
python3 -m pip install -r website/requirements-build.txt
website/build.sh
```

The build stops if a page would show the framework's version history or if a check fails.

To view the result: `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs`, then open http://127.0.0.1:8000.

## What is where

| File | What it is |
|---|---|
| `src/index.html` | Page shell and top tabs |
| `src/app.js` | Pages, search and the statement demonstration |
| `src/style.css` | Design |
| `build_reading.py` | Which documents the site shows, and what it leaves out of them; also the AI bundles |
| `build_data.py` | The catalog of fictional records |
| `build_assets.py` | Puts the finished files in `docs/` |
| `catalog-display-aliases.json` | Short addresses for the fictional institutions |
| `test_startup.cjs` | Checks run by every build |

## What the site leaves out

The site shows the current framework only. The Core Requirements status line, the Witness Statement Guide and the Glossary each lose a short note about earlier editions. No other wording is changed. The AI bundles are exact copies of the framework's files.
