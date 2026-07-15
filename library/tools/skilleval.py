#!/usr/bin/env python3
"""skilleval — run a skill's EVAL.yaml with ablation (with vs. without skill).

This is a reference implementation showing the SHAPE of an eval harness:
  1. Load the eval suite and (optionally) the co-located SKILL.md
  2. For each case: run setup -> execute the agent -> judge -> cleanup
  3. In ablation mode, run every case twice: skill loaded vs. not loaded
  4. Report per-case verdicts and the aggregate lift

Wire `run_agent()` to your agent runtime and `judge()` to an LLM judge.
In --demo mode it simulates results so the workshop can show the workflow
and report format end-to-end without live infrastructure.

Usage:
  skilleval.py run skills/incident_triage/EVAL.yaml --with-vs-without-skill --runs=3 --demo
"""
import argparse
import hashlib
import pathlib
import subprocess
import sys

try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")


# --------------------------------------------------------------------------
# Integration points — replace these two functions for a real deployment.
# --------------------------------------------------------------------------

def run_agent(prompt: str, skill_md: str | None, demo: bool) -> str:
    """Execute the agent on `prompt`, with `skill_md` injected if provided."""
    if demo:
        return f"[demo trajectory for: {prompt[:60]}...]"
    raise NotImplementedError("wire this to your agent runtime / SDK")


def judge(case: dict, trajectory: str, skill_loaded: bool, run_idx: int,
          demo: bool) -> tuple[bool, str]:
    """LLM-judge the trajectory against the case's expectations.

    Returns (passed, verdict). The judge asserts OUTCOMES ("the reported count
    is 41,238"), never methods ("the agent used --minimize").
    """
    if demo:
        # Deterministic simulation: with-skill passes most cases; without-skill
        # fails cases whose expectations encode skill-specific gotchas.
        seed = hashlib.sha256(
            f"{case['name']}:{skill_loaded}:{run_idx}".encode()).digest()[0]
        passed = (seed % 100) < (88 if skill_loaded else 34)
        return passed, "simulated verdict (demo mode)"
    raise NotImplementedError("wire this to an LLM judge")


# --------------------------------------------------------------------------

def run_commands(cmds, demo):
    for cmd in cmds or []:
        if demo:
            print(f"      $ {cmd}   (skipped: demo mode)")
            continue
        subprocess.run(cmd, shell=True, check=True)


def run_case(case, skill_md, skill_loaded, runs, demo):
    results = []
    for i in range(runs):
        run_commands((case.get("setup") or {}).get("commands"), demo)
        try:
            traj = run_agent(case["prompt"], skill_md if skill_loaded else None,
                             demo)
            passed, verdict = judge(case, traj, skill_loaded, i, demo)
            results.append(passed)
        finally:
            run_commands((case.get("cleanup") or {}).get("commands"), demo)
    return results


def pct(xs):
    return 100 * sum(xs) / len(xs) if xs else 0.0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    runp = sub.add_parser("run")
    runp.add_argument("eval_file", type=pathlib.Path)
    runp.add_argument("--with-vs-without-skill", action="store_true",
                      dest="ablation",
                      help="measure the skill's lift: run each case with the "
                           "skill loaded and again without it")
    runp.add_argument("--runs", type=int, default=1,
                      help="repetitions per case for statistical confidence")
    runp.add_argument("--case", action="append",
                      help="run only the named case(s); repeatable")
    runp.add_argument("--demo", action="store_true",
                      help="simulate agent+judge to demonstrate the workflow")
    args = ap.parse_args()

    suite = yaml.safe_load(args.eval_file.read_text())
    cases = suite.get("cases", [])
    if args.case:
        cases = [c for c in cases if c["name"] in set(args.case)]
    skill_path = args.eval_file.parent / "SKILL.md"
    skill_md = skill_path.read_text() if skill_path.exists() else None

    print(f"suite: {suite.get('suite_name')}  cases: {len(cases)}  "
          f"runs/case: {args.runs}  ablation: {args.ablation}\n")

    with_all, without_all = [], []
    for case in cases:
        print(f"  case: {case['name']}")
        w = run_case(case, skill_md, True, args.runs, args.demo)
        with_all += w
        line = f"    with-skill:    {sum(w)}/{len(w)} passed"
        if args.ablation:
            wo = run_case(case, skill_md, False, args.runs, args.demo)
            without_all += wo
            line += f"   without-skill: {sum(wo)}/{len(wo)} passed"
        print(line)

    print(f"\n  with-skill pass rate:    {pct(with_all):5.1f}%")
    if args.ablation:
        print(f"  without-skill pass rate: {pct(without_all):5.1f}%")
        lift = pct(with_all) - pct(without_all)
        print(f"  lift:                    {lift:+5.1f} pts")
        print("\n  Ship guidance: a skill that shows no meaningful lift does "
              "not justify its context cost — fix it or don't ship it.")


if __name__ == "__main__":
    main()
