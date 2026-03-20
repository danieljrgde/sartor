---
name: generate-docx
description: >-
  Generates a DOCX file from a JSON data file and a docxtpl template. Invokes
  the generation script with the JSON input, template path, and output path.
  Use after taylor-cv or taylor-cl has produced a JSON file.
---

# Generate DOCX

Renders a DOCX document by filling a docxtpl template with JSON data.

## Inputs

- `input` — path to the JSON file (e.g., `{OUT_DIR}/cv.json` or `{OUT_DIR}/cl.json`)
- `template` — path to the DOCX template in `assets/templates/`
- `output` — output DOCX path (e.g., `{OUT_DIR}/cv.docx` or `{OUT_DIR}/cl.docx`)

## Run

```bash
bash .claude/skills/generate-docx/scripts/generate-docx.sh --input "{input}" --template "{template}" --output "{output}"
```

## Assets

- `scripts/generate-docx.sh` — bash wrapper (invokes `src/generate_docx/main.py` via uv)
- `assets/templates/cv/` — CV docxtpl templates
- `assets/templates/cl/` — CL docxtpl templates
- `assets/icons/` — icon images referenced in JSON data

## Output

A rendered `.docx` file at the specified output path.
