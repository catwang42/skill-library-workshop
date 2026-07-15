<div class="skl-hero" markdown>

# Skill Library Field Workshop

<p class="skl-tagline">Run your agent skills like an operator — measure the delta, gate on evidence, govern the library, retire the dead weight.</p>

[Start the workshop :octicons-arrow-right-24:](setup.md){ .md-button .md-button--primary }
[Browse the modules](modules/01-why-skills.md){ .md-button }

</div>

Most teams can write a `SKILL.md`. Very few can tell you which of their skills
is worth its context cost, which one is quietly making the agent *worse*, and
which one nobody has used in three months. This workshop is about that second
problem — the one that shows up once you have more than five skills and more
than one person editing them.

## Start here

<div class="grid cards" markdown>

-   :material-book-open-variant:{ .lg .middle } __Modules__

    ---

    Six concept modules: why skills, anatomy and progressive disclosure,
    writing for triggers, library design, evals & ablation, and governance.

    [:octicons-arrow-right-24: Read the modules](modules/01-why-skills.md)

-   :material-hammer-wrench:{ .lg .middle } __Exercises__

    ---

    Hands-on labs against a real companion library. Edit real skills, run the
    real validators, read real (or demo) eval output.

    [:octicons-arrow-right-24: Do the exercises](exercises/ex01_dissect_a_skill.md)

-   :material-toolbox:{ .lg .middle } __Resources__

    ---

    The companion library ships in the repo: three realistic skills, a
    structural validator, config tiers, and a demo eval harness.

    [:octicons-arrow-right-24: Browse `library/`](https://github.com/catwang42/skill-library-workshop/tree/main/library)

-   :material-flask:{ .lg .middle } __Setup__

    ---

    Ten minutes of pre-work: clone, create a Python environment, confirm the
    three gates run green. No external accounts required.

    [:octicons-arrow-right-24: Set up your machine](setup.md)

</div>

## The four things this workshop teaches that others don't

There is no shortage of "write your first skill" tutorials. This one starts
where those stop. Four ideas run through every module and exercise.

<div class="grid cards" markdown>

-   :material-chart-line:{ .lg .middle } __Ablation testing as a ship gate__

    ---

    A skill's value is the *delta* between the agent with it and the agent
    without it. If you can't measure that delta, you can't justify the context
    the skill consumes. You'll run skills with-vs-without and read the lift
    before anything ships.

-   :material-file-document-check:{ .lg .middle } __Eval-as-contract__

    ---

    A skill's `EVAL.yaml` is not a test you write after the fact — it's the
    contract for what the skill is *for*. You'll write task-based evals (not
    quizzes) and treat a failing eval as a spec violation, not a flaky test.

-   :material-shield-account:{ .lg .middle } __Governance tiers__

    ---

    Not every skill deserves the same trust. You'll work with a tiered model —
    experimental, team, and org-default skills — with ownership, review
    policy, and a promotion path between tiers.

-   :material-recycle:{ .lg .middle } __The retirement stage__

    ---

    Libraries rot. Usage decays and dead weight taxes every future turn. Most
    guidance stops at "create". You'll practice the full create → review →
    retire lifecycle, including the call to kill or consolidate a skill.

</div>

## Who this is for

Practitioners who already have agents in the loop and are starting to
accumulate skills faster than they can reason about them:

- **Skill authors** who want their skills to actually trigger and actually help.
- **Tech leads and platform owners** standing up a shared library for a team
  or an organization, who need review and ownership to scale past "whoever
  wrote it".
- **Anyone who has felt the pain** of a skill that looked great in a demo and
  regressed the agent in production.

You do not need a specific vendor's agent. The library and every exercise are
built on the open [Agent Skills standard](https://agentskills.io), and the
whole workshop runs in **demo mode** — no external accounts, no live agent
required. Bring one if you have it; you'll get real numbers instead of
simulated ones, but nothing is gated on it.

## What this is *not*

- **Not a "write your first SKILL.md" tutorial.** We assume you can, and spend
  our time on what happens after skill number five.
- **Not a skill directory or marketplace.** We don't rank vendors or catalog
  skills; we teach the operating discipline that keeps a library healthy.
- **Not vendor lore.** Every claim is anchored to a public source — the open
  standard, published vendor docs, or papers. Where a pattern has no public
  source, we describe it as a generic pattern, not as "how company X does it".

Ready? [Set up your machine](setup.md) and the modules and exercises unlock in
order.
