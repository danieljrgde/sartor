# Job Application Generator

AI-powered system that generates tailored CVs and cover letters from job postings using Claude Code skills.

## Quick Start

```bash
uv sync                  # install Python dependencies
/job-application         # run the full pipeline
```

## Project Layout

```
preferences.yml              Tunable pipeline parameters (page limits, bullet counts, etc.)

src/                         Python modules (non-trivial logic only)
  preferences/main.py          Loads preferences.yml
  generate_docx/main.py        docxtpl rendering + LibreOffice post-processing
  validate_cv/main.py          10-check CV validator (pymupdf + jsonschema)
  validate_cl/main.py          5-check CL validator

.claude/skills/              Skill definitions (SKILL.md + optional scripts/)
  job-application/             Orchestrator — sequences all sub-skills
  scaffold/                    Creates output directory + metadata.md
  extract-job-insights/        Analyzes job posting (pure AI, no script)
  analyze-cv/                  Strategic CV analysis (pure AI, no script)
  taylor-cv/                   Assembles cv.json from cv-reasoning.md (pure AI)
  taylor-cl/                   Builds cl.json from base versions (pure AI)
  generate-docx/               Renders DOCX via docxtpl
  docx2pdf/                    Converts DOCX → PDF via LibreOffice headless
  validate-cv/                 Validates CV (PDF layout + JSON content)
  validate-cl/                 Validates CL (PDF layout + JSON content)

assets/                      Shared document assets
  templates/cv/                CV docxtpl templates (.docx)
  templates/cl/                CL docxtpl templates (.docx)
  icons/                       Contact icons (email, linkedin, phone, etc.)

resources/                   User content (not generated)
  base-cv-versions/            CV variants as JSON (schema: taylor-cv/references/)
  base-cl-versions/            CL variants as JSON (schema: taylor-cl/references/)
  media/                       Profile photo

job-applications/            Generated output (one folder per application)
  {company}/{title}/           metadata.md, cv-reasoning.md, *.json, *.docx, *.pdf
```

## Commands

```bash
# Run Python modules through uv
uv run python src/generate_docx/main.py --input data.json --template tpl.docx --output out.docx
uv run python src/validate_cv/main.py --json cv.json --pdf cv.pdf --schema schema.json
uv run python src/validate_cl/main.py --json cl.json --pdf cl.pdf --schema schema.json

# Bash scripts (called by skills, can also run standalone)
bash .claude/skills/scaffold/scripts/scaffold.sh "{title}" "{company}" "{description}"
bash .claude/skills/docx2pdf/scripts/docx2pdf.sh input.docx output.pdf
bash .claude/skills/generate-docx/scripts/generate-docx.sh --input data.json --template tpl.docx --output out.docx
bash .claude/skills/validate-cv/scripts/validate.sh --json cv.json --pdf cv.pdf --schema schema.json
bash .claude/skills/validate-cl/scripts/validate.sh --json cl.json --pdf cl.pdf --schema schema.json
```

## Conventions

### Skill architecture

- **SKILL.md stays lean** — one-liner script call or pure AI instructions. No inline bash blocks. This saves tokens since SKILL.md is read on every skill invocation.
- **Simple operations** (mkdir, soffice) → bash script in `scripts/*.sh`
- **Complex operations** (docxtpl, pymupdf) → Python module in `src/` with a thin bash wrapper in `scripts/*.sh` that calls `uv run python src/module/main.py "$@"`
- **Pure AI skills** (reasoning, analysis, content generation) → no script at all, just SKILL.md instructions

### Python

- Python 3.13+, managed by `uv`
- Dependencies in `pyproject.toml` — run `uv sync` after changes
- Modules live in `src/{module_name}/main.py` with `__init__.py`
- No relative imports between modules — each is standalone

### Schemas

- CV schema: `.claude/skills/taylor-cv/references/schema.json`
- CL schema: `.claude/skills/taylor-cl/references/schema.json`
- Both are Draft-7 JSON Schema, used by docxtpl templates and validators

### File naming

- Output documents: `[{LANG}] {Name} - Resume.{docx,pdf}` / `[{LANG}] {Name} - Cover Letter.{docx,pdf}`
- Output directory: `job-applications/{company_name}/{job_title}/`
- Use `&amp;` for ampersands in JSON content (XML escaping required by docxtpl)

### Preferences

- `preferences.yml` at project root — single source of truth for tunable numeric constraints
- Loaded at runtime by Python validators (`src/preferences/main.py`) and read by AI skills
- Sections: `cv:` and `cl:` with keys like `max_pages`, `max_bullet_lines`, `min_bullets_work_experience`, etc.

### Validation

- PDF validation uses pymupdf — `search_for(text, quads=True)` counts rendered lines precisely
- CV: 10 checks (page count, summary lines, bullet lines, schema, placeholders, empty sections, bullet counts, lexical diversity)
- CL: 5 checks (page count, schema, placeholders, min paragraphs, valid JSON)
- All numeric thresholds come from `preferences.yml` — validators and AI skills read them at runtime
- On failure the orchestrator retries from the analysis/tailoring step, max attempts from `preferences.yml`

## Prerequisites

- [uv](https://docs.astral.sh/uv/)
- Python 3.13+
- [LibreOffice](https://www.libreoffice.org/) — for DOCX → PDF. Set `SOFFICE_PATH` env var if not at `C:/Program Files/LibreOffice/program/soffice.exe`
