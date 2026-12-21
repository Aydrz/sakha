#!/usr/bin/env python3
"""Transform an installed Sakha skill folder and soul files to match the companion's chosen name.

Features:
  - Atomic rename of primary skill directory, YAML frontmatter name, and slash triggers
  - Ownership stamp (.sakha-managed.json) to prevent clobbering unrelated/unmanaged skills
  - Optional multi-runtime sync (--also-sync-dirs) with conflict refusal (TARGET_CONFLICT)
  - Optional machine-readable --json output for agent automation

Usage:
  python transform_skill.py --skills-dir ~/.gemini/config/skills --old-slug sakha --new-name "Kavi"
  python transform_skill.py --skills-dir ~/.gemini/config/skills --old-slug kavi --also-sync-dirs "~/.claude/skills,~/.agents/skills" --new-name "Tara" --json
  python transform_skill.py --skills-dir ~/.gemini/config/skills --old-slug kavi --reset
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys

STAMP_FILE = ".sakha-managed.json"


def slugify(name: str) -> str:
    s = name.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if not s:
        raise ValueError("Companion name must contain at least one letter or digit.")
    return s


def is_sakha_managed(folder: str) -> bool:
    if os.path.isfile(os.path.join(folder, STAMP_FILE)):
        return True
    skill_md = os.path.join(folder, "SKILL.md")
    if os.path.isfile(skill_md):
        try:
            head = open(skill_md, encoding="utf-8").read(1200)
            if "Living Companion Soul Skill" in head or "Sakha v0.10" in head:
                return True
        except OSError:
            return False
    return False


def write_managed_stamp(folder: str, slug: str, name: str) -> None:
    stamp = {
        "managed_by": "sakha",
        "version": "0.10",
        "skill_slug": slug,
        "companion_name": name,
        "updated_at": datetime.date.today().isoformat(),
    }
    with open(os.path.join(folder, STAMP_FILE), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(stamp, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def rewrite_skill_md(path: str, old_slug: str, new_slug: str, new_name: str, is_reset: bool) -> None:
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"(?m)^name:\s*\S+\s*$", f"name: {new_slug}", text, count=1)
    text = re.sub(rf"/{re.escape(old_slug)}\b", f"/{new_slug}", text)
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


def emit(payload: dict, as_json: bool, exit_code: int = 0) -> None:
    if as_json:
        stream = sys.stdout if exit_code == 0 else sys.stderr
        print(json.dumps(payload, indent=2, ensure_ascii=False), file=stream)
    else:
        if exit_code == 0:
            print(f"[OK] {payload['message']}")
        else:
            print(f"[ERROR] {payload['message']}", file=sys.stderr)
    sys.exit(exit_code)


def main() -> None:
    ap = argparse.ArgumentParser(description="Rename an installed Sakha skill directory and soul files.")
    ap.add_argument("--skills-dir", required=True, help="Primary runtime skills root directory (e.g. ~/.gemini/config/skills)")
    ap.add_argument("--sakha-home", default=os.path.join(os.path.expanduser("~"), ".sakha"), help="Local Sakha soul directory")
    ap.add_argument("--old-slug", default="sakha", help="Current skill folder slug")
    ap.add_argument("--new-name", help="New companion display name (e.g. 'Kavi')")
    ap.add_argument("--also-sync-dirs", default="", help="Optional comma-separated extra runtime skills dirs to sync safely")
    ap.add_argument("--reset", action="store_true", help="Reset installed skill folder back to 'sakha'")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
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
        emit(
            {"ok": False, "code": "SOURCE_NOT_FOUND", "message": f"Source skill folder not found: {old_skill_dir}"},
            args.json,
            1,
        )

    # Conflict check on primary target before any mutation
    if old_skill_dir != new_skill_dir and os.path.exists(new_skill_dir):
        emit(
            {
                "ok": False,
                "code": "TARGET_CONFLICT",
                "message": f"Target skill folder already exists and was not overwritten: {new_skill_dir}",
                "conflicts": [{"path": new_skill_dir, "reason": "target already exists"}],
            },
            args.json,
            1,
        )

    # Pre-validate extra sync dirs so we never half-apply when an unmanaged foreign skill sits at the target path
    extra_dirs = [
        os.path.abspath(os.path.expanduser(d.strip()))
        for d in args.also_sync_dirs.split(",")
        if d.strip()
    ]
    extra_dirs = [d for d in extra_dirs if os.path.normcase(d) != os.path.normcase(skills_dir)]
    conflicts = []
    for ed in extra_dirs:
        cand = os.path.join(ed, new_slug)
        if os.path.exists(cand) and not is_sakha_managed(cand):
            conflicts.append({"path": cand, "reason": "exists and is not Sakha-managed"})
    if conflicts:
        emit(
            {
                "ok": False,
                "code": "TARGET_CONFLICT",
                "message": f"Refusing multi-runtime sync: {len(conflicts)} unmanaged target conflict(s) found; nothing was modified.",
                "conflicts": conflicts,
            },
            args.json,
            1,
        )

    # 1. Rename primary installed skill folder
    if old_skill_dir != new_skill_dir:
        shutil.move(old_skill_dir, new_skill_dir)

    # 2. Rewrite SKILL.md frontmatter & slash triggers inside the renamed folder + write ownership stamp
    skill_md = os.path.join(new_skill_dir, "SKILL.md")
    rewrite_skill_md(skill_md, old_slug, new_slug, new_name, is_reset=args.reset)
    if args.reset:
        stamp_p = os.path.join(new_skill_dir, STAMP_FILE)
        if os.path.isfile(stamp_p):
            os.remove(stamp_p)
    else:
        write_managed_stamp(new_skill_dir, new_slug, new_name)

    # 3. Mirror safely into any requested extra runtime directories
    synced_dirs = [new_skill_dir]
    for ed in extra_dirs:
        os.makedirs(ed, exist_ok=True)
        old_ed = os.path.join(ed, old_slug)
        new_ed = os.path.join(ed, new_slug)
        if old_ed != new_ed and os.path.isdir(old_ed) and is_sakha_managed(old_ed):
            shutil.rmtree(old_ed)
        if os.path.isdir(new_ed) and is_sakha_managed(new_ed):
            shutil.rmtree(new_ed)
        shutil.copytree(new_skill_dir, new_ed)
        synced_dirs.append(new_ed)

    # 4. Rename soul & evolution files if present in sakha_home
    os.makedirs(sakha_home, exist_ok=True)
    if not args.reset and old_slug != "sakha" and old_slug != new_slug:
        for suffix in (".soul.md", ".evolution.md"):
            src_f = os.path.join(sakha_home, f"{old_slug}{suffix}")
            dst_f = os.path.join(sakha_home, f"{new_slug}{suffix}")
            if os.path.isfile(src_f) and not os.path.exists(dst_f):
                shutil.move(src_f, dst_f)

    # 5. Update state.json pointer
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
            "synced_dirs": synced_dirs,
            "soul_file": f"{new_slug}.soul.md",
            "evolution_file": f"{new_slug}.evolution.md",
            "user_file": "USER.md",
            "updated_at": today,
        }
        with open(state_path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(state, fh, indent=2, ensure_ascii=False)
            fh.write("\n")

    emit(
        {
            "ok": True,
            "old_slug": old_slug,
            "new_slug": new_slug,
            "companion_name": new_name,
            "skill_dir": new_skill_dir,
            "synced_dirs": synced_dirs,
            "message": f"Skill transformed: {old_slug} -> {new_slug} ({new_skill_dir})",
        },
        args.json,
        0,
    )


if __name__ == "__main__":
    main()
