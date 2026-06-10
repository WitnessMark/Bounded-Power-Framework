# Updating the Registry README — A No-Experience Guide

This explains how to refresh the registry's README, summary, and machine index so they
match the records you've filed. You do **not** need to understand any code.

---

## You probably won't need this

If the updated **Registry check** GitHub Action is in place (the one with the
"Commit regenerated index back to the repo" step), this happens **automatically** every
time you add a record to `04-Registry/` on the `main` branch. You'd only run the steps
below by hand if you want to force a refresh, or if the Action isn't set up yet.

---

## What it does (one sentence)

The helper program `generate_registry_index.py` reads every record in `04-Registry/` and
rewrites three files from them:

- `04-Registry/README.md` — the human-readable table of all records
- `04-Registry/registry-summary.md` — the counts/totals page
- `04-Registry/registry-index.yml` — a machine-readable index

It reads the records **on your computer**, so your local copy must be current first.

---

## One-time setup

1. **Python** — if you've run the bundle builder before, you already have it. If not, see
   `GUIDE-running-the-builder.md` ("One-time setup: get Python").
2. **One helper library** — this program needs `pyyaml`. Install it once: open
   Command Prompt (Windows) or Terminal (Mac) and run `pip install pyyaml` (Mac:
   `pip3 install pyyaml`). You only do this once per computer.

---

## Step by step

1. **Make your local copy current.** In GitHub Desktop, click **Fetch origin** /
   **Pull** so your computer has every record you've filed. The program can only count
   what's actually on your machine. (If you work on the website instead, Code →
   Download ZIP, and unzip a fresh copy.)

2. **Open a command window.**
   - Windows: Start button → type `cmd` → Enter (opens Command Prompt).
   - Mac: Cmd+Space → type `Terminal` → Enter.

3. **Type the program name, then a space** — do not press Enter yet:
   - Windows: `python `
   - Mac: `python3 `

4. **Drag the program onto the window.** In File Explorer / Finder, open your repo's
   `05-Reference/Tools/` folder, find `generate_registry_index.py`, and **drag it onto
   the command window**. It pastes the location for you. Now press Enter.

5. **Check the result.** If it worked, it prints something like
   `Generated registry index for 90 records`. That means the three files were rewritten.

6. **Save them back.** In GitHub Desktop you'll see three changed files
   (`README.md`, `registry-summary.md`, `registry-index.yml`). Type a note like
   "Regenerate registry index," click **Commit to main**, then **Push origin**.
   (Website route: upload the three updated files and commit.)

---

## Common hiccups

- **"No module named 'yaml'":** you skipped the one-time `pip install pyyaml` above. Run
  it, then redo steps 3–4.
- **"python is not recognized" (Windows):** Python wasn't added to PATH during install.
  Re-run the Python installer → Modify → tick "Add Python to PATH." Also try `python`
  vs `python3`.
- **The count looks too low:** your local copy wasn't current. Do step 1 (Pull) and run
  it again.
- **Don't hand-edit `README.md`:** it carries an "AUTO-GENERATED" banner for a reason —
  any hand edits get overwritten the next time this runs. Add/fix the underlying record
  instead, then regenerate.
