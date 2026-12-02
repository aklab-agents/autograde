#!/usr/bin/env python3
"""Send a draft to several independent model reviewers and save their critiques.

Usage:
  council.py <draft.md> --rubric prompts/council/reviewer_nsf.md [--no-anthropic] [--no-openai] [--no-local]
             [--context call.md checklist.md ...]

Reviewers are enabled by the presence of keys in .env / environment:
  ANTHROPIC_API_KEY  -> Claude     (pip install anthropic)
  OPENAI_API_KEY     -> ChatGPT    (pip install openai)
  LOCAL_BASE_URL     -> any OpenAI-compatible endpoint, e.g. Hermes / local model (pip install openai)
Output: <draft dir>/reviews/YYYYMMDD-<reviewer>.md and a printed Muse prompt for manual pasting.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Change these two when models move on; keep them in one place.
ANTHROPIC_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-opus-5-5")
OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-5")


def load_env() -> None:
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def build_prompt(rubric: str, draft: str, context: list[str]) -> str:
    parts = [rubric.strip(), "\n\n---\n# Context (call, checklist, profile)\n"]
    parts += [c for c in context] or ["(none)"]
    parts += ["\n\n---\n# Draft to review\n", draft]
    return "\n".join(parts)


def review_anthropic(prompt: str) -> str:
    import anthropic

    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=ANTHROPIC_MODEL, max_tokens=4000, messages=[{"role": "user", "content": prompt}]
    )
    return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")


def review_openai_compatible(prompt: str, model: str, base_url: str | None, api_key: str) -> str:
    from openai import OpenAI

    client = OpenAI(base_url=base_url, api_key=api_key)
    r = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}])
    return r.choices[0].message.content or ""


def main() -> int:
    load_env()
    ap = argparse.ArgumentParser()
    ap.add_argument("draft")
    ap.add_argument("--rubric", default=str(ROOT / "prompts/council/reviewer_generic.md"))
    ap.add_argument("--context", nargs="*", default=[])
    ap.add_argument("--no-anthropic", action="store_true")
    ap.add_argument("--no-openai", action="store_true")
    ap.add_argument("--no-local", action="store_true")
    a = ap.parse_args()

    draft_path = Path(a.draft)
    draft = draft_path.read_text()
    rubric = Path(a.rubric).read_text()
    profile = ROOT / "memory/lab-profile.md"
    context = [Path(c).read_text() for c in a.context]
    if profile.exists():
        context.insert(0, profile.read_text())
    prompt = build_prompt(rubric, draft, context)

    out_dir = draft_path.parent / "reviews"
    out_dir.mkdir(exist_ok=True)
    stamp = time.strftime("%Y%m%d")

    reviewers: list[tuple[str, callable]] = []
    if not a.no_anthropic and os.environ.get("ANTHROPIC_API_KEY"):
        reviewers.append(("claude", lambda: review_anthropic(prompt)))
    if not a.no_openai and os.environ.get("OPENAI_API_KEY"):
        reviewers.append(("chatgpt", lambda: review_openai_compatible(prompt, OPENAI_MODEL, None, os.environ["OPENAI_API_KEY"])))
    if not a.no_local and os.environ.get("LOCAL_BASE_URL"):
        reviewers.append(("local", lambda: review_openai_compatible(
            prompt, os.environ.get("LOCAL_MODEL", "hermes"), os.environ["LOCAL_BASE_URL"], os.environ.get("LOCAL_API_KEY", "none"))))

    if not reviewers:
        print("no API reviewers enabled (set keys in .env). Writing manual prompt only.")

    for name, fn in reviewers:
        print(f"-> {name} ...", end=" ", flush=True)
        try:
            text = fn()
            (out_dir / f"{stamp}-{name}.md").write_text(f"<!-- reviewer: {name} · rubric: {Path(a.rubric).name} -->\n\n{text}\n")
            print("saved")
        except Exception as e:  # noqa: BLE001
            print(f"failed: {type(e).__name__}: {e}")

    manual = out_dir / f"{stamp}-PROMPT-for-muse.md"
    manual.write_text(prompt)
    print(f"\nManual reviewer (Muse etc.): paste {manual} and save the reply as {out_dir}/{stamp}-muse.md")
    print(f"Then reconcile with prompts/council/reconcile.md -> {out_dir}/RESOLUTION.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
