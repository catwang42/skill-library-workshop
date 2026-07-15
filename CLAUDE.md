# Skill Library Field Workshop — Project Memory

## What this project is

A public, vendor-neutral, hands-on field workshop teaching teams how to
**build, evaluate, govern, and retire an internal agent skill library**.
MkDocs Material site on GitHub Pages + a companion working repo (`library/`).
Format reference: numbered exercises with Objective → timed Parts →
Completion Criteria → Key Takeaways.

Positioning: NOT another "write your first SKILL.md" tutorial and NOT a skill
directory. The differentiators are (1) ablation testing as a ship gate,
(2) eval-as-contract, (3) governance tiers, (4) the retirement stage.
Every piece of content should reinforce at least one of these.

## Non-negotiable guardrails (IP / sanitization)

This is a personal project by an employee of a large tech company. It must
contain ZERO internal references. Hard rules:

- Never mention internal tool names, codenames, internal URL or path
  patterns, employer names, or usernames. The concrete banned patterns live
  in `reference/banned-terms.txt` (extend it as new ones surface) and are
  enforced by `.claude/hooks/sanitize.sh`.
- Anchor all factual claims to PUBLIC sources only: the agentskills.io open
  standard, public vendor docs, published papers. If a concept has no public
  source, describe it as a generic pattern, never as "how company X does it".
- When unsure whether something is public knowledge, flag it in the PR
  description under a "⚠ needs-review" heading instead of publishing it.

## Autonomy protocol

Work autonomously through PLAN.md per AUTORUN.md: self-review every
deliverable with the content-reviewer subagent, stop ONLY at the four
checkpoints or a STOP condition, and commit locally after each deliverable.

Push feature branches and open a PR; never push to `main` directly. Merging
is always the human's action.

## Repo layout

```
docs/              MkDocs content (modules/, exercises/, resources/)
library/           companion skill library (skills/, configs/, tools/, templates/)
mkdocs.yml         Material theme config
.github/workflows/ deploy.yml (Pages) + qa.yml (sanitize + validators + build)
reference/         templates and checklists used by skills/agents (not published)
```

## Commands

```bash
pip install mkdocs-material            # first time
mkdocs serve                           # live preview at localhost:8000
mkdocs build --strict                  # must pass before any commit (broken links fail)
python library/tools/validate_skill.py library/skills/<name>   # skill structure check
python library/tools/skilleval.py run library/skills/<name>/EVAL.yaml --with-vs-without-skill --demo
bash .claude/hooks/sanitize.sh         # banned-terms scan (also runs as a hook)
```

## Conventions

- Voice: practitioner-to-practitioner, direct, opinionated. Explain the WHY
  behind every rule (the workshop teaches this principle; the site must model it).
- Exercises follow `reference/exercise-template.md` exactly — use the
  `exercise-writer` skill for any exercise work.
- Concept modules follow the `module-writer` skill.
- Prose over bullet walls. Code blocks always have language specifiers.
- Every exercise must be executable start-to-finish against `library/` with
  no external accounts required (demo mode acceptable, real agent optional).
- File naming: exercises `docs/exercises/exNN_snake_case.md`; modules
  `docs/modules/NN-kebab-case.md`.
- Commits: imperative, one logical change; run `mkdocs build --strict` +
  `sanitize.sh` before committing (hooks enforce, but don't rely on them).

## Definition of done (any content page)

1. `mkdocs build --strict` passes
2. `sanitize.sh` passes
3. Exercise pages: every command was actually run in this repo and works
4. content-reviewer subagent verdict is APPROVE
5. Reinforces at least one of the four differentiators

## What NOT to do

- Don't add content that duplicates saturated topics (skills-101, directory
  listings, marketplace comparisons) except as brief framing with links out.
- Don't invent statistics or quote numbers without a public citation.
- Don't scaffold multiple exercises in one pass; finish one to Definition of
  done before starting the next.
- Don't edit `reference/` templates casually — they are contracts; changing
  them means updating all existing content to match.
