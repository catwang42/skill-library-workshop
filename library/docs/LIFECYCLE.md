# Skill Lifecycle: Create → Evaluate → Ship → Maintain → Retire

Skills are **stopgaps, written to be deleted when models improve**. The
lifecycle below keeps the library healthy: skills enter only when they prove
lift, and leave when they stop earning their context cost.

## 0. Should this be a skill at all?

Before writing one:

- **Check what exists.** Search the marketplace; ask users what they've built.
  Prefer extending an existing skill — fewer skills improves discovery.
- **Consider fixing the tool instead.** If the failure comes from a tool's bad
  output or error messages, a software fix is deterministic and saves agent
  context for real work.
- **Confirm the gap.** Only write a skill when the agent fails the task even
  after seeing the relevant docs.

Create a skill when: the agent fails reliably without one, the workflow recurs,
and consistency matters. Don't create one for one-offs, things the agent
already does well, or workflows that change weekly.

## 1. Create

1. **Understand** — collect real user prompts (1–3 for narrow skills, 5–15 for
   broad ones); define success criteria; decide the tier (personal/team/shared).
2. **Experience before theory** — do the task yourself, without a skill, and
   record the failures, wrong turns, and missing knowledge. Those gotchas ARE
   the skill. Speculation produces noise; experience produces signal.
3. **Draft** — copy `templates/skill_template/`. Write the description first
   (it decides whether the skill ever triggers), then turn your observations
   into instructions. Bundle a script only for operations where variation is a
   bug.

## 2. Evaluate

The eval is the contract. Write EVAL.yaml with **task tests, not knowledge
quizzes** — the prompt must require the agent to *do* something, not recite the
SKILL.md. Then run ablation:

```bash
python tools/skilleval.py run skills/{name}/EVAL.yaml --with-vs-without-skill --runs=3
```

Diagnose every failure into one of three buckets:

| Symptom | Diagnosis | Fix |
|---|---|---|
| Agent never reads the skill | Description doesn't trigger | Fix the description |
| Agent reads it, does the wrong thing | Body unclear or wrong | Fix the body |
| Agent does the right thing, eval fails | Eval too narrow | Fix the eval |

Iterate (expect 2–4 rounds). Each iteration needs a hypothesis: "case X fails
because Y, so I'm changing Z." Stop when lift is meaningful, output quality
satisfies you, and the last two iterations didn't move anything.

## 3. Ship

- Final ablation with `--runs=5` for statistical confidence
- If modifying an existing skill: baseline comparison against the current version
- OWNERS file (team + shared tiers only)
- Change description includes the `EVAL_REPORT=<url>` tag (enforced in CI)
- Create the skill's issue-tracker component and link it from SKILL.md

## 4. Maintain

- **Watch your metrics.** The marketplace page shows usage trends, trajectory
  counts, and top users. Treat the agent's performance with your product as
  part of the product.
- **Online quality signals.** Production trajectories are auto-judged on three
  dimensions — instruction adherence, execution success, applicability — each
  graded SUCCESS / PARTIAL / FAILURE. Aggregate skill score:
  `100 × (SUCCESS + 0.5×PARTIAL) / total`.
- **Automated tuning.** Judge findings are clustered by root cause into ranked
  issues; a tuner bot can propose fixes as ordinary change requests. Review
  them like community contributions.
- **Keep SKILL.md in sync** with the underlying CLI/tool. New flag → update the
  usage examples in the same change.
- **Engage users.** Contact top users, analyze forks for unmet needs, announce
  improvements.

## 5. Retire

Retire a skill when any of these hold:

- **The model caught up.** Ablation lift has dropped to ~zero on a current
  model — the skill is now pure context cost. Re-run ablation on every major
  model upgrade to check.
- **The tool fixed it.** The workaround the skill encoded was fixed at the
  source.
- **Usage died.** Trajectory counts near zero for a quarter and no owner
  advocating for it.
- **It was consolidated.** A canonical skill absorbed its capabilities (add
  eval cases proving coverage before deleting).

Retirement process: mark deprecated in the description ("Deprecated: use X"),
remove from default configs, wait one release cycle for stragglers, delete.
The eval file can outlive the skill — keep it as a regression test proving the
base model still handles the task.
