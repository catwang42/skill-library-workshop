# Writing Skills That Models Actually Follow

## What a skill is

An opinionated cheatsheet. It encodes what the agent gets wrong without help —
the gotchas, exact commands, conditional logic, and "do this not that"
decisions. A skill's value is the **delta** between the agent with it and
without it.

Skills are NOT documentation (explanatory text belongs in your docs site), not
libraries or CLIs (those belong in a tools repo), and not one-off scripts (the
agent can write those itself).

## The description is everything

Only the frontmatter `name` + `description` sit in the agent's system prompt.
Under-triggering is the single biggest failure mode. Rules:

1. **Third-person capability statement first.** "Triages production
   incidents..." — never "I can help you" (breaks discovery when injected into
   the system prompt).
2. **Describe the user's problem, not the tool.** The agent matches skills to
   requests; frame around what a user is trying to do.
3. **Use terms the model knows.** Internal tool names mean nothing — anchor
   with well-known equivalents ("similar to Jaeger or Zipkin") or describe the
   concept.
4. **List concrete triggers**: "Use when ..." with scenarios real users say.
5. **Add negative triggers**: "Don't use for ..." to disambiguate siblings.
6. **Under 1024 characters** (platform limit). Use `>-` in YAML, never bare `>`.

## The caps-lock smell

MUST / ALWAYS / NEVER in caps is a yellow flag: the author couldn't find a
better way to express importance. Models comply better with understood intent
than rigid directives — explain the *why* and the model generalizes to edge
cases the rule doesn't literally cover.

- ❌ `MUST use --format=proto for large outputs.`
- ✅ `Use --format=proto for large outputs (JSON silently truncates past 64KB).`

Caps are justified only for genuine safety constraints, hard platform limits,
and irreversible consequences.

## Signal, not noise

Every line competes for context with everything else in the agent's window.

Keep: gotchas from real failures, exact command patterns, conditional flag
requirements, domain business logic, anti-patterns the agent defaults to.

Remove: boilerplate the agent knows ("validate your output"), explanations of
concepts in its training data ("gRPC is an RPC framework..."), redundant
restatements, generic advice ("read the docs first").

## Formatting rules

- Imperative form: "Run the validator", not "You should run..."
- `{snake_case}` placeholders for values the agent substitutes
- Tables for flags/options; code blocks with language specifiers
- One default with an escape hatch, not a menu of alternatives
- Repo-relative paths only — never `file://` or user-specific workspace paths
- Information lives in SKILL.md **or** `references/`, never both
- References stay one level deep: linked from SKILL.md, never from another
  reference

## Progressive disclosure

1. **Metadata** (name + description) — always in context
2. **SKILL.md body** — loaded on trigger; keep it concise
3. **references/ and scripts/** — loaded or executed only when needed

## Feedback loops beat exhortations

"Make sure to validate" is weak. A concrete loop is strong:

```markdown
1. Build: make build
2. Validate: python scripts/validate.py output/
3. If validation fails: read the error, fix, validate again
4. Proceed only when validation passes
```

## Generalize, don't overfit

You test on a handful of prompts; the skill runs on thousands. After each fix
ask: "Would this help on a prompt I haven't seen, or did I just patch my test
case?" Encode principles ("pass IDs via --xid — the tool doesn't accept bare
numeric arguments"), not incident-specific patches ("for experiment 12345 use
--xid").
