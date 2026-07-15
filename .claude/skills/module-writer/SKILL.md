---
name: module-writer
description: >-
  Writes concept module pages (docs/modules/) for the Skill Library Field
  Workshop by porting existing source material into web-native teaching
  prose. Use when creating or revising a module page, or when deciding what
  belongs in a module vs an exercise. Don't use for exercises (use
  exercise-writer).
---

# Module Writer

Modules teach the concepts; exercises drill them. A module page is 800-1500
words of opinionated teaching prose, not a slide dump.

## Source material

`reference/content-inventory.md` maps each module to its sources (workshop
deck sections + library/docs/*.md). Port ideas, don't paste: the docs were
written for a repo audience, modules are written for a learner.

## Rules

1. Open with the claim, not the definition. "A skill's value is a delta"
   beats "Skills are folders containing...".
2. One good/bad example pair per major concept, in fenced code blocks -
   the before/after format teaches faster than description.
3. Every rule gets its WHY inline (the workshop preaches this; the site must
   practice it).
4. Close every module with "Drill it" - links to the exercises that exercise
   this module's concepts.
5. Public sources only. Cite the agentskills.io spec or public vendor docs
   where a claim needs authority; if no public source exists, present the
   idea as a pattern with reasoning, never as insider fact.
6. Headings max two levels deep; prose paragraphs, minimal bullet lists.

## Workflow

1. Read the source entries in reference/content-inventory.md
2. Outline: claim -> 3-5 sections -> drill-it links
3. Write; keep each section under ~300 words
4. mkdocs build --strict + sanitize.sh
5. content-reviewer subagent; address findings; update nav + PLAN.md
