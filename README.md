<div align="center">

<p>
  <img src="brand/banner/sakha-github-banner.png" alt="Sakha: Nameable AI Companion Skill" width="100%" />
</p>

<h1>Sakha (सखा)</h1>

<p>
  <strong>A nameable, self-evolving AI companion skill built on a local <code>SOUL.md</code> architecture.</strong><br />
  Start blank, name your assistant on first run, let it rename its own installed skill folder, and keep all source code formal.
</p>

<p>
  <a href="https://github.com/Aydrz/sakha/releases/tag/v0.10"><img src="https://img.shields.io/badge/Release-v0.10-B5651D?style=flat-square&logo=github&logoColor=FFFFFF" alt="Release v0.10" /></a>
  <a href="https://github.com/Aydrz/sakha/actions/workflows/ci.yml"><img src="https://github.com/Aydrz/sakha/actions/workflows/ci.yml/badge.svg?style=flat-square" alt="Sakha Skill QA CI" /></a>
  <img src="https://img.shields.io/badge/Python-3.9%2B_Stdlib-141019?style=flat-square&logo=python&logoColor=FFFFFF" alt="Python 3.9+ Stdlib" />
  <img src="https://img.shields.io/badge/Storage-Local_~%2F.sakha-141019?style=flat-square" alt="Local Storage" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-6D214F?style=flat-square" alt="MIT License" /></a>
</p>

<p>
  <a href="https://github.com/Aydrz/sakha/releases/tag/v0.10"><img src="https://img.shields.io/badge/Download-Sakha_v0.10_Skill_ZIP-6D214F?style=for-the-badge&logo=github&logoColor=FFFFFF" alt="Download Sakha v0.10 Skill ZIP" /></a>
  &nbsp;
  <a href="https://github.com/Aydrz/sakha/releases/download/v0.10/sakha-promo.mp4"><img src="https://img.shields.io/badge/Watch-Preview_MP4_(16s)-141019?style=for-the-badge" alt="Watch Sakha Preview Video" /></a>
</p>

<p>
  <a href="#preview">Preview</a> &middot;
  <a href="#why-sakha">Why Sakha</a> &middot;
  <a href="#core-features">Features</a> &middot;
  <a href="#quick-install">Quick Install</a> &middot;
  <a href="#built-in-commands">Commands</a> &middot;
  <a href="#repository-layout">Layout</a> &middot;
  <a href="brand/BRAND.md">Brand Kit</a>
</p>

</div>

## Preview

<p align="center">
  <a href="https://github.com/Aydrz/sakha/releases/download/v0.10/sakha-promo.mp4">
    <img src="docs/media/sakha-preview.gif" alt="Sakha v0.10 16-second 1080p30 animated walkthrough covering first-run naming, multi-runtime self-rename, anti-poisoning evolution, and dual-register output" width="840" />
  </a>
</p>

<p align="center">
  <sub>16-second animated walkthrough (800x450 GIF, 0.80 MB). Click to open or download the <a href="https://github.com/Aydrz/sakha/releases/download/v0.10/sakha-promo.mp4">1080p HD MP4 with audio (1.94 MB)</a> from <a href="https://github.com/Aydrz/sakha/releases/tag/v0.10">Release v0.10</a>.</sub>
</p>

## Why Sakha

Most coding agents reset to the same stiff tone in every chat, so you repeat your working rules over and over.

**Sakha** (*Sanskrit: Sakhā / सखा*, meaning companion or trusted friend) gives you a persistent coding assistant that starts blank. On the first `/sakha` call, it has no built-in name or persona. You name it (for example, `Kavi`), pick its voice, and Sakha writes local files under `~/.sakha/` named after your companion (`kavi.soul.md`, `kavi.evolution.md`, and `USER.md`). Lessons accumulate from your real corrections while `<slug>.soul.md` stays at or below `80` lines to prevent prompt bloat and drift.

## Core features

- **Self-renaming skill and soul files:** After you choose a name (such as `Kavi`), `scripts/transform_skill.py` renames the installed skill folder (`sakha/` to `kavi/`), stamps `.sakha-managed.json` ownership metadata, updates the YAML frontmatter `name`, rewrites the slash trigger to `/kavi`, optionally syncs cleanly across multiple agent runtimes (`--also-sync-dirs`, refusing any unmanaged `TARGET_CONFLICT`), and creates `~/.sakha/kavi.soul.md` plus `kavi.evolution.md`. Rename again anytime with `/kavi rename <new-name>` or restore defaults with `/kavi reset`.
- **Living evolution loop with anti-poisoning provenance:** Separates identity (`<slug>.soul.md`), operator facts (`USER.md`), and dated lessons (`<slug>.evolution.md`). Only direct operator signals (`source: operator`) can evolve memory (scraped web pages or `tool_origin` outputs are never promoted into soul traits), and `/sakha compact` distills repeated lessons into `<= 80` lines while marking replaced lines `[superseded]`.
- **Five starter archetypes plus custom mode:** Choose *Playful Curious Craftsperson*, *Calm Stoic Mentor*, *Warm Lab Partner*, *Dry-Wit Senior Engineer*, *Energetic Co-Builder*, or define your own traits from scratch.
- **Hybrid local storage:** Global state lives in `~/.sakha/`. Optional per-repository overrides live in `<workspace>/.sakha.local.md` (added to `.gitignore` automatically).
- **Dual-register discipline:** Speaks in your chosen companion voice during chat and flags weak assumptions directly, while outputting clean, neutral, idiomatic source code, commit messages, pull requests, and formal documents.

## Quick install

Download `sakha-skill-v0.10.zip` from [Release v0.10](https://github.com/Aydrz/sakha/releases/tag/v0.10), or clone the repository and copy `skills/sakha/` into your agent runtime's skills directory:

| Agent runtime | Target skills directory |
| :--- | :--- |
| Antigravity | `~/.gemini/config/skills/sakha/` |
| Claude Code | `~/.claude/skills/sakha/` |
| Codex / Gemini CLI / Cross-runtime | `~/.agents/skills/sakha/` |
| Cursor | `.cursor/skills/sakha/` (or global skills folder) |

**Windows (PowerShell):**

```powershell
git clone https://github.com/Aydrz/sakha.git
Copy-Item "sakha\skills\sakha" "$env:USERPROFILE\.gemini\config\skills\sakha" -Recurse -Force
```

**macOS / Linux:**

```bash
git clone https://github.com/Aydrz/sakha.git
mkdir -p ~/.claude/skills && cp -r sakha/skills/sakha ~/.claude/skills/sakha
```

Start a new chat and type `/sakha` to run the First-Run Naming Ritual.

## Built-in commands

After naming your companion, replace `/sakha` with its new slash trigger (for example, `/kavi`).

| Command | Action |
| :--- | :--- |
| `/sakha` | Activate your companion soul, or run the First-Run Naming Ritual if none exists. |
| `/sakha status` | Show the active name, soul file path, archetype, and evolution log count. |
| `/sakha rename <name>` | Rename your companion, skill folder, frontmatter `name`, and soul files while preserving memory. |
| `/sakha evolve` | Reflect on the current session and append durable lessons to `<slug>.evolution.md`. |
| `/sakha compact` | Distill repeated lessons into `<slug>.soul.md` (`<= 80` lines) to prevent drift. |
| `/sakha edit` | Update traits, callsign, language, or working habits in place. |
| `/sakha project` | Create or edit a repo-local `.sakha.local.md` override (gitignored). |
| `/sakha reset` | Clear the active local soul (with confirmation) and restore the default `/sakha` skill. |

## Repository layout

```text
sakha/
├── .github/workflows/ci.yml            # Automated verification workflow
├── brand/                              # Cahaya Kawan SVG/PNG suite, banner, tokens, & BRAND.md
├── docs/media/                         # Animated preview GIF & 1080p HD MP4 walkthrough
├── examples/                           # First-run, dual-register, & living evolution walkthroughs
├── skills/sakha/
│   ├── SKILL.md                        # Core living-soul protocol & commands (v0.10)
│   ├── references/
│   │   ├── evolution-protocol.md       # Passive evolution, rename, & anti-drift compaction rules
│   │   ├── persona-presets.md          # 5 starter persona archetypes
│   │   └── profile-template.md         # Schemas for state.json, <slug>.soul.md, USER.md, evolution log
│   └── scripts/
│       └── transform_skill.py          # Atomic folder, frontmatter, and slash-trigger renamer (stdlib only)
├── tests/test_sakha_lint.py            # Automated lint, schema, & privacy-leak QA
└── LICENSE                             # MIT License
```

## Verification

Run the zero-dependency linter anytime with Python 3:

```bash
python tests/test_sakha_lint.py
```

## License

Released under the [MIT License](LICENSE).
