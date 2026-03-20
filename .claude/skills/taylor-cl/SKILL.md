---
name: taylor-cl
description: >-
  Tailors a cover letter JSON file for a specific job application. Reads base
  CL versions from resources/base-cl-versions/, applies job insights from
  metadata.md, and outputs a cl.json file conforming to the CL schema. Documents
  reasoning in metadata.md. Use after extract-job-insights has run for CL.
---

# Taylor Cover Letter

Generates a tailored `cl.json` from base cover letter versions and job-specific insights.

## Inputs

- `OUT_DIR` — job application directory (contains `metadata.md` with job insights)
- Source material: all JSON files in `resources/base-cl-versions/`
- Schema: [references/schema.json](references/schema.json)
- Optional: `{OUT_DIR}/cv.json` — if the CV was generated first, read it for consistency

## Process

1. Read `preferences.yml` (project root) — the `cl:` section contains the tunable constraints
2. Read **all** JSON files in `resources/base-cl-versions/` — these are the pool of content to draw from
3. Read the schema: `.claude/skills/taylor-cl/references/schema.json`
4. Read job insights from `{OUT_DIR}/metadata.md` (the `## Job Insights for CL` section)
4. If `{OUT_DIR}/cv.json` exists, read it to ensure the CL aligns with the CV narrative
5. If retrying after validation failure, also read `## CL Validation Errors` from metadata.md
6. Build `cl.json` **from scratch** by selecting and combining the best content across all base versions

### Tailoring rules

- **Customize the opening paragraph** to reference the specific company and role
- **Align the body** with insights: connect candidate experience to the job's key requirements
- **Match the tone** identified in job insights (formal/informal, technical/business)
- **Reference specific company values or projects** identified in the insights
- **Keep it concise** — cover letters should be `target_paragraphs` (from preferences, default 3-4), fitting within `max_pages`
- **NEVER fabricate** experiences, achievements, or connections not grounded in the base CL or CV
- **Ensure consistency** with cv.json if available (don't contradict the CV narrative)
- Use `&amp;` for ampersands (XML escaping required by docxtpl)
- Set `date` to today's date
- Set `recipientName` to "Hiring Manager" if not known from the job posting

### On retry (validation failure)

If this step is triggered after a validation failure, address each specific error from metadata.md:
- **Too many pages:** shorten paragraphs, reduce toward `target_paragraphs` from preferences
- **Other errors:** follow the specific guidance in the validation error output

## Output

1. Write `{OUT_DIR}/cl.json` — must validate against `references/schema.json`
2. Append `## CL Tailoring Reasoning` to `{OUT_DIR}/metadata.md` explaining:
   - How the letter was personalized for this role/company
   - Which candidate experiences were highlighted and why
   - Tone and style choices
   - If retrying: what was changed to fix validation errors
