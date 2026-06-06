# Running the Bundle Builder — A No-Experience Guide

This explains, with zero assumed knowledge, how to rebuild the AI Registration Bundle
using the helper program. You do **not** need to understand any of the code.

---

## What this program does (in one sentence)

It rebuilds `00-Reading/06-AI-Registration-Bundle.md` by copying in the latest version of
your four canonical files, so the bundle can never quietly fall out of date.

You run it whenever you change one of these files:

- the form (`02-Forms/01-Registration.md`)
- the constitution (`01-Framework/SCBP-04-Structural-Constitution.md`)
- the standards (`01-Framework/SCBP-09-Registry-Acceptance-Standards.md`)
- the methodology (`05-Reference/01-Registration-Process-Methodology.md`)
- the AI instructions (`05-Reference/Tools/bundle-part1-shell.md`)

If you didn't change any of those, you don't need to run it.

---

## Where the two files go

Both files go in the **same** folder, next to your other tools:

```
05-Reference/Tools/build_bundle.py            ← the program (never edit)
05-Reference/Tools/bundle-part1-shell.md      ← the only file you'd ever hand-edit
```

That's it. They are not split between folders, and nothing goes at the top/root level.

---

## One-time setup: get Python

The program is written in a language called Python. You only install it once.

1. Go to https://www.python.org/downloads/
2. Click the big yellow "Download Python" button and run the installer.
3. **Windows only:** on the first installer screen, tick the box that says
   **"Add Python to PATH"** before clicking Install. (This one checkbox saves a lot of pain.)
4. Finish the install.

You will not need to open Python or write anything in it. It just needs to be present.

---

## Get the repo onto your computer

The program runs on the files on your computer, so you need a copy of the repo there.

- If you already keep the repo in a folder on your computer, you're set.
- If you only work on GitHub's website: on the repo page, click the green **Code** button,
  choose **Download ZIP**, then unzip it. That unzipped folder is your repo.

Make sure `build_bundle.py` and `bundle-part1-shell.md` are sitting inside that folder's
`05-Reference/Tools/` directory (see "Where the two files go" above).

---

## Running it

### On a Mac

1. Open the app called **Terminal** (press Cmd+Space, type "Terminal", press Enter).
2. Type `python3 ` — with a space after it — but do **not** press Enter yet.
3. Open Finder, find `build_bundle.py` inside your repo's `05-Reference/Tools/` folder, and
   **drag it onto the Terminal window**. This pastes its location for you automatically.
4. Now press Enter.

### On Windows

1. Open the app called **Command Prompt** (press the Start button, type "cmd", press Enter).
2. Type `python ` — with a space after it — but do **not** press Enter yet.
3. Open File Explorer, find `build_bundle.py` inside your repo's `05-Reference\Tools\` folder,
   and **drag it onto the Command Prompt window**. This pastes its location for you.
4. Now press Enter.

You do not need to be "in" any particular folder — the program finds the rest of the repo
on its own, as long as it's still sitting in `05-Reference/Tools/`.

---

## What you'll see

**If it worked**, you'll see something like:

```
OK  wrote 00-Reading/06-AI-Registration-Bundle.md  (164,833 bytes, rebuilt 2026-05-30)
OK  verification passed:
      - R82 ecological floor present in Part 4
      - §4.3 irreversible prong present in Part 3
      - download + filename + NNNN instructions present in Part 1
      - no leftover tokens; 5 parts in order
```

The bundle file has now been rebuilt. If you downloaded a ZIP, upload the updated
`00-Reading/06-AI-Registration-Bundle.md` back to GitHub and commit it.

**If something was wrong**, it will say `BUILD ABORTED` and list what to fix, and it will
**not** change anything. For example:

```
BUILD ABORTED — nothing written. Fix these and re-run:
  FAIL  Part 4 (SCBP-04) does not contain R82 — Ecological Floor missing
```

That means a canonical file is missing something it should have. Fix that file and run the
program again. Nothing is broken in the meantime, because it refused to write a bad bundle.

---

## Common hiccups

- **"python3 is not recognized" / "command not found" (Windows):** Python wasn't added to
  PATH during install. Re-run the Python installer, choose "Modify," and tick
  "Add Python to PATH." On Windows, also try typing `python` instead of `python3`.
- **It rebuilt, but with content you didn't expect:** the program copies your canonical
  files exactly as they are. If the result looks off, the fix is in the canonical file, not
  the bundle.
- **You only ever edit the bundle by hand:** don't. Edit the canonical file (or the shell),
  then run the program. Hand-edits to the rebuilt bundle get overwritten on the next run —
  that's the whole point.

---

## An even easier option (no terminal, ever)

If running a program on your computer feels like too much, the repo can rebuild the bundle
**automatically on GitHub** every time you change a canonical file — you'd never open a
terminal or install anything. That's a small setup file added to the repo. Ask for the
"GitHub Action" version and it can be set up for you.
