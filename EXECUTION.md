# EXECUTION — From zero to a finished workshop site

One zip. Four checkpoints. Claude Code does the rest.

## Day 1 — Setup (~30 min, once)

Prerequisites: git, Python 3.11+, Node 18+.

```bash
# 1. Claude Code
npm install -g @anthropic-ai/claude-code
claude --version

# 2. This zip becomes the repo
unzip skill-library-workshop-starter.zip
cd skill-library-workshop-starter
git init && git add -A && git commit -m "Bootstrap: starter kit"

# 3. Python env + deps
python3 -m venv .venv && source .venv/bin/activate
pip install mkdocs-material pyyaml
printf ".venv/\nsite/\n" >> .gitignore

# 4. Verify the three gates work
chmod +x .claude/hooks/sanitize.sh library/skills/incident_triage/scripts/*.sh
bash .claude/hooks/sanitize.sh                                   # → CLEAN
python3 library/tools/validate_skill.py library/skills/incident_triage  # → PASS
python3 library/tools/skilleval.py run \
  library/skills/incident_triage/EVAL.yaml --with-vs-without-skill --demo # → lift report
```

All three pass → commit → setup is done. (Create a GitHub repo and add it as
a remote whenever you like — keep it PRIVATE until the publishing gate.)

## The build — four runs, four checkpoints

Open Claude Code in the repo (`claude`) and paste the Run prompts from
AUTORUN.md in order. Your involvement:

| Run | Claude builds (unattended) | You do |
|-----|---------------------------|--------|
| A | Site skeleton, CI workflows, index/setup pages | CP1: approve its plan before it writes (5–10 min) |
| B | All six concept modules + phase audit | CP2: read modules 01–02, give voice feedback once (15 min) |
| C | Exercises ex01–ex07 (the core arc) | CP3: do ex01 yourself as a learner (30 min) |
| D | ex08–ex10, resources, final audits | CP4: read audit-final.md, decide on publishing (15 min) |

Everything else — drafting, self-review via the content-reviewer and
sanitization-auditor subagents, fixing blockers, building, committing — is
autonomous. Local preview anytime: `mkdocs serve` → http://127.0.0.1:8000.

Elapsed calendar time depends only on how fast you clear checkpoints; the
unattended runs are hours, not weeks.

## The publishing gate (CP4) — the only approval that exists

Building and keeping this private requires nothing from anyone. The single
decision point is making it public, because the source notes originated as
internal work documents and employer agreements typically cover side
projects in your own domain. Before flipping the repo public:

1. Skim reference/audit-final.md — the sanitization evidence
2. Have the (usually lightweight) personal-project conversation your
   employer's policy describes; the private repo + audit reports are your
   exhibit
3. On a green light: make the repo public → the deploy workflow publishes
   to GitHub Pages on the next push → verify the live URL → announce

If the answer is "route it through official channels instead", nothing is
lost — the content ports over as-is.

## If something goes wrong mid-run

- Claude stopped and asked → that's a STOP condition working; answer and resume
- Wrong direction → press Esc twice to rewind to the last checkpoint state
- A hook blocker you don't understand → run `bash .claude/hooks/sanitize.sh`
  yourself and read the file:line hits
- Lost the thread entirely → `/clear`, then: "Read CLAUDE.md, PLAN.md,
  AUTORUN.md; continue from the next unchecked PLAN.md item."
