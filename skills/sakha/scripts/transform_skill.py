#!/usr/bin/env python3
"""Transform an installed Sakha skill folder and soul files to match the companion's chosen name.

Usage:
  python transform_skill.py --skills-dir ~/.gemini/config/skills --old-slug sakha --new-name "Kavi"
  python transform_skill.py --skills-dir ~/.gemini/config/skills --old-slug kavi --reset
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys


def slugify(name: str) -> str:
    s = name.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if not s:
        raise ValueError("Companion name must contain at least one letter or digit.")
    return s


def rewrite_skill_md(path: str, old_slug: str, new_slug: str, new_name: str, is_reset: bool) -> None:
    text = open(path, encoding="utf-8").read()
    # Update YAML frontmatter name
    text = re.sub(r"(?m)^name:\s*\S+\s*$", f"name: {new_slug}", text, count=1)
    # Update slash commands (/old_slug -> /new_slug)
    text = re.sub(rf"/{re.escape(old_slug)}\b", f"/{new_slug}", text)
    # Update heading if transformed to named companion (or restore on reset)
    if is_reset:
        text = re.sub(r"(?m)^# .+Living Companion Soul Skill.*$", "# Sakha v0.10: Living Companion Soul Skill", text, count=1)
        text = re.sub(r"(?m)^  active_companion:.*\n", "", text)
    else:
        text = re.sub(
            r"(?m)^# .+Living Companion Soul Skill.*$",
            f"# {new_name} (Powered by Sakha v0.10): Living Companion Soul Skill",
            text,
            count=1,
        )
        if "active_companion:" in text:
            text = re.sub(r'(?m)^  active_companion:.*$', f'  active_companion: "{new_name}"', text)
        else:
            text = re.sub(
                r'(?m)^(  version:\s*".+")$',
                rf'\1\n  active_companion: "{new_name}"',
                text,
                count=1,
            )
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main() -> None:
    ap = argparse.ArgumentParser(description="Rename an installed Sakha skill directory and soul files.")
    ap.add_argument("--skills-dir", required=True, help="Runtime skills root directory (e.g. ~/.gemini/config/skills)")
    ap.add_argument("--sakha-home", default=os.path.join(os.path.expanduser("~"), ".sakha"), help="Local Sakha soul directory")
    ap.add_argument("--old-slug", default="sakha", help="Current skill folder slug")
    ap.add_argument("--new-name", help="New companion display name (e.g. 'Kavi')")
    ap.add_argument("--reset", action="store_true", help="Reset installed skill folder back to 'sakha'")
    args = ap.parse_args()

    skills_dir = os.path.abspath(os.path.expanduser(args.skills_dir))
    sakha_home = os.path.abspath(os.path.expanduser(args.sakha_home))
    old_slug = slugify(args.old_slug)

    if args.reset:
        new_slug = "sakha"
        new_name = "Sakha"
    else:
        if not args.new_name:
            ap.error("--new-name is required unless --reset is passed.")
        new_name = args.new_name.strip()
        new_slug = slugify(new_name)

    old_skill_dir = os.path.join(skills_dir, old_slug)
    new_skill_dir = os.path.join(skills_dir, new_slug)
    if not os.path.isdir(old_skill_dir):
        print(f"[ERROR] Source skill folder not found: {old_skill_dir}", file=sys.stderr)
        sys.exit(1)

    # 1. Rename installed skill folder
    if old_skill_dir != new_skill_dir:
        if os.path.exists(new_skill_dir):
            print(f"[ERROR] Target skill folder already exists: {new_skill_dir}", file=sys.stderr)
            sys.exit(1)
        shutil.move(old_skill_dir, new_skill_dir)

    # 2. Rewrite SKILL.md frontmatter & slash triggers inside the renamed folder
    skill_md = os.path.join(new_skill_dir, "SKILL.md")
    rewrite_skill_md(skill_md, old_slug, new_slug, new_name, is_reset=args.reset)

    # 3. Rename soul & evolution files if present in sakha_home
    os.makedirs(sakha_home, exist_ok=True)
    if not args.reset and old_slug != "sakha" and old_slug != new_slug:
        for suffix in (".soul.md", ".evolution.md"):
            src_f = os.path.join(sakha_home, f"{old_slug}{suffix}")
            dst_f = os.path.join(sakha_home, f"{new_slug}{suffix}")
            if os.path.isfile(src_f) and not os.path.exists(dst_f):
                shutil.move(src_f, dst_f)

    # 4. Update state.json pointer
    state_path = os.path.join(sakha_home, "state.json")
    today = datetime.date.today().isoformat()
    if args.reset:
        if os.path.isfile(state_path):
            os.remove(state_path)
    else:
        state = {
            "version": "0.10",
            "active": new_slug,
            "companion_name": new_name,
            "skill_slug": new_slug,
            "skill_dir": new_skill_dir,
            "soul_file": f"{new_slug}.soul.md",
            "evolution_file": f"{new_slug}.evolution.md",
            "user_file": "USER.md",
            "updated_at": today,
        }
        with open(state_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(state, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    print(f"[OK] Skill transformed: {old_slug} -> {new_slug} ({new_skill_dir})")


if __name__ == "__main__":
    main()
