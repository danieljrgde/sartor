---
name: scaffold
description: >-
  Creates the output directory structure for a job application. Generates
  job-applications/{company_name}/{job_title}/ with a metadata.md file
  containing the job description. Use as the first step of any job application
  workflow.
---

# Scaffold

Creates the output directory and initial `metadata.md` for a job application.

## Inputs

- `job_title` — the position title
- `company_name` — the company name
- `job_description` — the full job posting text

## Run

```bash
bash .claude/skills/scaffold/scripts/scaffold.sh "{job_title}" "{company_name}" "{job_description}"
```

## Output

Directory `job-applications/{company_name}/{job_title}/` containing:

- `metadata.md` — header with job title, company, and the full job description
