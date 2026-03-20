---
name: validate-cl
description: >-
  Validates a generated cover letter against formatting and content constraints.
  Checks page count and content integrity. Returns PASS or FAIL with specific
  errors. Use after docx2pdf has produced the CL PDF.
---

# Validate Cover Letter

Runs formatting and content validation on a generated cover letter.

## Inputs

- `OUT_DIR` — job application directory containing `cl.json` and the CL PDF

## Run

```bash
bash .claude/skills/validate-cl/scripts/validate.sh \
    --json "{OUT_DIR}/cl.json" \
    --pdf "{OUT_DIR}/{CL_FILENAME}.pdf" \
    --schema ".claude/skills/taylor-cl/references/schema.json"
```

## Constraints checked

All numeric limits are read from `preferences.yml` → `cl:` at runtime. Defaults shown in parentheses.

### PDF validations
- **Page limit** (`max_pages`, default 1) — the cover letter must fit within this many pages

### JSON validations
- **Valid JSON** — cl.json must parse without errors
- **Schema compliance** — cl.json must conform to `.claude/skills/taylor-cl/references/schema.json`
- **No placeholder text** — no template placeholders like `[Company Name]`, `Lorem ipsum`, etc.
- **Paragraph floor** (`min_paragraphs`, default 2) — the letter must have at least this many paragraphs

## Output

- **PASS** (exit 0) — all constraints satisfied
- **FAIL** (exit 1) — lists each failing constraint with details

On FAIL, append `## CL Validation Errors (attempt N)` to `{OUT_DIR}/metadata.md` with the specific errors.
