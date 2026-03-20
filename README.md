# Sartor: The Bespoke Career Architect

An AI-powered document generation system built on [Claude Code](https://docs.anthropic.com/en/docs/claude-code) skills. Given a job posting, it produces tailored CVs and cover letters — from strategic analysis through to validated, print-ready PDFs.

```
/job-application
```

That's it. One command triggers the entire pipeline.

---

## How It Works

The system is a chain of specialized Claude Code skills, each with a single responsibility. An orchestrator skill sequences them, passing outputs forward and retrying on validation failures.

```
┌─────────────────────────────────────────────────────────────┐
│                      /job-application                       │
│                       (orchestrator)                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  scaffold → job-applications/{company}/{title}/metadata.md  │
│       │                                                     │
│       ▼                                                     │
│  ┌───────────────────────┐    ┌────────────────────────┐    │
│  │     CV Pipeline       │    │     CL Pipeline        │    │
│  │                       │    │                        │    │
│  │  extract-job-insights │    │  extract-job-insights  │    │
│  │         ↓             │    │         ↓              │    │
│  │  analyze-cv ◄───┐     │    │  taylor-cl ◄───┐       │    │
│  │         ↓       │     │    │         ↓      │       │    │
│  │  taylor-cv      │     │    │  generate-docx │       │    │
│  │         ↓       │     │    │         ↓      │       │    │
│  │  generate-docx  │     │    │  docx2pdf      │       │    │
│  │         ↓       │     │    │         ↓      │       │    │
│  │  docx2pdf       │     │    │  validate-cl   │       │    │
│  │         ↓       │     │    │    ↓     ↓     │       │    │
│  │  validate-cv    │     │    │  PASS  FAIL────┘       │    │
│  │    ↓     ↓      │     │    │               (max 3)  │    │
│  │  PASS  FAIL─────┘     │    └────────────────────────┘    │
│  │             (max 3)   │                                  │
│  └───────────────────────┘                                  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

If both are requested, the CV pipeline runs first so the cover letter can reference it for consistency.

---

## The CV Pipeline — In Detail

The CV pipeline is the most sophisticated part. It separates **strategic reasoning** from **mechanical assembly**, inspired by how a professional recruiter would review and tailor a resume.

```
 resources/base-cv-versions/        Job Posting
 ┌─────────────────────────┐       ┌──────────┐
 │  consulting.json         │       │ metadata │
 │  quant.json              │       │   .md    │
 │  ...                     │       └────┬─────┘
 └───────────┬─────────────┘            │
             │                          │
             ▼                          ▼
   ┌─────────────────────────────────────────┐
   │          extract-job-insights           │
   │                                         │
   │  • Hard skills & technologies           │
   │  • Seniority level indicators           │
   │  • Domain focus / industry              │
   │  • Keywords to include                  │
   │  • What to de-emphasize                 │
   └────────────────┬────────────────────────┘
                    │
                    ▼
   ┌─────────────────────────────────────────┐
   │            analyze-cv                   │
   │        "Veteran Recruiter"              │
   │                                         │
   │  For every bullet point:                │
   │    → KEEP / REMOVE / REPHRASE           │
   │    → Relevance score (0-10)             │
   │    → Google X-Y-Z rewrite               │
   │                                         │
   │  Constraints enforced:                  │
   │    → 3-bullet floor per role            │
   │    → Exactly 2 bullets per project      │
   │    → Lexical diversity (verb limits)    │
   │    → Job title calibration              │
   └────────────────┬────────────────────────┘
                    │
                    ▼
             cv-reasoning.md
          (strategic decisions)
                    │
                    ▼
   ┌─────────────────────────────────────────┐
   │             taylor-cv                   │
   │        "Mechanical Assembly"            │
   │                                         │
   │  Reads cv-reasoning.md and faithfully   │
   │  builds cv.json — no creative license.  │
   └────────────────┬────────────────────────┘
                    │
                    ▼
               cv.json ──→ generate-docx ──→ docx2pdf ──→ validate-cv
                                                              │
                                                    PASS? ────┴──── FAIL?
                                                      │               │
                                                    Done        Back to
                                                              analyze-cv
                                                             (with errors)
```

### Why two steps (analyze → taylor)?

| Step | Role | Analogy |
|------|------|---------|
| **analyze-cv** | Strategic thinker — decides *what* to include and *how* to phrase it | Recruiter reviewing your resume with a red pen |
| **taylor-cv** | Mechanical assembler — builds JSON from those decisions | Typist faithfully executing the markup |

This separation means the reasoning is documented in `cv-reasoning.md` (auditable), and the assembly step is deterministic and retryable without re-doing the analysis.

---

## Validation & Retry Loop

Both pipelines end with validation. The validators run real checks — not estimates.

### CV Validations (10 checks)

| Check | Method |
|-------|--------|
| 1-page maximum | pdfplumber page count |
| Summary ≤ 3 rendered lines | pdfplumber y-coordinate grouping |
| Bullets ≤ 2 rendered lines each | pdfplumber y-coordinate grouping |
| Valid JSON | json.loads |
| Schema compliance | jsonschema Draft-7 |
| No placeholder text | Regex patterns (`[Your Name]`, `Lorem ipsum`, etc.) |
| No empty sections | Structural check |
| Work experience ≥ 3 bullets/role | Count check |
| Projects = exactly 2 bullets | Count check |
| Lexical diversity | Action verb frequency analysis |

### CL Validations (5 checks)

| Check | Method |
|-------|--------|
| 1-page maximum | pdfplumber page count |
| Valid JSON | json.loads |
| Schema compliance | jsonschema Draft-7 |
| No placeholder text | Regex patterns |
| Minimum 2 paragraphs | Count check |

PDF line counting uses **exact y-coordinate grouping** from pdfplumber — not character-width estimation. Words are grouped into visual lines by their `top` coordinate, then text is fuzzy-matched to count how many rendered lines a given string spans.

On failure, errors are appended to `metadata.md` and the pipeline retries from the tailoring step (up to 3 attempts).

---

## Project Structure

```
job-search/
│
├── .claude/skills/                  # Claude Code skill definitions
│   ├── job-application/SKILL.md     #   Orchestrator
│   ├── scaffold/                    #   Directory setup
│   │   ├── SKILL.md
│   │   └── scripts/scaffold.sh
│   ├── extract-job-insights/SKILL.md#   Job posting analysis (pure AI)
│   ├── analyze-cv/SKILL.md          #   Strategic CV review (pure AI)
│   ├── taylor-cv/                   #   CV JSON assembly (pure AI)
│   │   ├── SKILL.md
│   │   └── references/schema.json
│   ├── taylor-cl/                   #   CL JSON assembly (pure AI)
│   │   ├── SKILL.md
│   │   └── references/schema.json
│   ├── generate-docx/               #   DOCX rendering
│   │   ├── SKILL.md
│   │   └── scripts/generate-docx.sh
│   ├── docx2pdf/                    #   PDF conversion
│   │   ├── SKILL.md
│   │   └── scripts/docx2pdf.sh
│   ├── validate-cv/                 #   CV validation (10 checks)
│   │   ├── SKILL.md
│   │   └── scripts/validate.sh
│   └── validate-cl/                 #   CL validation (5 checks)
│       ├── SKILL.md
│       └── scripts/validate.sh
│
├── src/                             # Python modules (non-trivial logic only)
│   ├── generate_docx/main.py        #   docxtpl rendering + post-processing
│   ├── validate_cv/main.py          #   10-check CV validator
│   └── validate_cl/main.py          #   5-check CL validator
│
├── assets/                          # Document assets
│   ├── templates/
│   │   ├── cv/                      #   CV docxtpl templates
│   │   └── cl/                      #   CL docxtpl templates
│   └── icons/                       #   Contact icons (email, linkedin, etc.)
│
├── resources/                       # Source content (your data)
│   ├── base-cv-versions/            #   Your CV variants as JSON
│   ├── base-cl-versions/            #   Your CL variants as JSON
│   └── media/                       #   Profile photo
│
├── job-applications/                # Generated output (per application)
│   └── {company}/{title}/
│       ├── metadata.md
│       ├── cv-reasoning.md
│       ├── cv.json / cl.json
│       └── *.docx / *.pdf
│
└── pyproject.toml
```

### Skill Patterns

Skills fall into two categories based on complexity:

| Pattern | When | Examples |
|---------|------|---------|
| **Pure AI** — no script, just SKILL.md instructions | Reasoning, analysis, content generation | extract-job-insights, analyze-cv, taylor-cv, taylor-cl |
| **Bash script** (`scripts/*.sh`) | Deterministic operations | scaffold, docx2pdf |
| **Python via bash wrapper** (`scripts/*.sh` → `src/*/main.py`) | Operations requiring libraries | generate-docx, validate-cv, validate-cl |

SKILL.md files stay lean — a one-liner `bash scripts/*.sh` call. Implementation lives in the script, keeping token cost low since SKILL.md is read on every invocation.

---

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- Python 3.13+
- [LibreOffice](https://www.libreoffice.org/) (for DOCX → PDF conversion)

## Setup

```bash
# Install Python dependencies
uv sync

# (Optional) Set LibreOffice path if not at default location
export SOFFICE_PATH="/path/to/soffice"
```

### Prepare Your Content

1. **Base CV versions** — Add your CV variants as JSON files to `resources/base-cv-versions/`. Each must conform to the [CV schema](.claude/skills/taylor-cv/references/schema.json). Multiple versions are encouraged — the system reads all of them and cherry-picks the best content for each application.

2. **Base CL versions** — Add your cover letter variants as JSON to `resources/base-cl-versions/`. Each must conform to the [CL schema](.claude/skills/taylor-cl/references/schema.json).

3. **DOCX templates** — Place docxtpl templates in `assets/templates/cv/` and `assets/templates/cl/`. These control the visual design (fonts, layout, colors) — content comes from the JSON.

4. **Profile photo** — Place at `resources/media/photo.png` (optional).

5. **Contact icons** — Already included in `assets/icons/`.

## Usage

Open Claude Code in this directory and run:

```
/job-application
```

The orchestrator will prompt you for:

1. **Job title**, **company name**, and **job description** (paste the full posting)
2. Your **name** and **language** code (EN, FR, DE, etc.)
3. Whether you want a **CV**, **cover letter**, or **both**
4. Which **document template** (visual design) to use

Then it runs the full pipeline autonomously. Output lands in `job-applications/{company}/{title}/`.
