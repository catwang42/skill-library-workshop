# Skill Library Field Workshop

Most teams can write a `SKILL.md`. Very few can tell you which of their skills
is worth its context cost, which one is quietly making the agent *worse*, and
which one nobody has used in three months. This workshop is about the second
problem — the one that shows up once you have more than five skills and more
than one person editing them.

You will build a small skill library, then run it like an operator: measure
each skill against the task it claims to help with, gate shipping on evidence,
govern who can change what, and retire the skills that stop earning their keep.

## Who this is for

Practitioners who already have agents in the loop and are starting to
accumulate skills faster than they can reason about them:

- **Skill authors** who want their skills to actually trigger and actually help.
- **Tech leads and platform owners** standing up a shared library for a team
  or an org, who need review and ownership to scale past "whoever wrote it".
- **Anyone who has felt the pain** of a skill that looked great in a demo and
  regressed the agent in production.

You do not need a specific vendor's agent. The library and every exercise are
built on the open [Agent Skills standard](https://agentskills.io), and the
whole workshop runs in **demo mode** — no external accounts, no live agent
required. Bring one if you have it; you will get real numbers instead of
simulated ones, but nothing is gated on it.

## The four things this workshop teaches that others don't

There is no shortage of "write your first skill" tutorials. This one starts
where those stop. Four ideas run through every module and exercise:

1. **Ablation testing as a ship gate.** A skill's value is the *delta* between
   the agent with it and the agent without it. If you can't measure that
   delta, you can't justify the context the skill consumes. You'll run skills
   with-vs-without and read the lift before anything is allowed to ship.
2. **Eval-as-contract.** A skill's `EVAL.yaml` is not a test you write after
   the fact — it's the contract that says what the skill is *for*. You'll
   learn to write task-based evals (not quizzes), and to treat a failing eval
   as a spec violation, not a flaky test.
3. **Governance tiers.** Not every skill deserves the same trust. You'll work
   with a tiered model — experimental, team, and org-default skills — with
   ownership, review policy, and a promotion path between tiers.
4. **The retirement stage.** Libraries rot. Skills accumulate, usage decays,
   and dead weight taxes every future agent turn. Most guidance stops at
   "create". You'll practice the create → review → retire lifecycle end to
   end, including the call to kill or consolidate a skill.

## What you'll build

A companion library ships in this repo under `library/`. It contains three
realistic skills, two validators, config tiers, and a demo eval harness:

- **Three skills** — `incident_triage`, `sql_analytics`, and `partner_api` —
  each with a `SKILL.md`, an `EVAL.yaml` contract, and an `OWNERS` file.
- **`validate_skill.py`** — a structural presubmit: frontmatter, description
  triggers, eval shape, referenced-file existence.
- **`skilleval.py`** — a reference eval harness that runs a skill's cases
  with-vs-without the skill and reports the lift.
- **Config tiers** — `org-defaults`, team, and user configs that show how
  skills are curated and inherited.

Every exercise is executable start-to-finish against this library. You edit
real skills, run the real validators, and read real (or demo) eval output.

## What this is *not*

- **Not a "write your first SKILL.md" tutorial.** We assume you can, and spend
  our time on what happens after skill number five.
- **Not a skill directory or marketplace.** We don't rank vendors or catalog
  skills; we teach the operating discipline that keeps a library healthy.
- **Not vendor lore.** Every claim is anchored to a public source — the open
  standard, published vendor docs, or papers. Where a pattern has no public
  source, we describe it as a generic pattern, not as "how company X does it".

## How to start

Head to [Setup](setup.md) for the ten-minute pre-work: clone the repo, create
a Python environment, and confirm the three gates (sanitize, validate, eval)
run green on your machine. After that, the modules and exercises unlock in
order.
