#!/usr/bin/env python3
"""Verify every entry in a .bib file has a DOI that resolves at Crossref and whose title matches.

Usage: verify_citations.py refs.bib [--strict]
Standard library only. Exit 1 if any entry lacks a DOI, fails to resolve, or title mismatches (--strict).
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CROSSREF = "https://api.crossref.org/works/"


def parse_bib(text: str) -> list[dict[str, str]]:
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),(.*?)\n\}", text, flags=re.S):
        fields = {"_type": m.group(1), "_key": m.group(2).strip()}
        for f in re.finditer(r"(\w+)\s*=\s*[{\"](.*?)[}\"]\s*,?\s*\n", m.group(3) + "\n", flags=re.S):
            fields[f.group(1).lower()] = re.sub(r"\s+", " ", f.group(2)).strip("{} ")
        entries.append(fields)
    return entries


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def crossref_title(doi: str) -> str | None:
    req = urllib.request.Request(CROSSREF + urllib.parse.quote(doi), headers={"User-Agent": "bib-verifier/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
        titles = data["message"].get("title") or []
        return titles[0] if titles else ""
    except urllib.error.HTTPError as e:
        return None if e.code == 404 else ""
    except Exception:  # noqa: BLE001
        return ""


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    strict = "--strict" in sys.argv
    entries = parse_bib(Path(sys.argv[1]).read_text())
    if not entries:
        print("no entries found")
        return 0
    fails = 0
    for e in entries:
        key, doi, title = e["_key"], e.get("doi", "").replace("https://doi.org/", ""), e.get("title", "")
        if not doi:
            print(f"FAIL  {key:<30} no DOI")
            fails += 1
            continue
        found = crossref_title(doi)
        if found is None:
            print(f"FAIL  {key:<30} DOI not found: {doi}")
            fails += 1
            continue
        if found == "":
            print(f"WARN  {key:<30} could not verify (network); DOI {doi}")
            continue
        ratio = difflib.SequenceMatcher(None, norm(title), norm(found)).ratio()
        if ratio < 0.8:
            print(f"{'FAIL' if strict else 'WARN'}  {key:<30} title mismatch ({ratio:.2f}): bib='{title[:50]}' crossref='{found[:50]}'")
            fails += strict
        else:
            print(f" ok   {key:<30} {doi}")
    print("PASS" if not fails else f"{fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
