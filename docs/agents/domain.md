# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root, if it exists
- **`docs/adr/`**, if it exists
- **`PRD.md`**, **`AGENTS.md`**, **`docs/RESEARCH.md`**, and **`docs/PLAN.md`**

If glossary or ADR files do not exist, proceed silently. Do not invent college facts that `docs/RESEARCH.md` marks as unknown.

## File structure

Single-context repo:

```
/
├── PRD.md
├── AGENTS.md
├── docs/PLAN.md
├── docs/RESEARCH.md
└── college/
```

## Use the project's vocabulary

Use **Govt Degree College Ghotki**. Do not call it the girls college. Staff publish through the Django admin. Visitors read public pages.
