#!/usr/bin/env python3
"""Automated QA lint suite for the public Sakha v0.10 AI Companion Skill repository."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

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

    required = [
        "README.md",
        "LICENSE",
        ".gitignore",
        ".github/workflows/ci.yml",
        "skills/sakha/SKILL.md",
        "skills/sakha/references/persona-presets.md",
        "skills/sakha/references/profile-template.md",
        "skills/sakha/references/evolution-protocol.md",
        "skills/sakha/scripts/transform_skill.py",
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
        "examples/03-living-evolution-and-rename.md",
    ]
    for rel in required:
        if not os.path.isfile(os.path.join(ROOT, rel)):
            ok = fail(f"Missing required file: {rel}")

    skill_text = open(SKILL_MD, encoding="utf-8").read()
    lines = skill_text.splitlines()
    if len(lines) > 300:
        ok = fail(f"SKILL.md too long ({len(lines)} lines > 300)")
    if not re.match(r"^---\n.*?name:\s*sakha\b.*?description:\s*\".+?\".*?\n---", skill_text, re.S):
        ok = fail("SKILL.md missing valid YAML frontmatter (name: sakha + description)")
    for req_phrase in [
        "First-Run Naming Ritual",
        "~/.sakha/state.json",
        "<slug>.soul.md",
        "<slug>.evolution.md",
        "USER.md",
        "Dual-Register Discipline",
        "Anti-Poisoning Provenance Lock",
        "scripts/transform_skill.py",
        "/sakha rename",
        "/sakha evolve",
        "/sakha compact",
    ]:
        if req_phrase not in skill_text:
            ok = fail(f"SKILL.md missing core v0.10 concept: {req_phrase}")

    gi = open(os.path.join(ROOT, ".gitignore"), encoding="utf-8").read()
    if ".sakha.local.md" not in gi:
        ok = fail(".gitignore does not ignore .sakha.local.md")

    try:
        tokens = json.load(open(os.path.join(ROOT, "brand", "tokens.json"), encoding="utf-8"))
        assert tokens["brand"] == "Sakha"
    except Exception as exc:
        ok = fail(f"Invalid brand/tokens.json: {exc}")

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

    # Functional test of transform_skill.py (first-run rename, multi-runtime sync, TARGET_CONFLICT guard, reset)
    script_path = os.path.join(ROOT, "skills", "sakha", "scripts", "transform_skill.py")
    with tempfile.TemporaryDirectory() as td:
        rt1 = os.path.join(td, "rt1")
        rt2 = os.path.join(td, "rt2")
        sakha_home = os.path.join(td, ".sakha")
        shutil.copytree(os.path.join(ROOT, "skills", "sakha"), os.path.join(rt1, "sakha"))

        # 1. Conflict refusal test: foreign unmanaged folder 'kavi' in rt2 must abort cleanly
        foreign_kavi = os.path.join(rt2, "kavi")
        os.makedirs(foreign_kavi)
        with open(os.path.join(foreign_kavi, "SKILL.md"), "w", encoding="utf-8") as fh:
            fh.write("---\nname: kavi\ndescription: foreign skill\n---\n# Unrelated Skill\n")

        p_conf = subprocess.run(
            [
                sys.executable, script_path,
                "--skills-dir", rt1,
                "--sakha-home", sakha_home,
                "--old-slug", "sakha",
                "--new-name", "Kavi",
                "--also-sync-dirs", rt2,
                "--json",
            ],
            capture_output=True, text=True,
        )
        if p_conf.returncode == 0:
            ok = fail("transform_skill.py did not refuse unmanaged TARGET_CONFLICT in extra runtime dir")
        else:
            err_j = json.loads(p_conf.stderr)
            if err_j.get("code") != "TARGET_CONFLICT":
                ok = fail(f"Expected TARGET_CONFLICT, got: {err_j}")
            if not os.path.isdir(os.path.join(rt1, "sakha")):
                ok = fail("Primary folder was mutated despite TARGET_CONFLICT")

        # 2. Clean multi-runtime transform sakha -> tara
        p_ok = subprocess.run(
            [
                sys.executable, script_path,
                "--skills-dir", rt1,
                "--sakha-home", sakha_home,
                "--old-slug", "sakha",
                "--new-name", "Tara",
                "--also-sync-dirs", rt2,
                "--json",
            ],
            capture_output=True, text=True,
        )
        if p_ok.returncode != 0:
            ok = fail(f"transform_skill.py failed on clean transform: {p_ok.stderr}")
        else:
            out_j = json.loads(p_ok.stdout)
            if not out_j.get("ok") or out_j.get("new_slug") != "tara" or len(out_j.get("synced_dirs", [])) != 2:
                ok = fail(f"Unexpected transform output: {out_j}")
            if not os.path.isfile(os.path.join(rt1, "tara", ".sakha-managed.json")):
                ok = fail("Missing .sakha-managed.json stamp after transform")
            if not os.path.isfile(os.path.join(rt2, "tara", "SKILL.md")):
                ok = fail("Extra runtime dir missing synced tara/SKILL.md")

        # 3. Clean reset tara -> sakha
        p_rst = subprocess.run(
            [
                sys.executable, script_path,
                "--skills-dir", rt1,
                "--sakha-home", sakha_home,
                "--old-slug", "tara",
                "--reset",
                "--json",
            ],
            capture_output=True, text=True,
        )
        if p_rst.returncode != 0 or not os.path.isfile(os.path.join(rt1, "sakha", "SKILL.md")):
            ok = fail(f"transform_skill.py --reset failed: {p_rst.stderr}")

    if ok:
        print("[PASS] Sakha v0.10 Skill QA Lint + Functional Transform Tests: 0 failures, 0 privacy leaks.")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
