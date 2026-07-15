# AUTORUN — Autonomous Build Protocol

This project runs on a checkpoint model: Claude Code works through PLAN.md
autonomously and stops ONLY at the four checkpoints below (or on a STOP
condition). The human approves at checkpoints; everything between is
unattended.

## The four checkpoints (total human time ≈ 1–2 hours across the project)

| # | When | Human does (~15 min) |
|---|------|----------------------|
| CP1 | Before Phase 0 executes | Approve the Phase 0 plan (nav structure, workflows) |
| CP2 | After modules 01–02 | Read both pages in the browser; voice calibration — give tone feedback once, it propagates |
| CP3 | After ex01 | Do the exercise yourself start-to-finish; this calibrates all later exercises |
| CP4 | Everything built, before publishing | Read the final audit report; decide on going public (see EXECUTION.md publishing gate) |

Between CP2→CP3 and CP3→CP4, Claude Code runs whole phases without asking.

## STOP conditions (pause and ask the human, never push through)

- content-reviewer rejects the same deliverable twice
- A sanitize finding that isn't mechanically fixable (judgment call needed)
- A claim that needs a public citation and none can be found
- A new term that looks like it belongs in reference/banned-terms.txt
- Any temptation to weaken a template, a hook, or `--strict`

On STOP: write the situation and options into PLAN.md's session log, then ask.

## Autonomous loop (applies to every deliverable)

1. Draft with the matching skill (module-writer / exercise-writer)
2. Run the content-reviewer subagent → fix blockers → repeat until APPROVE
3. `bash .claude/hooks/sanitize.sh` and `mkdocs build --strict` both pass
4. `git add -A && git commit` with an imperative message (commit locally —
   pushing is always the human's action)
5. Check the PLAN.md box, append one session-log line, move to next item

## Master prompts

### Run A — Phase 0 (ends at CP1 then executes)

> Read CLAUDE.md, PLAN.md, and AUTORUN.md. Enter plan mode and propose the
> full Phase 0 implementation. After I approve, execute Phase 0 end-to-end
> under the autonomous loop, then stop and summarize.

### Run B — All modules (CP2 embedded)

> Execute Phase 1 under the autonomous loop. Build modules 01 and 02, then
> STOP for checkpoint CP2 and tell me exactly what to look at. After my
> feedback, apply it, then complete modules 03–06 without stopping. Finish
> by running the sanitization-auditor across docs/ and saving its report to
> reference/audit-phase1.md.

### Run C — Exercise arc (CP3 embedded)

> Execute Phase 2 under the autonomous loop. Build ex01, then STOP for
> checkpoint CP3. After my feedback, apply it, then complete ex02–ex07
> without stopping. Remember the run-everything rule: execute every command
> and paste real output.

### Run D — Operations + resources

> Execute Phases 3 and 4 under the autonomous loop, no stops except STOP
> conditions. Finish with: full-site content-reviewer pass (one page per
> invocation), a /code-review of everything uncommitted-to-main, and a final
> sanitization-auditor report saved to reference/audit-final.md. Then stop
> for CP4.

## Reducing permission prompts

- `.claude/settings.json` pre-approves the build/test/commit commands, so
  most actions won't prompt.
- In a session, press Shift+Tab to switch the permission mode to accept
  edits, so file writes don't prompt either.
- Pushing feature branches and `gh pr create` are pre-approved; pushing to
  `main` is blocked by a branch ruleset. Merging the PR stays a human act.

## Optional: fully headless runs

Each Run prompt also works non-interactively:

```bash
claude -p "<paste Run B prompt>" --permission-mode acceptEdits
```

Check `claude --help` for the exact permission-mode flag values on your
version. Headless is best for Runs B–D after CP2/CP3 feedback is already
applied; keep CP reviews interactive.
