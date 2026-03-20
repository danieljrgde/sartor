---
name: docx2pdf
description: >-
  Converts a DOCX file to PDF using LibreOffice headless mode. Invokes
  scripts/docx2pdf.sh with the input DOCX path and output PDF path. Requires
  LibreOffice installed (set SOFFICE_PATH env var or uses default Windows path).
  Use after generate-docx has produced a DOCX file.
---

# DOCX to PDF

Converts a `.docx` file to `.pdf` via LibreOffice headless.

## Prerequisites

LibreOffice must be installed. The script looks for `soffice` at `SOFFICE_PATH` env var, defaulting to `C:/Program Files/LibreOffice/program/soffice.exe`.

## Inputs

- `input` — path to the DOCX file
- `output` — output PDF path

## Run

```bash
bash .claude/skills/docx2pdf/scripts/docx2pdf.sh "{input}" "{output}"
```

## Output

A `.pdf` file at the specified output path.
