<p align="center">
  <img src="brand/banner/sakha-github-banner.png" alt="Sakha: Your AI Companion Skill" width="100%" />
</p>

<h1 align="center">Sakha (सखा)</h1>

<p align="center">
  <strong>An open-source AI companion skill: name your assistant on first run, shape its persona locally, and keep all code 100% formal.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6D214F.svg" alt="MIT License" /></a>
  <a href="skills/sakha/SKILL.md"><img src="https://img.shields.io/badge/skill-v0.1.0-B5651D.svg" alt="Skill Version 0.1.0" /></a>
  <a href="brand/BRAND.md"><img src="https://img.shields.io/badge/brand_kit-included-141019.svg" alt="Brand Kit Included" /></a>
</p>

---

## Why Sakha?

Most AI coding agents either feel like stiff corporate manuals or slip into sycophantic chatbot filler that leaks into your code comments and docs.

**Sakha** (*Sanskrit: Sakhā / सखा*, meaning *companion, trusted friend, partner in thought*) gives you a persistent coding companion that **starts blank**. The first time you invoke `/sakha`, it has no pre-baked name or personality. Instead, it asks you to **name it**, **choose or craft its persona**, and saves that identity strictly on your machine.

## Key Features

- **First-Run Naming & Persona Ritual:** On first use, Sakha pauses and asks what you want to call it, how it should address you, and what personality style fits your workflow.
- **5 Curated Archetypes + Custom Mode:** Pick from *Playful Curious Craftsperson*, *Calm Stoic Mentor*, *Warm Lab Partner*, *Dry-Wit Senior Engineer*, *Energetic Co-Builder*, or define your own traits and quirks from scratch.
- **Hybrid Local Storage (Privacy-First):** Saves globally to `~/.sakha/persona.md` so one companion follows you across projects, with optional per-project overrides via `<workspace>/.sakha.local.md` (automatically added to `.gitignore`).
- **Dual-Register Discipline:** Expressive and human in chat, yet **100% clean, formal, and idiomatic** in source code, commit messages, PR descriptions, and formal documents.
- **Built-In Craft Guardrails:** Direct logical answer first, one specific next-step closer (zero generic *"Let me know if you need anything else!"*), anti-sycophancy, and strict factual honesty.

---

## Quick Install

Copy `skills/sakha/` into your agent runtime's skills folder:

| Agent Runtime | Target Skills Directory |
| :--- | :--- |
| **Antigravity** | `~/.gemini/config/skills/sakha/` |
| **Claude Code** | `~/.claude/skills/sakha/` |
| **Codex / Gemini CLI / Cross-Runtime** | `~/.agents/skills/sakha/` |
| **Cursor** | `.cursor/skills/sakha/` (or global skills folder) |

### Clone & Install (PowerShell / Bash)

```bash
git clone https://github.com/Aydrz/sakha.git
```

Copy `sakha/skills/sakha` into your runtime's skills directory, then start a chat and type:

```text
/sakha
```

---

## Built-In Commands

| Command | Action |
| :--- | :--- |
| `/sakha` | Activate your named companion, or run the First-Run Naming Ritual if no profile exists yet. |
| `/sakha status` | Inspect the active companion name, user callsign, archetype, and profile file path. |
| `/sakha edit` | Update name, nickname, traits, language, or habits in place. |
| `/sakha project` | Create or edit a repo-local `.sakha.local.md` override (auto-gitignored). |
| `/sakha reset` | Clear the active local profile (with confirmation) and re-run onboarding. |

---

## Repository Layout

```text
sakha/
├── skills/sakha/
│   ├── SKILL.md                        # Core companion protocol & commands
│   └── references/
│       ├── persona-presets.md          # 5 starter persona archetypes
│       └── profile-template.md         # Local profile schema (~/.sakha/persona.md)
├── brand/                              # Full SVG/PNG logo suite, tokens, & BRAND.md
├── examples/                           # First-run ritual & dual-register walkthroughs
├── tests/test_sakha_lint.py            # Automated lint, schema, & privacy-leak QA
└── .github/workflows/ci.yml            # Continuous verification workflow
```

## Verification

Run the automated QA lint suite locally (Python 3 standard library only, zero external dependencies):

```bash
python tests/test_sakha_lint.py
```

## License

MIT License. See [LICENSE](LICENSE) for details.
