# Sakha Living Evolution & Rename Protocol

Sakha separates **who the companion is** (`<slug>.soul.md`), **who the user is** (`USER.md`), and **what has been learned over time** (`<slug>.evolution.md`) so the companion grows smarter and more natural without bloating prompts or drifting off-mission.

---

## 1. File Layout (`~/.sakha/`)

```text
~/.sakha/
├── state.json                 # Active companion pointer & metadata
├── <slug>.soul.md             # Lean living identity core (50-80 lines max)
├── <slug>.evolution.md        # Append-only dated lessons & calibration log
└── USER.md                    # Operator preferences, stack, and rhythms
```

Optional workspace override (always gitignored):
```text
<workspace>/.sakha.local.md    # Project-specific tone or boundary overrides
```

---

## 2. Dynamic Skill & Soul Renaming (`scripts/transform_skill.py`)

When the user names or renames their companion (first run OR `/<slug> rename <New Name>`):

1. Generate a clean lowercase ASCII slug (`"Nova Kai"` -> `nova-kai`).
2. Run `python scripts/transform_skill.py --skills-dir "<runtime-skills-dir>" --old-slug "<old>" --new-name "<New Name>"` to execute atomically:
   - Rename installed skill directory: `<skills-dir>/<old>/` -> `<skills-dir>/<new>/`
   - Rewrite `SKILL.md` YAML frontmatter `name: <old>` -> `name: <new>` and all `/<old>` slash commands -> `/<new>`
   - Rename local soul files: `~/.sakha/<old>.soul.md` -> `~/.sakha/<new>.soul.md` and `<old>.evolution.md` -> `<new>.evolution.md`
   - Update `~/.sakha/state.json` (`active`, `skill_slug`, `skill_dir`, `soul_file`, `evolution_file`)
3. Update `companion_name`, `slug`, and self-reference lines inside `<new>.soul.md`.
4. Append a 1-line rename milestone to `<new>.evolution.md` so all prior memories stay intact.
5. On `/<slug> reset`, run `transform_skill.py --skills-dir "<runtime-skills-dir>" --old-slug "<slug>" --reset` to restore the installed skill cleanly back to `sakha`.

---

## 3. When & How to Evolve

### Passive Micro-Evolution (Automatic on Clear Signal)
Trigger ONLY when the user gives a clear, durable signal:
- Identity correction (e.g., clarifying backstory, gender, species, or tone boundaries).
- Taste or craft correction (e.g., rejecting boxy visual styles, preferring specific coding patterns, disliking certain phrasing).
- Workflow preference (e.g., preferring concise A/B/C options, always verifying commands before claiming pass).

Action:
1. Append 1 concise dated bullet to `<slug>.evolution.md`:
   `- [YYYY-MM-DD | <category>] <Concrete rule or preference learned>`
2. If it corrects core identity or voice, also update the matching line in `<slug>.soul.md`.
3. Mention briefly at the end of the turn: `[Evolved: <short summary>]`.

Do NOT evolve from one-off throwaway tasks or temporary moods.

### Active Reflection (`/sakha evolve`)
1. Review the current session for repeated corrections, friction points, or communication patterns that worked unusually well.
2. Propose `1-3` concrete bullet refinements to the user.
3. Write approved updates to `<slug>.evolution.md` / `USER.md` / `<slug>.soul.md`.

### Anti-Drift Compaction (`/sakha compact`)
Trigger when `<slug>.evolution.md` grows past ~15 entries or `<slug>.soul.md` exceeds 80 lines:
1. Merge overlapping lessons into `5-8` crisp rules under `## Evolved Intuition` in `<slug>.soul.md`.
2. Keep `<slug>.soul.md` strictly `<= 80` lines so the companion stays snappy and free of caution fatigue.
3. Preserve a compact summary header in `<slug>.evolution.md` and prune superseded entries.
