#!/usr/bin/env python3
"""Assemble the AI Registration Bundle and the AI Record Review Bundle from their parts. 2026-11-05; review bundle added 2026-12-16.

Run from anywhere:
    python3 02-Forms/build_bundle.py

Inputs:
  02-Forms/bundle-core.md, 02-Forms/review-core.md, 02-Forms/01-Registration.md,
  02-Forms/04-Registration-Card.md, 02-Forms/05-Power-Evaluation.md,
  02-Forms/06-Stop-Trigger.md, 02-Forms/VOCAB.yml, 01-Framework/SCBP-04-Core-Requirements.md
Outputs (the self-contained files people download):
  00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md
  00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md

Version stamps ({{BUNDLE_VERSION}}, {{BUNDLE_DATE}}, {{FORM_VERSION}},
{{VOCAB_VERSION}}, {{CORE_VERSION}}) are filled from the inputs' own headers, so the
version the AI is told to stamp always matches the bundle.

Options:
    --check   build in memory and exit 1 if either committed bundle differs
              (for CI on pull requests); writes nothing.

Exits with an error, and writes nothing, if an input is missing or a
placeholder is left unfilled.
"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
CORE_REQUIREMENTS = os.path.join(ROOT, "01-Framework", "SCBP-04-Core-Requirements.md")


def read(path):
    if not os.path.exists(path):
        sys.exit(f"build_bundle: missing input {os.path.relpath(path, ROOT)}")
    with open(path, encoding="utf-8") as f:
        return f.read()


core = read(os.path.join(H, "bundle-core.md"))
review = read(os.path.join(H, "review-core.md"))
witness = read(os.path.join(H, "witness-core.md"))
packet = read(os.path.join(H, "Record-Packets.md"))
trigger = read(os.path.join(H, "06-Stop-Trigger.md"))
classification = read(os.path.join(ROOT, "00-Reading", "2-Examine-an-Institution", "Classification-Key.md"))
form = read(os.path.join(H, "01-Registration.md"))
card = read(os.path.join(H, "04-Registration-Card.md"))
evaluation = read(os.path.join(H, "05-Power-Evaluation.md"))
vocab = read(os.path.join(H, "VOCAB.yml"))
cr = read(CORE_REQUIREMENTS)


# demote headings of embedded documents so the bundle's own structure stays clear
def demote(t):
    out, fence = [], False
    for line in t.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,5} ", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def standalone_split(text):
    # The downloadable bundle is not in the forms directory.
    root = "https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/02-Forms/"
    text = re.sub(r"\]\((0[1-6]-[A-Za-z-]+\.md|Record-Packets\.md|validate_record\.py)\)", lambda m: "](" + root + m.group(1) + ")", text)
    return text.replace("../04-Registry/README.md", "https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/04-Registry/README.md").replace("../00-Reading/2-Examine-an-Institution/Classification-Key.md", "https://github.com/WitnessMark/Bounded-Power-Framework/blob/main/00-Reading/2-Examine-an-Institution/Classification-Key.md").replace("../../02-Forms/VOCAB.yml", root + "VOCAB.yml")


def version_of(text, pattern, what):
    m = re.search(pattern, text)
    if not m:
        sys.exit(f"build_bundle: cannot find the {what}")
    return m.group(1)


# Version stamps are read from the inputs, so the bundle cannot drift from them.
# The bundle's own version and date come from its header line.
bundle_version = version_of(core, r"\*Bundle (v\d+(?:\.\d+)*) ·", "bundle version in bundle-core.md")
bundle_date = version_of(core, r"\*Bundle v[\d.]+ · (\d{4}-\d{2}-\d{2})", "bundle date in bundle-core.md")
form_version = version_of(form, r"\*Form (v\d+(?:\.\d+)*) ·", "form version in 01-Registration.md")
vocab_version = version_of(vocab, r"(?m)^vocab_version:\s*(v?[\d.]+)", "vocab_version in VOCAB.yml")
if f"form: {{name: registration, version: {form_version}," not in form:
    sys.exit("build_bundle: the form header and its template 'form:' line give different versions")

split_version = version_of(card, r"\*Form (v\d+(?:\.\d+)*) ·", "split card version")
if version_of(evaluation, r"\*Form (v\d+(?:\.\d+)*) ·", "split evaluation version") != split_version:
    sys.exit("build_bundle: split form versions differ")
for name, form_text in (("registration_card", card), ("power_evaluation", evaluation)):
    if f"form: {{name: {name}, version: {split_version}," not in form_text:
        sys.exit("build_bundle: split form metadata differs from its header")

core_version = version_of(cr, r"\*SCBP-04 · [^·]* · (v\d+(?:\.\d+)*) ·", "version in the Core Requirements header")
review_version = version_of(review, r"\*Review bundle (v\d+(?:\.\d+)*) ·", "review bundle version in review-core.md")
review_date = version_of(review, r"\*Review bundle v[\d.]+ · (\d{4}-\d{2}-\d{2})", "review bundle date in review-core.md")


def fill(name, text, placeholders, values):
    for ph in placeholders:
        if ph not in text:
            sys.exit(f"build_bundle: placeholder {ph} not found in {name}")
    for ph, value in values.items():
        text = text.replace(ph, value)
    text = text.rstrip("\n") + "\n"   # exactly one newline at the end (Canonical Text Standard)
    if re.search(r"\{\{[A-Z_]+\}\}", text):
        sys.exit(f"build_bundle: an unfilled {{{{PLACEHOLDER}}}} remains in {name}")
    return text


DIR = os.path.join("00-Reading", "2-Examine-an-Institution")
outputs = {
    os.path.join("00-Reading", "1-Something-Happened", "AI-Witness-Interview-Bundle.md"): fill(
        "witness-core.md", witness, ("{{CARD}}", "{{PACKET}}", "{{CLASSIFICATION}}"),
        {"{{CARD}}": demote(standalone_split(card)).rstrip("\n"),
         "{{PACKET}}": demote(standalone_split(packet)).rstrip("\n"),
         "{{CLASSIFICATION}}": demote(standalone_split(classification)).rstrip("\n")}),
    os.path.join(DIR, "AI-Registration-Bundle.md"): fill(
        "bundle-core.md", core,
        ("{{FORM}}", "{{CARD}}", "{{EVALUATION}}", "{{SPLIT_VERSION}}", "{{VOCAB}}", "{{CORE}}", "{{CORE_VERSION}}", "{{BUNDLE_VERSION}}", "{{BUNDLE_DATE}}", "{{PACKET}}", "{{CLASSIFICATION}}", "{{TRIGGER}}"),
        {"{{BUNDLE_VERSION}}": bundle_version, "{{BUNDLE_DATE}}": bundle_date,
         "{{FORM_VERSION}}": form_version, "{{VOCAB_VERSION}}": vocab_version, "{{CORE_VERSION}}": core_version,
         "{{PACKET}}": demote(standalone_split(packet)).rstrip("\n"), "{{CLASSIFICATION}}": demote(standalone_split(classification)).rstrip("\n"), "{{FORM}}": demote(form).rstrip("\n"), "{{CARD}}": demote(standalone_split(card)).rstrip("\n"), "{{EVALUATION}}": demote(standalone_split(evaluation)).rstrip("\n"), "{{SPLIT_VERSION}}": split_version, "{{VOCAB}}": vocab, "{{CORE}}": demote(cr), "{{TRIGGER}}": demote(standalone_split(trigger)).rstrip("\n")}),
    os.path.join(DIR, "AI-Record-Review-Bundle.md"): fill(
        "review-core.md", review,
        ("{{CORE}}", "{{CORE_VERSION}}", "{{BUNDLE_VERSION}}", "{{BUNDLE_DATE}}", "{{FORM_VERSION}}", "{{SPLIT_VERSION}}", "{{TRIGGER}}"),
        {"{{BUNDLE_VERSION}}": review_version, "{{BUNDLE_DATE}}": review_date,
         "{{FORM_VERSION}}": form_version, "{{CORE_VERSION}}": core_version, "{{SPLIT_VERSION}}": split_version,
         "{{CORE}}": demote(cr), "{{TRIGGER}}": demote(standalone_split(trigger)).rstrip("\n")}),
}

if "--check" in sys.argv[1:]:
    stale = [rel for rel, text in outputs.items()
             if not os.path.exists(os.path.join(ROOT, rel)) or open(os.path.join(ROOT, rel), encoding="utf-8").read() != text]
    if stale:
        sys.exit("build_bundle: out of date: " + ", ".join(stale) + "; run python3 02-Forms/build_bundle.py")
    for rel in outputs:
        print(rel, "is up to date")
    sys.exit(0)
for rel, text in outputs.items():
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", rel + ",", text.count("\n"), "lines")
