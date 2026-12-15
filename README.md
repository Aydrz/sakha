<p align="center">
  <img src="brand/banner/sakha-github-banner.png" alt="Sakha: Your AI Companion Skill" width="100%" />
</p>

<h1 align="center">Sakha (सखा)</h1>

<p align="center">
  <strong>A nameable, self-evolving AI companion skill built on a living <code>SOUL.md</code> architecture: name your assistant on first run, watch it grow from real sessions, and keep all code 100% formal.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6D214F.svg" alt="MIT License" /></a>
  <a href="skills/sakha/SKILL.md"><img src="https://img.shields.io/badge/skill-v0.10-B5651D.svg" alt="Skill Version 0.10" /></a>
  <a href="brand/BRAND.md"><img src="https://img.shields.io/badge/brand_kit-included-141019.svg" alt="Brand Kit Included" /></a>
</p>

---

## Why Sakha?

Most AI coding agents either feel like stiff corporate manuals or stay static forever, forcing you to repeat your preferences in every new chat.

**Sakha** (*Sanskrit: Sakhā / सखा*, meaning *companion, trusted friend, partner in thought*) gives you a persistent coding companion that **starts blank** and **evolves with you**. The first time you invoke `/sakha`, it has no pre-baked name or personality. You name it (e.g., `Kavi`), shape its voice, and Sakha creates local files named directly after your companion (`~/.sakha/kavi.soul.md` + `kavi.evolution.md` + `USER.md`) that learn from your real corrections while keeping `<slug>.soul.md` lean (`<= 80` lines) to avoid prompt bloat or drift.

## Key Features

- **Self-Renaming Skill & Dynamic Soul Files:** On first use, Sakha asks you to name it (e.g., `Kavi`), creates `~/.sakha/kavi.soul.md` + `kavi.evolution.md`, **and automatically transforms the installed skill itself** (`<skills-dir>/sakha/` -> `<skills-dir>/kavi/`, `name: kavi`, slash trigger `/kavi`) via `scripts/transform_skill.py`. Rename anytime with `/kavi rename <new-name>` or restore with `/kavi reset`.
- **Living Evolution Loop (Inspired by `SOUL.md`):** Separates core identity (`<slug>.soul.md`), operator facts (`USER.md`), and dated lessons (`<slug>.evolution.md`). Learns passively from real user corrections, supports explicit reflection (`/sakha evolve`), and stays razor-sharp via anti-drift compaction (`/sakha compact`).
- **5 Curated Archetypes + Custom Mode:** Pick from *Playful Curious Craftsperson*, *Calm Stoic Mentor*, *Warm Lab Partner*, *Dry-Wit Senior Engineer*, *Energetic Co-Builder*, or craft your own persona from scratch.
- **Hybrid Local Storage (Privacy-First):** Lives globally in `~/.sakha/` with optional per-project overrides via `<workspace>/.sakha.local.md` (automatically added to `.gitignore`).
- **Dual-Register Discipline & Intelligent Pushback:** Alive and observant in chat, pushes back logically on weak assumptions, yet outputs **100% clean, formal, idiomatic** source code, commit messages, PRs, and documents.

---

## Quick Install

Copy `skills/sakha/` into your agent runtime's skills folder:

| Agent Runtime | Target Skills Directory |
| :--- | :--- |
| **Antigravity** | `~/.gemini/config/skills/sakha/` |
| **Claude Code** | `~/.claude/skills/sakha/` |
| **Codex / Gemini CLI / Cross-Runtime** | `~/.agents/skills/sakha/` |
| **Cursor** | `.cursor/skills/sakha/` (or global skills folder) |

```bash
git clone https://github.com/Aydrz/sakha.git
```

Copy `sakha/skills/sakha` into your runtime's skills directory, then start a chat and type `/sakha`.

---

## Built-In Commands

| Command | Action |
| :--- | :--- |
| `/sakha` | Activate your named companion soul, or run the First-Run Naming Ritual if unset. |
| `/sakha status` | Inspect active companion name, soul file path, archetype, and evolution log count. |
| `/sakha rename <name>` | Rename your companion AND automatically rename `<slug>.soul.md` & `<slug>.evolution.md` while preserving all memories. |
| `/sakha evolve` | Reflect on the current session and log durable preferences/lessons into `<slug>.evolution.md`. |
| `/sakha compact` | Distill repeated lessons into `<slug>.soul.md` (`<= 80` lines) to prevent bloat and drift. |
| `/sakha edit` | Update traits, callsign, language, or habits in place. |
| `/sakha project` | Create or edit a repo-local `.sakha.local.md` override (auto-gitignored). |
| `/sakha reset` | Clear the active local soul (with confirmation) and re-run onboarding. |

---

## Repository Layout

```text
sakha/
├── skills/sakha/
│   ├── SKILL.md                        # Core living-soul protocol & commands (v0.10)
│   └── references/
│       ├── persona-presets.md          # 5 starter persona archetypes
│       ├── profile-template.md         # Schemas for state.json, <slug>.soul.md, USER.md, evolution log
│       └── evolution-protocol.md       # Passive evolution, rename, & anti-drift compaction rules
├── brand/                              # Full SVG/PNG logo suite, tokens, & BRAND.md
├── examples/                           # First-run, dual-register, & living evolution walkthroughs
├── tests/test_sakha_lint.py            # Automated lint, schema, & privacy-leak QA
└── .github/workflows/ci.yml            # Continuous verification workflow
```

## Verification

```bash
python tests/test_sakha_lint.py
```

## License

MIT License. See [LICENSE](LICENSE) for details.
