---
name: exercise-writer
description: >-
  Writes and revises workshop exercise pages for the Skill Library Field
  Workshop. Enforces the exercise template, timing structure, completion
  criteria, and the run-everything rule. Use when creating a new exercise,
  editing an existing docs/exercises/ page, or converting module content
  into hands-on form. Don't use for concept modules (use module-writer) or
  resources pages.
---

# Exercise Writer

Produce exercise pages that a reader can complete unattended in 30–45 minutes
against the `library/` companion repo.

## Contract

Follow `reference/exercise-template.md` exactly: title with exNN, duration +
module banner, Objective (2–3 sentences, states the artifact the reader will
have at the end), Prerequisites, 3–4 timed Parts each with numbered Steps,
Completion Criteria checklist, Key Takeaways (3–5, numbered, each one
sentence + one clause of why).

## Rules that make exercises good

1. **Run everything first.** Before writing a step, execute its command in
   this repo and paste the real output (trimmed). A step you haven't run is
   speculation — the reader will hit the difference.
2. **Every Part ends with something observable** — a passing validator, a
   diff, a report, a specific output line. "Read about X" is not a Part.
3. **Teach through failure.** The strongest Parts break something on purpose
   (vague description, quiz-style eval case) and let the tooling catch it.
   Seed the broken artifact in the exercise's setup, don't ask the reader to
   imagine it.
4. **Callout boxes carry the WHY.** Use Material admonitions (`!!! note`,
   `!!! warning`) for rationale — one per Part minimum, e.g. why raw counts
   overstate, why the description is the trigger.
5. **No external accounts.** Everything runs locally; demo mode is the
   default path, a real agent CLI is always an optional stretch.
6. **Completion Criteria are verifiable** — each maps to a command the reader
   can run or an artifact they can open, never "understand X".
7. Link back to the module that covers the concept, and forward to the next
   exercise.

## Workflow

1. Read the target item in PLAN.md and the relevant module page
2. Draft the Parts outline (just headings + observable outcomes); sanity-check
   the 30–45 min budget
3. Execute every command; capture outputs
4. Write the full page from the template
5. Run `mkdocs build --strict` and `bash .claude/hooks/sanitize.sh`
6. Hand the page to the content-reviewer subagent; address findings
7. Update mkdocs.yml nav and check the PLAN.md box
