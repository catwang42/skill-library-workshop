# Enterprise Skill Library — Reference Implementation

A reference layout for building an internal **skill library / skill marketplace**:
a way to capture your company's workflows as reusable, testable agent skills that
any employee's AI agent can discover and load automatically.

```
skill-library/
├── skills/                     # The library itself — one directory per skill
│   ├── incident_triage/
│   │   ├── SKILL.md            # Required: YAML frontmatter + instructions
│   │   ├── EVAL.yaml           # Required: the skill's test contract
│   │   ├── OWNERS              # Required for shared skills: who maintains it
│   │   ├── references/         # Optional: deep content, loaded on demand
│   │   └── scripts/            # Optional: deterministic helper scripts
│   ├── sql_analytics/
│   └── partner_api/
├── configs/                    # Which skills load for whom
│   ├── org-defaults.json       # Curated set loaded for everyone
│   ├── team-example.json       # A team's curated collection
│   └── user-example.json       # A personal config (inherits team config)
├── templates/
│   └── skill_template/         # Starting point for new skills
├── tools/
│   ├── validate_skill.py       # Structural validation (CI presubmit)
│   └── skilleval.py            # Eval runner with ablation (with vs. without skill)
└── docs/
    ├── GOVERNANCE.md           # Ownership tiers, review policy, official skills
    ├── WRITING_SKILLS.md       # How to write instructions models follow
    └── LIFECYCLE.md            # Create → evaluate → ship → maintain → retire
```

## Core ideas

1. **Skills are opinionated cheatsheets, not documentation.** A skill's value is
   the *delta* between the agent with the skill and without it. If the agent
   already does the task well, the skill is noise.

2. **The description is the trigger.** Only the `name` + `description` from the
   frontmatter sit in the agent's system prompt. When a user request matches,
   the agent loads the full SKILL.md. A weak description means the skill never
   fires, no matter how good the body is.

3. **Progressive disclosure keeps context cheap.** Metadata always loaded →
   SKILL.md body loaded on trigger → references/ and scripts/ loaded or executed
   only when needed.

4. **The eval is the contract.** Every skill ships with an EVAL file of realistic
   user tasks. Ablation runs (`--with-vs-without-skill`) prove the skill earns
   its context cost. The eval cases double as the skill's marketplace examples.

5. **Skills are stopgaps.** They exist to bridge model capability gaps. When the
   base model or a tool improves enough, retire the skill.

## Quick start

```bash
# Validate a skill's structure
python tools/validate_skill.py skills/incident_triage

# Run the skill's eval (dry-run demo mode)
python tools/skilleval.py run skills/incident_triage/EVAL.yaml --with-vs-without-skill

# Scaffold a new skill
cp -r templates/skill_template skills/my_new_skill
```
