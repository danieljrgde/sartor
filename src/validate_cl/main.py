"""
Cover letter validation script.

Usage:
    python src/validate_cl/main.py \
        --json  <path/to/cl.json> \
        --pdf   <path/to/cl.pdf> \
        --schema <path/to/schema.json>

Exits 0 on PASS, 1 on FAIL.  Prints a structured report to stdout.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    jsonschema = None

try:
    import pymupdf
except ImportError:
    pymupdf = None

# Ensure src/ is importable when invoked as `uv run python src/validate_cl/main.py`
_src_dir = str(Path(__file__).resolve().parents[1])
if _src_dir not in sys.path:
    sys.path.insert(0, _src_dir)

from preferences.main import load_preferences


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

PLACEHOLDER_PATTERNS = [
    re.compile(r"\[Your [\w\s]+\]", re.IGNORECASE),
    re.compile(r"\[Insert [\w\s]+\]", re.IGNORECASE),
    re.compile(r"Lorem ipsum", re.IGNORECASE),
    re.compile(r"\[PLACEHOLDER\]", re.IGNORECASE),
    re.compile(r"\[TODO\]", re.IGNORECASE),
    re.compile(r"<[\w\s]+>"),  # e.g. <Company Name>
    re.compile(r"\[Company Name\]", re.IGNORECASE),
    re.compile(r"\[Hiring Manager\]", re.IGNORECASE),
]


class ValidationResult:
    def __init__(self) -> None:
        self.errors: list[str] = []

    def fail(self, msg: str) -> None:
        self.errors.append(msg)

    @property
    def passed(self) -> bool:
        return len(self.errors) == 0


# ---------------------------------------------------------------------------
# JSON validators
# ---------------------------------------------------------------------------

def validate_json_parseable(path: Path, result: ValidationResult) -> dict | None:
    """cl.json must parse without errors."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data
    except json.JSONDecodeError as exc:
        result.fail(f"Invalid JSON: {exc}")
        return None


def validate_schema_compliance(
    data: dict, schema_path: Path, result: ValidationResult
) -> None:
    """cl.json must conform to the CL schema."""
    if jsonschema is None:
        result.fail(
            "jsonschema package not installed — cannot validate schema. "
            "Run: pip install jsonschema"
        )
        return
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, FileNotFoundError) as exc:
        result.fail(f"Cannot read schema: {exc}")
        return
    validator = jsonschema.Draft7Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
    for err in errors:
        path = ".".join(str(p) for p in err.absolute_path) or "(root)"
        result.fail(f"Schema violation at {path}: {err.message}")


def validate_no_placeholder_text(data: dict, result: ValidationResult) -> None:
    """No template placeholders should remain in cl.json."""

    def _walk(obj: object, path: str = "") -> None:
        if isinstance(obj, str):
            for pattern in PLACEHOLDER_PATTERNS:
                match = pattern.search(obj)
                if match:
                    result.fail(
                        f'Placeholder text at {path}: "{match.group()}" '
                        f'in "{obj[:80]}"'
                    )
                    return
        elif isinstance(obj, dict):
            for k, v in obj.items():
                _walk(v, f"{path}.{k}" if path else k)
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                _walk(v, f"{path}[{i}]")

    _walk(data)


def validate_min_paragraphs(
    data: dict, result: ValidationResult, *, min_paragraphs: int = 2
) -> None:
    """The cover letter must have at least min_paragraphs paragraphs."""
    paragraphs = data.get("paragraphs", [])
    if len(paragraphs) < min_paragraphs:
        result.fail(
            f"Cover letter has {len(paragraphs)} paragraph(s) (minimum {min_paragraphs})"
        )


# ---------------------------------------------------------------------------
# PDF validators
# ---------------------------------------------------------------------------

def validate_page_count(
    pdf_path: Path, result: ValidationResult, *, max_pages: int = 1
) -> int:
    """Cover letter must fit within max_pages.  Returns the page count."""
    try:
        doc = pymupdf.open(pdf_path)
        page_count = len(doc)
        doc.close()
    except Exception as exc:
        result.fail(f"Cannot open PDF: {exc}")
        return 0
    if page_count > max_pages:
        result.fail(f"Cover letter is {page_count} pages (max {max_pages})")
    return page_count


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def run_all(
    json_path: Path,
    pdf_path: Path | None,
    schema_path: Path | None,
) -> ValidationResult:
    result = ValidationResult()
    prefs = load_preferences().get("cl", {})

    # --- JSON validations ---
    data = validate_json_parseable(json_path, result)
    if data is None:
        return result

    if schema_path and schema_path.exists():
        validate_schema_compliance(data, schema_path, result)

    validate_no_placeholder_text(data, result)
    validate_min_paragraphs(
        data, result,
        min_paragraphs=prefs.get("min_paragraphs", 2),
    )

    # --- PDF validations ---
    if pdf_path and pdf_path.exists():
        if pymupdf is None:
            result.fail(
                "pymupdf package not installed — cannot validate PDF. "
                "Run: pip install pymupdf"
            )
        else:
            validate_page_count(
                pdf_path, result,
                max_pages=prefs.get("max_pages", 1),
            )

    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a generated cover letter")
    parser.add_argument("--json", required=True, help="Path to cl.json")
    parser.add_argument("--pdf", default=None, help="Path to cl.pdf")
    parser.add_argument("--schema", default=None, help="Path to schema.json")
    args = parser.parse_args()

    json_path = Path(args.json)
    pdf_path = Path(args.pdf) if args.pdf else None
    schema_path = Path(args.schema) if args.schema else None

    if not json_path.exists():
        print(f"FAIL\n  - cl.json not found: {json_path}")
        sys.exit(1)

    result = run_all(json_path, pdf_path, schema_path)

    if result.passed:
        print("PASS")
        sys.exit(0)
    else:
        print("FAIL")
        for error in result.errors:
            print(f"  - {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
