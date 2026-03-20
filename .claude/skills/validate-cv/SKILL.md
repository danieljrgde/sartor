---
name: validate-cv
description: >-
  Validates a generated CV against formatting and content constraints. Checks
  page count, summary length, bullet point length, lexical diversity, and
  content integrity. Returns PASS or FAIL with
  specific errors. Use after docx2pdf has produced the CV PDF.
---

# Validate CV

Runs formatting and content validation on a generated CV.

## Inputs

- `OUT_DIR` — job application directory containing `cv.json` and the CV PDF

## Run

```bash
bash .claude/skills/validate-cv/scripts/validate.sh \
    --json "{OUT_DIR}/cv.json" \
    --pdf "{OUT_DIR}/{CV_FILENAME}.pdf" \
    --schema ".claude/skills/taylor-cv/references/schema.json"
```

## Constraints checked

All numeric limits are read from `preferences.yml` → `cv:` at runtime. Defaults shown in parentheses.

### PDF validations
- **Page limit** (`max_pages`, default 1) — the CV must fit within this many pages
- **Summary line limit** (`max_summary_lines`, default 3) — measured from the actual PDF layout
- **Bullet line limit** (`max_bullet_lines`, default 2) — measured from the actual PDF layout

### JSON validations
- **Valid JSON** — cv.json must parse without errors
- **Schema compliance** — cv.json must conform to the CV schema
- **No placeholder text** — no `[Your Name]`, `Lorem ipsum`, `<Company Name>`, etc.
- **No empty sections** — every section must have at least one content item
- **Work experience bullet floor** (`min_bullets_work_experience`, default 3) per role
- **Project bullet count** (`exact_bullets_projects`, default 2) each
- **Lexical diversity** — action verbs max `max_verb_repetitions_global` (default 2) globally; `allow_verb_repeat_in_same_role` (default false)

## Output

- **PASS** (exit 0) — all constraints satisfied
- **FAIL** (exit 1) — lists each failing constraint with details

On FAIL, append `## CV Validation Errors (attempt N)` to `{OUT_DIR}/metadata.md` with the specific errors.
