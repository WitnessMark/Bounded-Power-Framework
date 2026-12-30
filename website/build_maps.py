"""Generate the Maps tab from the map documents: their sections, and an index of
every Core Requirements rule each passage cites.
Usage: python3 build_maps.py /path/to/Bounded-Power-Framework output-folder

Every document in 05-Reference/05-Maps is shown. ABOUT gives a map its place, short
name and question; a new map without an entry appears under "More maps".
"""
import json
import posixpath
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from markdown_it import MarkdownIt
from build_reading import OUTLINE_PATH, SOURCES, heading_slug
from source_repo import BASE, Checkout, source_url

FOLDER = "05-Reference/05-Maps/"
VIEWS, TRACING = "Seven views of the framework", "Tracing maps"
# file: (address, title, group, the question it answers)
ABOUT = {
    "BPF-Architectural-Blueprint": ("blueprint", "Architectural Blueprint", "Start here", "How does the whole framework fit together?"),
    "BPF-Authority-Map": ("authority", "Authority Map", VIEWS, "Who can act, and through which relationship?"),
    "BPF-Power-Map": ("power", "Power Map", VIEWS, "What can a power do, and where are its limits?"),
    "BPF-Harm-Map": ("harm", "Harm Map", VIEWS, "What can be harmed, and how does harm spread?"),
    "BPF-Dependency-and-Independence-Map": ("dependency", "Dependency and Independence Map", VIEWS, "What is connected, and what would fail together?"),
    "BPF-Protective-Mechanisms-Map": ("protective", "Protective Mechanisms Map", VIEWS, "What detects a problem and stops it?"),
    "BPF-Lifecycle-Map": ("lifecycle", "Lifecycle Map", VIEWS, "When does a power begin, change and end?"),
    "BPF-Repair-and-Recovery-Map": ("repair", "Repair and Recovery Map", VIEWS, "How is harm undone, and what remains after ending?"),
    "BPF-Foundational-Map": ("foundational", "Foundational Map", TRACING, "Which rules carry out each founding idea?"),
    "BPF-Reverse-Map": ("reverse", "Reverse Map", TRACING, "Why does each rule exist?"),
}
# These number their own headings 4.1, 4.2 and so on, which are not rule numbers.
OWN_NUMBERS = {"blueprint"}
CONTENTS = {"Navigation", "Contents"}  # lists of links that the page's own menu replaces
TOP = ("h1", "h2", "h3", "h4")
CLOSE = {"tr_open": "tr_close", "paragraph_open": "paragraph_close"}


def read_rules(core):
    rules, part, group, slugs = [], "", "", {}
    for line in core.splitlines():
        m = re.match(r"(#{1,6}) (.+?)\s*$", line)
        if not m:
            continue
        slug = heading_slug(m[2], slugs)
        if m[1] == "#":
            part, group = m[2], ""
        elif m[1] == "##":
            group = m[2]
        elif r := re.match(r"(\d\.(?:[A-E]\.)?\d+) (.+)", m[2]):
            rules.append({"id": r[1], "title": r[2], "part": part, "group": group, "slug": slug})
    return rules


NUMBER = r"[1-7]\.(?:[A-E]\.)?"
END = r"(?!\w|\.\d)"
CITED = re.compile(rf"(?<![\w.])({NUMBER})(\d{{1,2}}){END}((?:\s?[–/-]\s?(?:{NUMBER})?\d{{1,2}}{END})*)")


def cite(text, known, found, link=True):
    """Escape text and link its rule numbers. Adds every rule cited to found,
    including the ones inside a range such as 3.B.6–7 or 5.1–5.4."""
    def button(rule, shown):
        return f'<a class="rule-ref" href="#maps/rule/{rule}">{shown}</a>'
    out, at = [], 0
    for m in CITED.finditer(text):
        prefix, last = m[1], int(m[2])
        if prefix + m[2] not in known:
            continue
        out += [escape(text[at:m.start()]), button(prefix + m[2], prefix + m[2])]
        at = m.end()
        found.add(prefix + m[2])
        for t in re.finditer(rf"(\s?[–/-]\s?)({NUMBER})?(\d{{1,2}})", m[3]):
            here, n = t[2] or prefix, int(t[3])
            rule = here + t[3]
            if rule not in known:
                out.append(escape(t[0]))
                continue
            if "/" not in t[1] and here == prefix:
                found.update({f"{here}{i}" for i in range(last, n)} & known)
            found.add(rule)
            prefix, last = here, n
            out += [escape(t[1]), button(rule, (t[2] or "") + t[3])]
    out.append(escape(text[at:]))
    return "".join(out) if link else escape(text)


def site_link(href, path, anchors, key):
    """A link's address on this site where the site has the page, else on GitHub."""
    if href.startswith("#"):
        section = anchors.get(unquote(href[1:]))
        return f"#maps/{key}" + (f"?section={section}" if section else "")
    parts = urlsplit(href)
    if href.startswith(BASE):
        dest, fragment = unquote(href[len(BASE):].partition("#")[0]), parts.fragment
    elif parts.scheme or parts.netloc:
        return href
    else:
        dest, fragment = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parts.path))), parts.fragment
    stem = dest[len(FOLDER):-3] if dest.startswith(FOLDER) and dest.endswith(".md") else None
    if stem in ABOUT:
        return "#maps/" + ABOUT[stem][0]
    if dest == OUTLINE_PATH:
        return "#read/core"
    reading = next((k for k, s in SOURCES.items() if s[0] == dest and k not in ("registration", "review", "witness")), None)
    if reading:
        return f"#read/{reading}?view=full" + ("&section=" + quote(fragment, safe="") if fragment else "")
    return BASE + quote(dest, safe="/") + ("#" + fragment if fragment else "")


def read_map(text, path, key, known):
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    tokens, slugs, parts = md.parse(text), {}, []
    for i, t in enumerate(tokens):
        if t.type == "heading_open" and t.level == 0:
            slug = heading_slug(tokens[i + 1].content, slugs)
            if t.tag in TOP:
                title = "".join(c.content for c in tokens[i + 1].children if c.type in ("text", "code_inline"))
                parts.append({"level": int(t.tag[1]), "title": title, "slug": slug, "tokens": [], "drop": 3})
        if not parts:
            parts.append({"level": 1, "title": "", "slug": "", "tokens": [], "drop": 0})
        if parts[-1]["drop"]:
            parts[-1]["drop"] -= 1
        else:
            parts[-1]["tokens"].append(t)
    name = parts[0]["title"]
    parts[0].update(level=2, title="About this map")
    anchors = {p["slug"]: p["slug"] for p in parts}
    inside = {"link": False}

    def draw_text(self, toks, i, options, env):
        return cite(toks[i].content, known, set(), not inside["link"])

    def link_open(self, toks, i, options, env):
        inside["link"] = True
        href = site_link(toks[i].attrGet("href") or "", path, anchors, key)
        away = "" if href.startswith("#") else ' target="_blank" rel="noopener noreferrer"'
        return f'<a href="{escape(href)}"{away}>'

    def link_close(self, toks, i, options, env):
        inside["link"] = False
        return "</a>"
    for rule, draw in (("text", draw_text), ("link_open", link_open), ("link_close", link_close)):
        md.add_render_rule(rule, draw)

    sections, cited = [], set()
    for p in parts:
        if p["title"] in CONTENTS:
            continue
        toks = p["tokens"]
        for i, t in enumerate(toks):
            # The page's security policy blocks inline styles, so column alignment is a class.
            if t.type in ("th_open", "td_open") and t.attrGet("style"):
                t.attrs = {"class": t.attrs["style"].replace("text-align:", "align-")}
            if t.type in CLOSE:
                found = set()
                for u in toks[i + 1:]:
                    if u.type == CLOSE[t.type]:
                        break
                    for c in u.children or []:
                        if c.type == "text":
                            cite(c.content, known, found)
                if found:
                    t.attrSet("data-rules", " ".join(sorted(found)))
                    cited |= found
            if t.type in ("paragraph_open", "paragraph_close"):
                t.hidden = False
        own = set()
        if key not in OWN_NUMBERS:
            cite(p["title"], known, own)
            cited |= own
        sections.append({"level": p["level"], "title": p["title"], "slug": p["slug"], "rules": sorted(own),
                         "html": md.renderer.render(toks, md.options, {})})
    return name, sections, len(cited)


def main():
    checkout, output = Checkout(sys.argv[1]), Path(sys.argv[2])
    rules = read_rules(checkout.read(SOURCES["core"][0]))
    known = {r["id"] for r in rules}
    files = {f[len(FOLDER):-3]: f for f in checkout.files if re.fullmatch(re.escape(FOLDER) + r"[^/]+\.md", f) and not f.endswith("/README.md")}
    order = [s for s in ABOUT if s in files] + sorted(s for s in files if s not in ABOUT)
    maps = []
    for stem in order:
        key, title, group, question = ABOUT.get(stem, (heading_slug(stem, {}), "", "More maps", ""))
        name, sections, count = read_map(checkout.read(files[stem]), files[stem], key, known)
        maps.append({"key": key, "title": title or name or stem, "group": group, "question": question,
                     "source": source_url(files[stem]), "cited": count, "sections": sections})
    data = {"maps": maps, "rules": rules}
    (output / "maps.js").write_text("window.WM_MAPS = " + json.dumps(data, ensure_ascii=True, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"{len(maps)} maps, {sum(len(m['sections']) for m in maps)} sections, {len(rules)} rules")


if __name__ == "__main__":
    main()
