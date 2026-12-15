#!/usr/bin/env python3
"""Automated QA lint suite for the public Sakha AI Companion Skill repository."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_MD = os.path.join(ROOT, "skills", "sakha", "SKILL.md")

FORBIDDEN_PRIVACY_TERMS = [
    "mao mao",
    "maomao",
    "ufal",
    "naufal",
    "abinyaalwi",
    "karsa",
    "my brain",
    "h:\\my drive",
    "e:\\02",
    "pref-051",
]


def fail(msg):
    print(f"[FAIL] {msg}")
    return False


def main():
    ok = True

    # 1. Required files exist
    required = [
        "README.md",
        "LICENSE",
        ".gitignore",
        ".github/workflows/ci.yml",
        "skills/sakha/SKILL.md",
        "skills/sakha/references/persona-presets.md",
        "skills/sakha/references/profile-template.md",
        "brand/BRAND.md",
        "brand/tokens.json",
        "brand/svg/sakha-symbol.svg",
        "brand/svg/sakha-symbol-dark.svg",
        "brand/svg/sakha-symbol-small.svg",
        "brand/svg/sakha-symbol-black.svg",
        "brand/svg/sakha-symbol-white.svg",
        "brand/svg/sakha-avatar-dark.svg",
        "brand/svg/sakha-lockup.svg",
        "brand/svg/sakha-lockup-dark.svg",
        "brand/banner/sakha-github-banner.png",
        "examples/01-first-run-naming-ritual.md",
        "examples/02-dual-register-coding-session.md",
    ]
    for rel in required:
        if not os.path.isfile(os.path.join(ROOT, rel)):
            ok = fail(f"Missing required file: {rel}")

    # 2. Validate SKILL.md frontmatter & length
    skill_text = open(SKILL_MD, encoding="utf-8").read()
    lines = skill_text.splitlines()
    if len(lines) > 300:
        ok = fail(f"SKILL.md too long ({len(lines)} lines > 300)")
    if not re.match(r"^---\n.*?name:\s*sakha\b.*?description:\s*\".+?\".*?\n---", skill_text, re.S):
        ok = fail("SKILL.md missing valid YAML frontmatter (name: sakha + description)")
    for req_phrase in ["First-Run Naming Ritual", "~/.sakha/persona.md", ".sakha.local.md", "Dual-Register Discipline", "/sakha edit", "/sakha reset"]:
        if req_phrase not in skill_text:
            ok = fail(f"SKILL.md missing core concept: {req_phrase}")

    # 3. Validate .gitignore protects local persona files
    gi = open(os.path.join(ROOT, ".gitignore"), encoding="utf-8").read()
    if ".sakha.local.md" not in gi:
        ok = fail(".gitignore does not ignore .sakha.local.md")

    # 4. Validate tokens.json
    try:
        tokens = json.load(open(os.path.join(ROOT, "brand", "tokens.json"), encoding="utf-8"))
        assert tokens["brand"] == "Sakha"
    except Exception as exc:
        ok = fail(f"Invalid brand/tokens.json: {exc}")

    # 5. Scan ALL text files for privacy leaks, UTF-8 BOM, and em/en-dash clutter
    text_exts = {".md", ".yml", ".yaml", ".json", ".py", ".svg", ".txt"}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in text_exts:
                continue
            fpath = os.path.join(dirpath, fn)
            rel = os.path.relpath(fpath, ROOT)
            raw_bytes = open(fpath, "rb").read()
            if raw_bytes.startswith(b"\xef\xbb\xbf"):
                ok = fail(f"UTF-8 BOM detected in {rel}")
            text = raw_bytes.decode("utf-8")
            low = text.lower()
            if rel != os.path.join("tests", "test_sakha_lint.py"):
                for term in FORBIDDEN_PRIVACY_TERMS:
                    if term in low:
                        ok = fail(f"Private/personal term '{term}' leaked in {rel}")
            if ext in {".md", ".svg"} and ("\u2014" in text or "\u2013" in text):
                ok = fail(f"Em-dash or en-dash found in {rel}")

    if ok:
        print("[PASS] Sakha Skill QA Lint: 0 failures, 0 privacy leaks, all assets verified.")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
