#!/usr/bin/env python3
"""Structural validation for a skill directory. Run in CI as a presubmit.

Checks:
  - SKILL.md exists with YAML frontmatter containing name + description
  - description <= 1024 chars, uses '>-' (not bare '>'), third-person opening
  - description contains "Use when" triggers and "Don't use for" negative triggers
  - EVAL.yaml exists; every case has a name, prompt, and >= 1 expectation
  - prompts don't leak CLI flags (a common eval smell)
  - referenced files under references/ and scripts/ actually exist
  - OWNERS present (required unless --experimental)

Usage: validate_skill.py <skill_dir> [--experimental]
"""
import argparse
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    yaml = None

MAX_DESCRIPTION = 1024
FIRST_PERSON = re.compile(r"^\s*(i|you)\b", re.IGNORECASE)
FLAG_LEAK = re.compile(r"\s--?[a-z][\w-]*=?", re.IGNORECASE)


def fail(msg, errors):
    errors.append(msg)


def parse_frontmatter(text, errors):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        fail("SKILL.md: missing YAML frontmatter (--- ... ---)", errors)
        return {}
    raw = m.group(1)
    if re.search(r"^description:\s*>\s*$", raw, re.MULTILINE):
        fail("SKILL.md: use '>-' for description, not bare '>' "
             "(some agent runtimes cannot parse bare '>')", errors)
    if yaml:
        try:
            return yaml.safe_load(raw) or {}
        except yaml.YAMLError as e:
            fail(f"SKILL.md: frontmatter is not valid YAML: {e}", errors)
            return {}
    # minimal fallback parser
    fm = {}
    for key in ("name", "description"):
        km = re.search(rf"^{key}:\s*(.*)$", raw, re.MULTILINE)
        if km:
            fm[key] = km.group(1).strip()
    return fm


def check_description(desc, errors, warnings):
    if not desc:
        fail("frontmatter: 'description' is required — it is the ONLY thing "
             "the agent sees before deciding to trigger the skill", errors)
        return
    if len(desc) > MAX_DESCRIPTION:
        fail(f"description is {len(desc)} chars (limit {MAX_DESCRIPTION})", errors)
    if FIRST_PERSON.match(desc):
        fail("description opens in first/second person — start with a "
             "third-person capability statement ('Processes...', 'Triages...')",
             errors)
    if "use when" not in desc.lower():
        warnings.append("description has no 'Use when ...' triggers — "
                        "under-triggering is the #1 skill failure mode")
    if "don't use" not in desc.lower() and "do not use" not in desc.lower():
        warnings.append("description has no negative triggers "
                        "(\"Don't use for ...\") to disambiguate siblings")


def check_eval(skill_dir, errors, warnings):
    eval_path = skill_dir / "EVAL.yaml"
    if not eval_path.exists():
        fail("EVAL.yaml missing — the eval is the skill's contract; a skill "
             "that can't demonstrate lift doesn't justify its context cost",
             errors)
        return
    if yaml is None:
        warnings.append("pyyaml not installed; skipping deep EVAL.yaml checks")
        return
    data = yaml.safe_load(eval_path.read_text())
    cases = (data or {}).get("cases", [])
    if not cases:
        fail("EVAL.yaml: no cases defined", errors)
    for c in cases:
        name = c.get("name", "<unnamed>")
        if not c.get("prompt"):
            fail(f"EVAL case '{name}': missing prompt", errors)
        if not c.get("expectations"):
            fail(f"EVAL case '{name}': needs >= 1 expectation", errors)
        prompt = c.get("prompt", "")
        if FLAG_LEAK.search(prompt):
            warnings.append(
                f"EVAL case '{name}': prompt appears to mention CLI flags — "
                "prompts should be real user tasks; the SKILL.md teaches the "
                "tools, the eval verifies they were learned")


def check_links(skill_dir, skill_md, errors):
    for m in re.finditer(r"\]\((references/[^)]+|scripts/[^)]+)\)", skill_md):
        target = skill_dir / m.group(1)
        if not target.exists():
            fail(f"SKILL.md links to missing file: {m.group(1)}", errors)
    if "file://" in skill_md:
        fail("SKILL.md contains file:// links — use repo-relative paths; "
             "local links are user-specific and unresolvable for others", errors)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill_dir", type=pathlib.Path)
    ap.add_argument("--experimental", action="store_true",
                    help="personal/experimental skill: OWNERS not required")
    args = ap.parse_args()

    errors, warnings = [], []
    skill_dir = args.skill_dir
    skill_md_path = skill_dir / "SKILL.md"

    if not skill_md_path.exists():
        print(f"FAIL: {skill_dir}: no SKILL.md")
        sys.exit(1)

    text = skill_md_path.read_text()
    fm = parse_frontmatter(text, errors)
    if not fm.get("name"):
        fail("frontmatter: 'name' is required (kebab-case)", errors)
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm["name"]):
        fail(f"frontmatter: name '{fm['name']}' should be kebab-case", errors)

    check_description(fm.get("description", ""), errors, warnings)
    check_eval(skill_dir, errors, warnings)
    check_links(skill_dir, text, errors)

    if not args.experimental and not (skill_dir / "OWNERS").exists():
        fail("OWNERS missing — shared skills need an accountable owning team",
             errors)
    if args.experimental and (skill_dir / "OWNERS").exists():
        warnings.append("experimental skill has an OWNERS file — not needed "
                        "until it moves to a shared directory")

    for w in warnings:
        print(f"  WARN: {w}")
    if errors:
        for e in errors:
            print(f"  FAIL: {e}")
        print(f"\n{skill_dir}: {len(errors)} error(s), {len(warnings)} warning(s)")
        sys.exit(1)
    print(f"{skill_dir}: PASS ({len(warnings)} warning(s))")


if __name__ == "__main__":
    main()
