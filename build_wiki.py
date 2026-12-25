#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["pyyaml"]
# ///
"""Write lehrplan-wiki/wiki/, the part of the LehrplanPLUS wiki that may be passed on.

    uv run --script build_wiki.py ../lp-plus-llm-wiki

Reads the source wiki, never writes to it. Replaces lehrplan-wiki/wiki/ completely;
README and skills beside it are written by hand and stay untouched.
Included: the curriculum text; service materials as title, kind and link.
Left out: material descriptions, PDF text, glossary.
"""
import os
import posixpath
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import yaml

KINDS = {"fachlehrplan": "Fachlehrplan", "jahrgangsstufenprofil": "Grundlegende Kompetenzen (Jahrgangsstufenprofil)",
         "fachprofil": "Fachprofile", "auftrag": "Bildungs- und Erziehungsauftrag", "ziele": "Übergreifende Ziele"}
LINK = re.compile(r"\]\((?!https?:)([^)\s]+)\)")
SECTION = re.compile(r"(?m)^## (?:\S+ )?(\d+(?:\.\d+)+ .+)$")
OUT = Path(__file__).parent / "lehrplan-wiki/wiki"


def read(root: Path) -> dict:
    pages = {}
    for path in sorted(root.rglob("*.md")):
        if not path.name.startswith("_"):
            _, header, body = path.read_text(encoding="utf-8").split("---\n", 2)
            pages[path.relative_to(root).as_posix()] = (yaml.safe_load(header), body.strip())
    return pages


def slug(name: str) -> str:
    name = name.lower().translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}))
    return re.sub(r"[^a-z0-9]+", "-", name).strip("-")


def write(name: str, text: str):
    (OUT / name).parent.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(text.rstrip() + "\n", encoding="utf-8")


def main():
    source = Path(sys.argv[1]).resolve()
    pages = read(source / "wiki")
    if not pages:
        raise SystemExit(f"ERROR: no pages in {source}/wiki")
    # The day the site was read, not the day of this build.
    read_on = date.fromtimestamp(max(p.stat().st_mtime for p in (source / ".cache/html").glob("*.html"))).isoformat()
    shutil.rmtree(OUT, ignore_errors=True)

    chosen = {n: p for n, p in pages.items() if p[0]["typ"] in KINDS}
    places: dict = {}  # material page -> curriculum pages that link to it
    for name, (meta, body) in chosen.items():
        def relink(match):
            path = posixpath.normpath(posixpath.join(posixpath.dirname(name), match[1].split("#")[0]))
            if path not in pages:
                raise SystemExit(f"ERROR: {name} links to {match[1]}, which does not exist")
            if path in chosen:
                return match[0]
            if pages[path][0]["typ"] == "material":
                places.setdefault(path, {})[name] = None
            return f"]({pages[path][0]['quelle']})"

        header = {k: meta[k] for k in ("title", "typ", "jahrgangsstufe", "fach", "variante", "quelle") if meta.get(k)}
        header["stand"] = read_on
        write(name, f"---\n{yaml.safe_dump(header, allow_unicode=True, sort_keys=False, width=1000)}---\n\n"
                    + LINK.sub(relink, body))

    for name, (meta, body) in pages.items():
        if meta["typ"] == "material":  # a material page also names its places itself
            for link in LINK.findall(body):
                path = posixpath.normpath(posixpath.join(posixpath.dirname(name), link.split("#")[0]))
                if path in chosen:
                    places.setdefault(name, {})[path] = None

    groups: dict = {}
    for name, (meta, body) in chosen.items():
        variant = f", {meta['variante']}" if meta.get("variante") else ""
        group = (f"Jahrgangsstufe {meta['jahrgangsstufe']}: {meta['fach']}{variant}" if meta["typ"] == "fachlehrplan"
                 else f"{KINDS[meta['typ']]}, Jahrgangsstufe {meta['jahrgangsstufe']}")
        sections = "; ".join(SECTION.findall(body)) if meta["typ"] == "fachlehrplan" else ""
        groups.setdefault((list(KINDS).index(meta["typ"]), group), []).append(
            f"- [{meta['title']}]({name})" + (f": {sections}" if sections else ""))
    lines = ["# Inhaltsverzeichnis", "", f"LehrplanPLUS Grundschule Bayern, gelesen am {read_on}.",
             "Materialien (Titel und Links): Ordner [materialien](materialien/).", ""]
    for key in sorted(groups):
        lines += [f"## {key[1]}", "", *groups[key], ""]
    write("INDEX.md", "\n".join(lines))

    lists: dict = {}
    for name, (meta, _) in pages.items():
        if meta["typ"] == "material":
            to = ", ".join(f"[{(pages[p][0]['fach'] or 'Übergreifend')} {pages[p][0]['jahrgangsstufe']} {pages[p][0]['title'].split(':')[0]}](../{p})"
                           for p in places.get(name, {}))
            line = (f"- [{meta['title'].replace('[', '(').replace(']', ')')}]({meta['quelle']}), {meta['materialart'].split(' Erläuterung_')[0]}, "
                    f"Jg. {meta['jahrgangsstufe']}" + (f"; zu {to}" if to else ""))
            # The site names no subject for some, all English ones included: go by the pages that link to them.
            linked = {pages[p][0]["fach"] for p in places.get(name, {}) if pages[p][0]["typ"] in ("fachlehrplan", "fachprofil")}
            found = meta["fach"] or (linked.pop() if len(linked) == 1 else "Fächerübergreifend")
            for subject in found.split(", "):
                lists.setdefault(subject, []).append(line)
    for subject, entries in lists.items():
        write(f"materialien/{slug(subject)}.md", "\n".join(
            [f"# Servicematerialien: {subject}", "",
             "Amtliche Aufgabenbeispiele und Erläuterungen. Der Inhalt steht nur auf der verlinkten Seite.", "",
             *sorted(entries, key=str.lower)]))

    files = list(OUT.rglob("*.md"))
    for file in files:  # every link inside the folder must work
        for link in LINK.findall(file.read_text(encoding="utf-8")):
            if not (file.parent / link.split("#")[0]).exists():
                raise SystemExit(f"ERROR: broken link in {file}: {link}")
    print(f"OK: {len(chosen)} curriculum pages, {sum(n.startswith('materialien/') for n in pages)} materials in "
          f"{len(lists)} lists, {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.1f} MB, read {read_on}")


if __name__ == "__main__":
    main()
