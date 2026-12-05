# NorthAir Intelligence — Agent Engineering Guide (GRAVITAS)

**GRAVITAS** (`.agents/skills/gravitas/SKILL.md`) is the default engineering reliability workflow for this repository.

## Mandatory Discipline

- **Ground before mutating:** Inspect relevant files, existing architecture, and dependencies before editing.
- **Plan & track:** Establish an implementation plan and track requirements and acceptance criteria.
- **Minimal, safe changes:** Make only necessary changes; preserve existing functionality and raw data integrity.
- **Verify with fresh evidence:** Run relevant tests, builds, linting, and type checks, and re-run after the final edit:
  - Python tests: `C:\Users\vikra\AppData\Local\Programs\Python\Python312\python.exe -m pytest tests -q`
  - Backend tests: `npm --prefix backend test`
  - Backend build: `npm --prefix backend run build`
  - Frontend build: `npm --prefix frontend run build`
- **Investigate failures:** Never hide or exact-retry failures; diagnose root causes.
- **Report honestly:** Report actual observed evidence and remaining limitations.
- **High-stakes checkpointing:** For security, authentication, databases, migrations, production config, or destructive operations, present the plan, critique risks, run dry-runs/checks, and wait for explicit user approval before mutating.

See `GEMINI.md` and `.agents/skills/gravitas/SKILL.md` for full details.
