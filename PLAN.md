# Build Plan — Skill Library Field Workshop

Claude Code: work through phases in order. Within a phase, finish each item to
the Definition of done in CLAUDE.md before starting the next. Check items off
as they complete. If a task is ambiguous, propose an approach in plan mode
before writing files.

## Phase 0 — Repo bootstrap (one session)

- [x] `mkdocs.yml` with Material theme: navigation tabs, dark/light palette
      (deep green accent), search, code copy buttons, repo link
- [x] `docs/index.md` — positioning page: who this is for, the four
      differentiators, what you'll build, honest "what this is not"
- [x] `docs/setup.md` — pre-work: Python 3.11+, git, clone instructions,
      optional agent CLI (any SKILL.md-compatible agent; workshop runs fully
      in demo mode without one)
- [x] `.github/workflows/deploy.yml` — build + publish to GitHub Pages on
      push to main
- [x] `.github/workflows/qa.yml` — PR gate: sanitize.sh, both library
      validators against all skills, `mkdocs build --strict`
- [x] Confirm both `library/tools/` validators run against all three
      bundled skills (library/ ships inside this starter)
- [x] README.md — short: what/why/link to site; not a duplicate of index.md

## Phase 1 — Concept modules (port from existing material)

Source: the six docs and deck outline in `reference/content-inventory.md`.
Use the module-writer skill for each.

- [x] `docs/modules/01-why-skills.md` — value-is-a-delta thesis, is/is-not
- [x] `docs/modules/02-anatomy.md` — structure, progressive disclosure
- [x] `docs/modules/03-writing-skills.md` — description-as-trigger, signal vs
      noise, caps-lock smell, experience-before-theory
- [x] `docs/modules/04-library-design.md` — three tiers, configs/inheritance,
      context economics
- [x] `docs/modules/05-evals-and-ablation.md` — eval-as-contract, task tests
      vs quizzes, ablation, three-bucket diagnosis
- [x] `docs/modules/06-governance-lifecycle.md` — ownership, review policy,
      official skills, create→retire, online quality signals (pattern level)

## Phase 2 — Core exercise arc (the moat: evals + ablation first)

Use the exercise-writer skill for every exercise. Each must run end-to-end
against `library/`.

- [x] ex01_dissect_a_skill — anatomy walk of incident_triage; reader predicts
      trigger behavior from the description alone
- [ ] ex02_experience_before_theory — attempt a task with no skill, log
      failures, turn the failure log into a draft SKILL.md
- [ ] ex03_fix_the_trigger — given a deliberately vague description, fix it;
      validate_skill.py as the feedback loop
- [ ] ex04_signal_vs_noise — edit a bloated skill body down; refactor
      caps-lock directives into rationale
- [ ] ex05_write_the_contract — write EVAL.yaml for a provided skill; quiz
      vs task discrimination drills
- [ ] ex06_run_ablation — skilleval.py with/without; read lift; interpret
- [ ] ex07_eval_fix_loop — three seeded failures, one per diagnosis bucket;
      reader classifies and fixes each
- [ ] Convert module "Drill it" plain-text exercise slugs (modules 01–06) into
      real links as each exercise lands (full cross-linking pass is Phase 4)

## Phase 3 — Library operations exercises

- [ ] ex08_design_the_library — tiers, org-defaults curation, config
      inheritance; context-economics worksheet
- [ ] ex09_review_a_submission — a deliberately flawed skill PR; apply the
      governance checklist; write the review verdict
- [ ] ex10_retire_a_skill — usage + lift data provided; decide
      retire/keep/consolidate; execute the retirement checklist
- [ ] Stretch page: simulate online signals — score mock trajectories with
      the quality formula, cluster findings, draft a tuner-style fix

## Phase 4 — Resources & polish

- [ ] `docs/resources/cheatsheet.md` — one-page: anatomy, description rules,
      eval rules, diagnosis table, lifecycle triggers
- [ ] `docs/resources/facilitator-guide.md` — timings, common stumbles,
      discussion prompts per exercise
- [ ] `docs/resources/review-checklist.md` — the 11-point checklist as a
      printable page
- [ ] Cross-linking pass: every module links to its exercises and vice versa
- [ ] Full read-through by content-reviewer subagent, one exercise at a time

## Phase 5 — Post-launch (do not start before 0–4 ship)

- [ ] Wire skilleval.py to one real agent CLI backend (headless invocation)
      so ex06 produces genuine lift numbers; keep --demo as fallback
- [ ] Compatibility page: same library loaded in three different agents
- [ ] i18n scaffolding (mkdocs-static-i18n); candidate languages: id, zh
- [ ] Announcement post draft (personal blog / LinkedIn)

## Session log

Append one line per working session: date — what shipped — what's next.

2026-07-15 — Phase 0 complete: MkDocs Material skeleton (index + setup), CI (Pages deploy + PR QA gate), README, .gitignore; all three gates green on all three skills. Next: Phase 1 modules 01–02 (Run B), stop at CP2.
2026-07-15 — Pinned toolchain in requirements.txt (mkdocs <2.0); workflows + docs install from it. Modules 01 (why-skills) + 02 (anatomy) written, content-reviewer APPROVE, gates green, nav wired. Next: STOP at CP2 for voice calibration, then modules 03–06.
2026-07-15 — CP2 feedback applied (honest demo labeling in 01+setup, zero-delta mechanism, heading rename; standing content rules saved to memory). Modules 03–06 written under module-writer, all content-reviewer APPROVE, gates green, nav wired. Phase 1 modules complete. Next: sanitization-auditor sweep of docs/ → reference/audit-phase1.md, then open Phase 1 PR.
2026-07-15 — Phase 1 complete. sanitization-auditor sweep saved to reference/audit-phase1.md: mechanical scan CLEAN, no blockers, two needs-review items resolved in content (NR-1: renamed --xid → --run-id in module 03; NR-2: generalized module 06 online-signals rubric to explicitly illustrative, LLM-as-judge anchored; both content-reviewer re-APPROVE). STOP condition raised — auditor suggests adding the x-prefixed experiment-ID token to banned-terms.txt; NOT actioned (contract file + STOP condition + token is ambiguous, e.g. PostgreSQL transaction IDs). Escalated to human. Also holding on whether to open the Phase 1 PR (Run B instruction ended at saving the report). Branch phase-1-modules pushed.
2026-07-15 — Phase 1 merged to main (human: declined banned-terms addition, opened+merged PR). Applied audit optional softening (org-scale phrasing → "an organization" in modules 04/06; module 06 re-APPROVE). Phase 2 started on branch phase-2-exercises: ex01_dissect_a_skill written under exercise-writer, all commands run and outputs verified, content-reviewer APPROVE, gates green, nav wired. Next: STOP at CP3 (human does ex01 as a learner), then ex02–ex07.
