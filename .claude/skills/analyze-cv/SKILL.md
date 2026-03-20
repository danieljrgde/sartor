---
name: analyze-cv
description: >-
  Performs strategic CV analysis by reviewing all base CV versions against job
  insights. Produces cv-reasoning.md with KEEP/REMOVE/REPHRASE decisions,
  relevance scores, suggested revisions, and pruning summary. Use between
  extract-job-insights and taylor-cv to plan CV content before building cv.json.
---

# Analyze CV

Acts as a veteran Technical Recruiter with deep domain knowledge. Reviews all base CV versions against job insights and produces a surgical analysis document that will guide the taylor-cv skill.

## Inputs

- `OUT_DIR` — job application directory (contains `metadata.md` with job insights)
- All JSON files in `resources/base-cv-versions/` — the pool of CV content to analyze
- Schema: `.claude/skills/taylor-cv/references/schema.json` — for understanding the target structure

## Process

1. Read `preferences.yml` (project root) — the `cv:` section contains the tunable constraints you must respect
2. Read all base CV versions and the `## Job Insights for CV` section from `{OUT_DIR}/metadata.md`

Then perform a structured analysis using the framework below.

### 1. Strategic gap analysis

Evaluate the CV content against the target role:
- **Current positioning** — what the base CVs collectively signal
- **Target positioning** — what the job posting demands
- **Key missing keywords** — terms from the posting that are weak or absent in the CVs

### 2. Bullet point review (KEEP / REMOVE / REPHRASE)

For every bullet point across all base CV versions:
- **KEEP** — high-impact, quantified results that directly map to the job
- **REMOVE** — irrelevant to the target role or dilutes the narrative
- **REPHRASE** — relevant experience but wording misses keyword match or impact

Apply the **Google X-Y-Z formula** for all suggested revisions:
> "Accomplished [X] as measured by [Y], by doing [Z]"

Assign a **Relevance Score (0–10)** to every bullet. Score < 5 must be recommended for removal or heavy rephrasing.

### 3. Constraints to enforce

All numeric limits below come from `preferences.yml` → `cv:`. Use the values you read; the defaults shown here are fallbacks only.

- **Bullet Floor:** No kept role should have fewer than `min_bullets_work_experience` (default 3) bullets. If pruning leaves fewer, synthesize a new bullet from the context of removed ones (no inventing facts)
- **Lexical Diversity:** An action verb may appear max `max_verb_repetitions_global` (default 2) times globally. If `allow_verb_repeat_in_same_role` is false (default), never twice in the same role. Trigger synonym replacement if needed
- **Binary Project Rule:** Projects must have exactly `exact_bullets_projects` (default 2) bullet points
- **Job Title Calibration:** May rename titles if bullets genuinely describe the target role's work — but only if realistic for the original company. Never fabricate
- **Summary:** Max `max_summary_lines` (default 3) rendered lines, targeting this specific role

## Output

Write `{OUT_DIR}/cv-reasoning.md` with this structure:

```markdown
# CV Strategic Analysis

## Strategic Gap Analysis
- **Current Positioning:** ...
- **Target Positioning:** ...
- **Key Missing Keywords:** ...

---

## Summary
- **Original:** <best summary from base versions>
- **Suggested:** <rewritten summary targeting this role>
- **Reasoning:** ...

---

## Work Experience

### <COMPANY_NAME>

**Role Status:** Keep / Remove Entire Role
**Suggested Job Title:** ...
**Reasoning:** ...

1. **Original Bullet:** "..."
   - **Action:** KEEP / REMOVE / REPHRASE
   - **Relevance Score:** [0-10]
   - **Reasoning:** ...
   - **Suggested Revision:** ...

*(repeat for every bullet in every role)*

---

## Skills

1. **[SKILL GROUP NAME]**
   - **Original:** ...
   - **Suggested:** ...
   - **Reasoning:** ...

---

## Projects

### <PROJECT_NAME>

**Project Status:** Keep / Remove Entire Project
**Suggested Project Title:** ...
**Reasoning:** ...

1. **Original Bullet:** "..."
   - **Action:** KEEP / REMOVE / REPHRASE
   - **Relevance Score:** [0-10]
   - **Reasoning:** ...
   - **Suggested Revision:** ...

---

## Certificates & Achievements

- **Certificates:** Keep specific certs / Remove section
- **Achievements:** Keep specific items / Remove section
- **Reasoning:** ...

---

## Pruning Summary

| Section | Original Items | After Pruning | Status |
|---------|---------------|---------------|--------|
| Work Exp | | | |
| Projects | | | |
| Skills | | | |
| Total | | | |
```

Do NOT write cv.json — that is the taylor-cv skill's job. This skill only produces the analysis.
