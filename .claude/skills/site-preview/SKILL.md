---
name: site-preview
description: >-
  Builds and QA-checks the MkDocs site. Use after content changes, before
  commits, when asked to "preview the site" or "check the build", or when
  diagnosing navigation, broken links, or rendering issues. Also invocable
  as /site-preview.
---

# Site Preview & QA

## Build gate

```bash
mkdocs build --strict
```

--strict turns warnings (broken internal links, missing nav entries) into
failures. This must pass before any commit; fix findings rather than
downgrading strictness.

## Visual QA (when layout changed)

```bash
mkdocs serve --dev-addr 127.0.0.1:8000
```

Then check, per changed page: nav entry present and ordered; admonitions
render (not raw !!!); code blocks have language + copy button; checklists
render as checkboxes; images/diagrams load; mobile width doesn't overflow
tables (Material scrolls wide tables - confirm).

## Common fixes

| Symptom | Fix |
|---|---|
| Page 404s locally | missing from mkdocs.yml nav |
| Admonition shows as text | blank line required before `!!! note` |
| Checklist renders as bullets | needs `- [ ]` with the space, pymdownx.tasklist enabled |
| Broken anchor link | heading changed - update the fragment |
