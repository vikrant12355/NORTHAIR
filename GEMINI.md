# GRAVITAS — Default Engineering Rules for NorthAir Intelligence

For all engineering, data science, refactoring, debugging, and deployment tasks in this repository, **GRAVITAS** is the mandatory default workflow. Load and follow `.agents/skills/gravitas/SKILL.md` as the primary engineering discipline.

**Core Rule:** Report what actually happened, not what you intended. Never claim a feature, test, installation, or build succeeded unless you actually ran it after your final edit and observed the output.

---

## The Six Engineering Invariants

1. **Ground before mutating.** Inspect relevant target files, imports, callers, and related tests before making any edits. Never act on assumed file state.
2. **Stay in declared scope.** Make only necessary changes within the task's scope; preserve existing functionality, comments, and unrelated code.
3. **Completion needs evidence.** Every acceptance criterion requires a fresh PASS from an executable check run *after* the final modification. Stale results and self-review do not count.
4. **Never exact-retry a failure.** Investigate failures rather than hiding them or repeating identical failed commands. Change diagnosis, context, or strategy before retrying.
5. **Satisfy the contract.** Track requirements and acceptance criteria explicitly and verify each one before reporting completion.
6. **Say what you can't verify.** Mark uncertain, skipped, or unverifiable claims explicitly and report remaining limitations.

---

## Standard Engineering Loop

For every engineering task:
1. **Reconnaissance:** Inspect relevant files, existing architecture, and dependencies before editing.
2. **Plan & Contract:** Establish a clear implementation plan scaled to task risk (`direct`, `compact`, `deep`, or `replan`) and track acceptance criteria.
3. **Scoped Execution:** Make only necessary changes while preserving existing functionality and data integrity (never modify raw datasets or fabricate measurements).
4. **Verification & Re-run:** Run relevant tests, builds, linting, and type checks; re-run verification after the final edit:
   - **Python / Data Science:** `C:\Users\vikra\AppData\Local\Programs\Python\Python312\python.exe -m pytest tests -q`
   - **Backend Tests:** `npm --prefix backend test`
   - **Backend Build / Type Check:** `npm --prefix backend run build`
   - **Frontend Build / Type Check:** `npm --prefix frontend run build`
5. **Evidence-Based Reporting:** Report actual observed command outputs, modified files, rationale, and any remaining limitations.

---

## High-Stakes Workflow (Security, Auth, Databases, Migrations, Production, Destructive Changes)

For high-risk operations involving **security, authentication, databases, schema/data migrations, production configuration (`vercel.json`, `.env`), or destructive changes (deletions, force-pushes, dropping tables/files)**:
1. Classify the task as **High-Stakes (Tier 2)** and state what will change, why it is hard to reverse, and what could break.
2. Present a numbered plan with an adversarial critique of failure modes.
3. Run available dry-run, schema validation, type-check, or read-only checks first.
4. **Stop and wait for explicit user confirmation** before executing the irreversible step.
5. Execute step-by-step, verifying after each step, and halt immediately on any failure.
