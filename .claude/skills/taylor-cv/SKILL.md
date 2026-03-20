---
name: taylor-cv
description: >-
  Builds a cv.json file by mechanically applying the decisions from
  cv-reasoning.md. Reads the strategic analysis, base CV versions, and schema,
  then assembles the final JSON. Use after analyze-cv has produced
  cv-reasoning.md.
---

# Taylor CV

Assembles a tailored `cv.json` by following the decisions in `cv-reasoning.md`.

## Inputs

- `OUT_DIR` — job application directory containing `cv-reasoning.md`
- `{OUT_DIR}/cv-reasoning.md` — the strategic analysis with KEEP/REMOVE/REPHRASE decisions
- Source material: all JSON files in `resources/base-cv-versions/`
- Schema: [references/schema.json](references/schema.json)

## Process

1. Read `preferences.yml` (project root) — the `cv:` section contains the tunable constraints
2. Read `{OUT_DIR}/cv-reasoning.md` — this is the primary guide for all decisions
3. Read **all** JSON files in `resources/base-cv-versions/`
4. Read the schema: `.claude/skills/taylor-cv/references/schema.json`
5. If retrying after validation failure, also read `## CV Validation Errors` from `{OUT_DIR}/metadata.md`

### Assembly rules

Follow `cv-reasoning.md` faithfully:

- **Summary:** use the "Suggested" summary from the analysis
- **Work Experience:** include only roles marked KEEP. Use suggested job titles. For each bullet, apply the action (KEEP original / use REPHRASE suggested revision / skip REMOVE). Respect the `min_bullets_work_experience` floor from preferences
- **Skills:** use the "Suggested" skill lists and ordering from the analysis
- **Projects:** include only projects marked KEEP. Use suggested titles. Apply bullet actions. Enforce the `exact_bullets_projects` rule from preferences
- **Certificates & Achievements:** include/exclude per the analysis decision
- **Section order:** prioritize sections based on the strategic gap analysis
- Use `&amp;` for ampersands (XML escaping required by docxtpl)
- Set `profileImage` to `resources/media/photo.png` if the base CVs include one

### On retry (validation failure)

The specific errors are in `{OUT_DIR}/metadata.md`. Address each using the limits from preferences:
- **Too many pages:** drop the lowest-scoring bullets from cv-reasoning.md
- **Summary too long:** condense to fit within `max_summary_lines`
- **Bullet point too long:** shorten to fit within `max_bullet_lines`

## Output

Write `{OUT_DIR}/cv.json` — must validate against `references/schema.json`.
