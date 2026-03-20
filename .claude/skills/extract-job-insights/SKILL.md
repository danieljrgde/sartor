---
name: extract-job-insights
description: >-
  Analyzes a job posting to extract insights relevant for tailoring application
  documents. Identifies key skills, technologies, seniority level, domain focus,
  company culture, and tone. Outputs differ based on document type (CV vs cover
  letter). Use before running taylor-cv or taylor-cl skills.
---

# Extract Job Insights

Reads the job description from `metadata.md` and extracts actionable insights for tailoring application documents.

## Inputs

- `OUT_DIR` — path to the job application directory (contains `metadata.md`)
- `document_type` — either `cv` or `cl`

## Process

Read `{OUT_DIR}/metadata.md` for the job title, company name, and full job description. Analyze and extract:

### For CV (`document_type = cv`)

Focus on **what to include and prioritize** in the resume:

- **Hard skills & technologies** — specific tools, languages, frameworks mentioned
- **Soft skills & competencies** — leadership, communication, collaboration signals
- **Seniority level** — junior/mid/senior/lead indicators (years of experience, scope of responsibility)
- **Domain focus** — industry vertical, functional area
- **Keywords** — exact terms from the posting that should appear in the CV
- **What to de-emphasize** — areas not relevant to this role

### For CL (`document_type = cl`)

Focus on **motivation and cultural fit**:

- **Company values & culture** — what the company emphasizes about itself
- **Problem the role solves** — what pain point or goal the hire addresses
- **Tone & formality** — startup-casual vs corporate-formal, technical vs business-facing
- **Unique selling points** — what would make a candidate stand out for this specific role
- **Connection points** — aspects of the company/role that can be tied to the candidate's story

## Output

Append a section to `{OUT_DIR}/metadata.md`:

```markdown
## Job Insights for {CV|CL}

### Key Skills & Technologies
- ...

### Seniority & Domain
- ...

### Keywords to Include
- ...

### Strategic Notes
- ...
```

Do NOT overwrite existing content in metadata.md — always append.
