---
name: job-application
description: >-
  Orchestrates end-to-end job application document generation. Given a job title,
  company name, and job description, generates tailored CV and/or cover letter as
  JSON, DOCX, and PDF. Scaffolds the output directory, extracts job insights,
  tailors content from base versions, generates documents, and validates formatting
  with automatic retry. Use when a user wants to create application documents for
  a specific job posting.
---

# Job Application Orchestrator

Generates tailored application documents for a specific job posting by orchestrating sub-skills in sequence.

## Inputs

Collect from the user before starting:

1. `job_title` — the position title
2. `company_name` — the company name
3. `job_description` — ask the user to paste the full job posting text
4. `language` — language code for the documents (e.g., `EN`, `FR`, `DE`)
5. `name` — the applicant's full name (e.g., `John Doe`)

Then ask: **Do you want a CV and a cover letter, just the CV, or just the cover letter?**

Set:
- `OUT_DIR` = `job-applications/{company_name}/{job_title}`
- `CV_FILENAME` = `[{language}] {name} - Resume` (e.g., `[EN] John Doe - Resume`)
- `CL_FILENAME` = `[{language}] {name} - Cover Letter` (e.g., `[EN] John Doe - Cover Letter`)

## Progress checklist

Copy this checklist and update as you go:

```
- [ ] Step 1: Scaffold
- [ ] CV Pipeline
  - [ ] CV-0: Verify base CV versions
  - [ ] CV-1: Select DOCX template
  - [ ] CV-2: Extract job insights
  - [ ] CV-3: Analyze CV strategy
  - [ ] CV-4: Taylor CV content
  - [ ] CV-5: Generate DOCX
  - [ ] CV-6: Generate PDF
  - [ ] CV-7: Validate
- [ ] CL Pipeline
  - [ ] CL-0: Verify base CL versions
  - [ ] CL-1: Select DOCX template
  - [ ] CL-2: Extract job insights
  - [ ] CL-3: Taylor CL content
  - [ ] CL-4: Generate DOCX
  - [ ] CL-5: Generate PDF
  - [ ] CL-6: Validate
- [ ] Completion
```

---

## Step 0: Read preferences

Read `preferences.yml` (project root). The `cv:` and `cl:` sections contain all tunable constraints (page limits, bullet counts, retry budgets, etc.). Use these values throughout the pipeline instead of hardcoded numbers.

## Step 1: Scaffold

Trigger the **scaffold** skill with `job_title`, `company_name`, and `job_description`.

Verify `{OUT_DIR}/metadata.md` exists before proceeding.

---

## CV Pipeline

Skip entirely if the user chose cover letter only.

### CV-0: Verify base CV versions exist

Check that `resources/base-cv-versions/` contains at least one JSON file. All versions will be read as source material — the tailored CV is built from scratch by combining content across all of them.

If the directory is empty, stop and tell the user to add base CV JSON files matching the schema at `.claude/skills/taylor-cv/references/schema.json`.

### CV-1: Select DOCX template

List the `.docx` files in `assets/templates/` that are CV templates and ask the user which document design to use. Store as `CV_TEMPLATE`.

### CV-2: Extract job insights

Trigger the **extract-job-insights** skill with:
- `OUT_DIR` = `{OUT_DIR}`
- `document_type` = `cv`

### CV-3: Analyze CV strategy

Trigger the **analyze-cv** skill with:
- `OUT_DIR` = `{OUT_DIR}`

Produces `{OUT_DIR}/cv-reasoning.md` with KEEP/REMOVE/REPHRASE decisions, relevance scores, suggested revisions, and pruning summary.

### CV-4: Taylor CV content

Trigger the **taylor-cv** skill with:
- `OUT_DIR` = `{OUT_DIR}`

Mechanically assembles `cv.json` by following the decisions in `cv-reasoning.md`.

If retrying after validation failure, include the validation errors from `{OUT_DIR}/metadata.md` as additional context.

### CV-5: Generate DOCX

Trigger the **generate-docx** skill with:
- `input` = `{OUT_DIR}/cv.json`
- `template` = `assets/templates/{CV_TEMPLATE}`
- `output` = `{OUT_DIR}/{CV_FILENAME}.docx`

### CV-6: Generate PDF

Trigger the **docx2pdf** skill with:
- `input` = `{OUT_DIR}/{CV_FILENAME}.docx`
- `output` = `{OUT_DIR}/{CV_FILENAME}.pdf`

### CV-7: Validate (max `cv.max_validation_attempts` from preferences.yml)

Trigger the **validate-cv** skill with `OUT_DIR` = `{OUT_DIR}`.

- **If PASS:** mark CV pipeline complete, proceed to CL pipeline or completion.
- **If FAIL:** return to **CV-3** with the error context. The analyze-cv skill will revise its decisions based on validation errors, then taylor-cv rebuilds cv.json.
- **If max attempts reached:** stop and present the errors to the user for manual guidance.

---

## CL Pipeline

Skip entirely if the user chose CV only.

### CL-0: Verify base CL versions exist

Check that `resources/base-cl-versions/` contains at least one JSON file. All versions will be read as source material — the tailored cover letter is built from scratch by combining content across all of them.

If the directory is empty, stop and tell the user to add base CL JSON files matching the schema at `.claude/skills/taylor-cl/references/schema.json`.

### CL-1: Select DOCX template

List the `.docx` files in `assets/templates/` that are CL templates and ask the user which document design to use. Store as `CL_TEMPLATE`.

### CL-2: Extract job insights

Trigger the **extract-job-insights** skill with:
- `OUT_DIR` = `{OUT_DIR}`
- `document_type` = `cl`

### CL-3: Taylor CL content

Trigger the **taylor-cl** skill with:
- `OUT_DIR` = `{OUT_DIR}`

Reads all files in `resources/base-cl-versions/` as source material and builds `cl.json` from scratch.

If retrying after validation failure, include the validation errors from `{OUT_DIR}/metadata.md` as additional context.

### CL-4: Generate DOCX

Trigger the **generate-docx** skill with:
- `input` = `{OUT_DIR}/cl.json`
- `template` = `assets/templates/{CL_TEMPLATE}`
- `output` = `{OUT_DIR}/{CL_FILENAME}.docx`

### CL-5: Generate PDF

Trigger the **docx2pdf** skill with:
- `input` = `{OUT_DIR}/{CL_FILENAME}.docx`
- `output` = `{OUT_DIR}/{CL_FILENAME}.pdf`

### CL-6: Validate (max `cl.max_validation_attempts` from preferences.yml)

Trigger the **validate-cl** skill with `OUT_DIR` = `{OUT_DIR}`.

- **If PASS:** mark CL pipeline complete, proceed to completion.
- **If FAIL:** return to **CL-3** with the error context.
- **If max attempts reached:** stop and present the errors to the user for manual guidance.

---

## Completion

Present to the user:

1. **Generated files** in `{OUT_DIR}/`:
   - `cv.json`, `cv-reasoning.md`, `{CV_FILENAME}.docx`, `{CV_FILENAME}.pdf` (if CV was requested)
   - `cl.json`, `{CL_FILENAME}.docx`, `{CL_FILENAME}.pdf` (if CL was requested)
   - `metadata.md` (job insights, validation errors, and audit trail)
2. **Summary** of key tailoring decisions from metadata.md
3. **Any warnings** from validation (if applicable)
