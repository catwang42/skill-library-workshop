---
name: sanitize-check
description: >-
  Scans the repository for internal/proprietary terms, internal URL patterns,
  and IP-risky phrasing before content ships. Use before every commit, when
  asked to "check sanitization", after importing any source material, or when
  writing content derived from prior internal work. Also invocable as
  /sanitize-check.
---

# Sanitize Check

The single highest-stakes guardrail in this project: published content must
contain zero internal references. Treat every finding as a blocker.

## Fast path

```bash
bash .claude/hooks/sanitize.sh
```

Exit 0 = clean. Non-zero = findings printed with file:line.

## What the script cannot catch (manual review layer)

After the grep passes, review changed content for these subtler risks and
fix or flag them:

1. **Structural fingerprints** - text that paraphrases an internal document
   so closely the origin is obvious. Rewrite from the concept, not the source.
2. **Insider facts without a public source** - numbers, process details, or
   roadmap items that only an employee could know. Either find a public
   citation or generalize to a pattern.
3. **Un-listed codenames** - project or tool names not yet in
   reference/banned-terms.txt. Add them to the list, then fix.
4. **"How we do it" framing** - any sentence implying employer endorsement
   or internal practice. Reframe as "a pattern that works at scale is...".

## Output format

Report as: CLEAN, or a table of file / line / term / suggested fix, followed
by any manual-layer flags under a "needs human judgment" heading. Never
auto-publish content with open findings.
