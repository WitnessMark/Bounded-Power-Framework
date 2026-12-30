"""Generate the browser reader and exact AI bundles from the framework repository.
Usage: python3 build_reading.py /path/to/Bounded-Power-Framework output-folder
"""
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit, quote, unquote
from markdown_it import MarkdownIt
import yaml
from source_repo import BASE, REPOSITORY, Checkout, source_url

# key: (path, title, line shown under the title; None shows the document's own version and date)
SOURCES = {
    'orientation': ('01-Framework/SCBP-01-Orientation.md', 'Orientation', 'SCBP-01 · Explanatory, not binding'),
    'core': ('01-Framework/SCBP-04-Core-Requirements.md', 'Core Requirements', None),
    'reasoning': ('00-Reading/3-Understand-the-Framework/BPF-Reasoning.md', 'BPF Reasoning', 'Founding text · non-binding'),
    'classification': ('00-Reading/2-Examine-an-Institution/Classification-Key.md', 'Classification key and map', 'Proposed · Classification only, not a finding'),
    'registration': ('00-Reading/2-Examine-an-Institution/AI-Registration-Bundle.md', 'AI Registration Bundle', None),
    'review': ('00-Reading/2-Examine-an-Institution/AI-Record-Review-Bundle.md', 'AI Record Review Bundle', None),
    'witness': ('00-Reading/1-Something-Happened/AI-Witness-Interview-Bundle.md', 'AI Witness Interview Bundle', None),
    'start': ('00-Reading/00-Start-Here.md', 'Start Here', 'Introduction'),
    'witness-guide': ('00-Reading/1-Something-Happened/Witness-Report-Guide.md', 'Witness Statement Guide', 'Reading guide'),
    'next-steps': ('00-Reading/1-Something-Happened/What-You-Can-Do.md', 'What You Can Do', 'General information · Non-binding'),
    'rights': ('00-Reading/1-Something-Happened/Bill-of-Rights-Crosswalk.md', 'Your Rights and the Core Requirements', 'Reading guide · Non-binding'),
    'inquiry': ('00-Reading/2-Examine-an-Institution/Inquiry-Guide.md', 'Inquiry Guide', 'Reading guide'),
    'reply': ('00-Reading/2-Examine-an-Institution/Right-of-Reply-Guide.md', 'Right of Reply', 'Recommended, optional · Non-binding'),
    'faq': ('00-Reading/3-Understand-the-Framework/FAQ.md', 'FAQ', 'Reading guide'),
    'history': ('00-Reading/3-Understand-the-Framework/Historical-Context.md', 'Historical Context', 'Background · Non-binding'),
    'scope': ('00-Reading/3-Understand-the-Framework/What-This-Is-and-Is-Not.md', 'What This Is and Is Not', 'Introduction · Non-binding'),
    'operations': ('01-Framework/SCBP-03-Operations-Manual.md', 'Operations Manual', 'Operational guidance · Proposed, not adopted'),
    'glossary': ('Glossary.md', 'Glossary', 'Definitions and terminology'),
    'aggregate': ('03-Examples/Aggregate-Example-Report.md', 'Aggregate example report', 'Fictional records · 2026-12-23'),
    'insurance': ('03-Examples/Insurance-Claim-Scenario.md', 'Insurance: the cost of waiting', 'Fictional worked example'),
}
OUTLINE_PATH = "00-Reading/3-Understand-the-Framework/Core-Requirements-Outline.md"
BUNDLE_KEYS = {"registration", "review", "witness"}
md = MarkdownIt("commonmark", {"html": False}).enable("table")

def rewrite_links(tokens, path, key):
    for token in tokens:
        if token.children:
            rewrite_links(token.children, path, key)
        # The page's security policy blocks inline styles, so column alignment is a class.
        if token.type in ("th_open", "td_open") and token.attrGet("style"):
            token.attrs = {"class": token.attrs["style"].replace("text-align:", "align-")}
        if token.type != "link_open":
            continue
        href = token.attrGet("href")
        if not href:
            continue
        parts = urlsplit(href)
        if href == "https://witnessmark.org/witness-report/":
            token.attrSet("href", "witness-report/")
            continue
        if parts.scheme or parts.netloc:
            continue
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parts.path))) if parts.path else path
        # Keep the reading journey on the site, including intra-document section links.
        local = next((k for k, source in SOURCES.items() if source[0] == dest), None)
        if dest == OUTLINE_PATH:
            href = "#read/core"
        elif local in BUNDLE_KEYS:
            href = "#witness" if local == "witness" else "#evaluate"
        elif local:
            href = "#read/" + local + "?view=full"
            if parts.fragment:
                href += "&section=" + quote(parts.fragment, safe="")
        elif dest.rstrip("/") == "03-Examples":
            href = "#catalog"
        else:
            href = BASE + quote(dest, safe="/") + ("#" + parts.fragment if parts.fragment else "")
        token.attrSet("href", href)

def heading_slug(title, counts):
    slug = re.sub(r"[^\w\s-]", "", title.lower())
    slug = re.sub(r"\s", "-", slug)
    n = counts.get(slug, 0)
    counts[slug] = n + 1
    return slug if n == 0 else f"{slug}-{n}"

def tree(text, path, key):
    env = {}
    tokens = md.parse(text, env)
    rewrite_links(tokens, path, key)
    root = {"title": "", "level": 0, "html": "", "children": []}
    stack = [root]
    body = []
    i = 0
    count = 0
    slugs = {}
    def flush():
        if body:
            stack[-1]["html"] += md.renderer.render(body, md.options, env)
            body.clear()
    while i < len(tokens):
        t = tokens[i]
        if t.type == "heading_open" and t.level == 0:
            flush()
            level = int(t.tag[1:])
            title = tokens[i+1].content
            slug = heading_slug(title, slugs)
            i += 3
            if count == 0 and level == 1:
                count += 1
                continue
            count += 1
            while stack[-1]["level"] >= level:
                stack.pop()
            node = {"title": title, "slug": slug, "level": level, "html": "", "children": []}
            stack[-1]["children"].append(node)
            stack.append(node)
        else:
            body.append(t)
            i += 1
    flush()
    return root

def edition(text):
    """Version and date from a document's own status line."""
    m = re.search(r"\b(v\d+(?:\.\d+)*) · (\d{4}-\d{2}-\d{2})\b", text[:1500])
    if not m:
        raise ValueError("No version and date near the top of the document")
    return m[1] + " · " + m[2]

# The site presents the current framework only. These notes about earlier editions
# are left out of the pages it displays. The AI bundles are never altered.
WITHOUT_HISTORY = [
    ("witness-guide", r"## Statements made with the earlier form\n+[^\n]+\n+", ""),
    ("glossary", r" Reports made with the earlier Witness Report form v1 [^.\n]*\.", ""),
]
HISTORY_LEFT = re.compile(r"previous/|change statement|development archive|BPF-2026-12-23|corrects \[?v1|earlier (?:Witness Report )?form|release baseline", re.I)

def status_line(line):
    """The Core Requirements status line without its notes and links about earlier editions.
    The status itself, such as "Working draft" or "Not in effect", always stays."""
    parts = []
    for part in line.split(" · "):
        if HISTORY_LEFT.search(part):
            part = part.partition(";")[0]
            if HISTORY_LEFT.search(part):
                continue
        parts.append(part)
    return " · ".join(parts)

def current_only(key, text):
    if key == "core":
        text = re.sub(r"^\*SCBP-04 · .*$", lambda m: status_line(m[0]), text, count=1, flags=re.M)
    for target, pattern, replacement in WITHOUT_HISTORY:
        if target == key:
            text = re.sub(pattern, replacement, text)
    left = HISTORY_LEFT.search(text)
    if left:
        raise ValueError(f"{key} still mentions the framework's history: {text[max(0, left.start()-80):left.end()+80]!r}")
    return text

def main():
    checkout, output = Checkout(sys.argv[1]), Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    docs, bundles = {}, {}
    for key, (path, title, version) in SOURCES.items():
        text = checkout.read(path)
        meta = {"title": title, "version": version or edition(text), "source": source_url(path)}
        if key in BUNDLE_KEYS:
            bundles[key] = {**meta, "markdown": text}
        else:
            docs[key] = {**meta, "tree": tree(current_only(key, text), path, key)}
    core = checkout.read(SOURCES["core"][0])
    docs["core"]["rules"] = len(re.findall(r"^### [1-7]\.", core, re.M))
    vocab = yaml.safe_load(checkout.read("02-Forms/VOCAB.yml"))
    docs["classification"]["codes"] = {"sector": vocab["card_sector"], "function": vocab["card_function"]}
    docs["core"]["outlineSource"] = source_url(OUTLINE_PATH)
    for name, var, data in (("reading.js", "WM_READING", docs), ("bundles.js", "WM_BUNDLES", bundles)):
        (output / name).write_text("// Generated from " + REPOSITORY + "\nwindow." + var + " = " + json.dumps(data, ensure_ascii=True, separators=(",", ":")) + ";\n", encoding="utf-8")

if __name__ == "__main__":
    main()
