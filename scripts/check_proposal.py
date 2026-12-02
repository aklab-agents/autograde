#!/usr/bin/env python3
"""Check a proposal/paper folder against its *.toml limits.

Usage: check_proposal.py <folder>          (expects proposal.toml or paper.toml + proposal.md/draft.md)
Exit code 1 on any failure. Standard library only; pypdf optional for page counts.
"""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path


def sections(md: str) -> dict[str, str]:
    out: dict[str, list[str]] = {}
    cur = None
    for line in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def words(text: str) -> int:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return len(re.findall(r"\b\w+\b", text))


def main(folder: Path) -> int:
    cfg_path = next((p for p in (folder / "proposal.toml", folder / "paper.toml") if p.exists()), None)
    if not cfg_path:
        print(f"no proposal.toml/paper.toml in {folder}")
        return 1
    cfg = tomllib.loads(cfg_path.read_text())
    md_path = folder / ("proposal.md" if cfg_path.name == "proposal.toml" else "draft.md")
    if not md_path.exists():
        print(f"missing {md_path.name}")
        return 1
    md = md_path.read_text()
    secs = sections(md)
    fails = 0
    print(f"== {cfg.get('name', folder.name)} ({md_path.name})")

    for s in cfg.get("sections", []):
        title, body = s["title"], secs.get(s["title"])
        if body is None:
            if s.get("required"):
                print(f"FAIL  missing required section: ## {title}")
                fails += 1
            continue
        n = words(body)
        limit = s.get("max_words", 0)
        status = "FAIL" if limit and n > limit else ("WARN" if s.get("required") and n == 0 else " ok ")
        if status == "FAIL":
            fails += 1
        print(f"{status}  {title:<22} {n:>6} words" + (f" / {limit}" if limit else ""))

    total = words(md)
    lim = cfg.get("limits", {})
    mx = lim.get("max_words_total", 0)
    if mx and total > mx:
        print(f"FAIL  total {total} words > {mx}")
        fails += 1
    else:
        print(f" ok   total {total} words" + (f" / {mx}" if mx else ""))

    pdf = folder / lim.get("pdf_file", "")
    if lim.get("max_pages_pdf", 0) and pdf.exists():
        try:
            from pypdf import PdfReader

            pages = len(PdfReader(str(pdf)).pages)
            if pages > lim["max_pages_pdf"]:
                print(f"FAIL  {pdf.name}: {pages} pages > {lim['max_pages_pdf']}")
                fails += 1
            else:
                print(f" ok   {pdf.name}: {pages} pages / {lim['max_pages_pdf']}")
        except ImportError:
            print("WARN  pypdf not installed; skipping page count")

    print("PASS" if not fails else f"{fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1])))
