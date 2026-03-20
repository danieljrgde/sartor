"""
CV validation script.

Usage:
    python src/validate_cv/main.py \
        --json  <path/to/cv.json> \
        --pdf   <path/to/cv.pdf> \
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

# Ensure src/ is importable when invoked as `uv run python src/validate_cv/main.py`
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
]


def _prepare_needle(text: str) -> str:
    """Undo XML escaping used in JSON content so the needle matches PDF text."""
    return text.replace("&amp;", "&")


def _count_rendered_lines(page: pymupdf.Page, needle: str) -> int:
    """
    Count how many visual lines *needle* occupies on *page*.

    Uses pymupdf's search_for with quads=True — each quad corresponds to
    one visual line of the match, so len(quads) is the line count.
    Returns 0 if the text is not found.
    """
    if not needle:
        return 0
    quads = page.search_for(_prepare_needle(needle), quads=True)
    return len(quads)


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
    """cv.json must parse without errors."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data
    except json.JSONDecodeError as exc:
        result.fail(f"Invalid JSON: {exc}")
        return None


def validate_schema_compliance(
    data: dict, schema_path: Path, result: ValidationResult
) -> None:
    """cv.json must conform to the CV schema."""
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
    """No template placeholders should remain in cv.json."""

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


def validate_no_empty_sections(data: dict, result: ValidationResult) -> None:
    """Every section must have at least one content item."""
    for i, section in enumerate(data.get("sections", [])):
        title = section.get("title", f"Section {i}")
        content = section.get("content", [])
        if not content:
            result.fail(f'Section "{title}" has no content items')


def validate_work_experience_min_bullets(
    data: dict, result: ValidationResult, *, min_bullets: int = 3
) -> None:
    """Each work experience role must have at least min_bullets bullet points."""
    for section in data.get("sections", []):
        if section.get("type") != "workExperience":
            continue
        for entry in section.get("content", []):
            role = entry.get("role", "?")
            company = entry.get("companyName", "?")
            bullets = entry.get("bulletPoints", [])
            if len(bullets) < min_bullets:
                result.fail(
                    f'"{role} @ {company}" has {len(bullets)} bullet(s) (min {min_bullets})'
                )


def validate_project_bullet_count(
    data: dict, result: ValidationResult, *, exact_bullets: int = 2
) -> None:
    """Each project must have exactly exact_bullets bullet points."""
    for section in data.get("sections", []):
        if section.get("type") != "projects":
            continue
        for entry in section.get("content", []):
            title = entry.get("title", "?")
            bullets = entry.get("bulletPoints", [])
            if len(bullets) != exact_bullets:
                result.fail(
                    f'Project "{title}" has {len(bullets)} bullet(s) (must be exactly {exact_bullets})'
                )


def validate_lexical_diversity(
    data: dict,
    result: ValidationResult,
    *,
    max_global: int = 2,
    allow_repeat_in_role: bool = False,
) -> None:
    """
    Action verb constraints:
    - A verb may appear max *max_global* times globally across all bullets.
    - Unless *allow_repeat_in_role*, a verb must not appear twice within the same role/project.
    """
    action_verbs = [
        "achieved", "administered", "analyzed", "architected", "automated",
        "built", "collaborated", "conducted", "created", "decreased",
        "delivered", "deployed", "designed", "developed", "drove",
        "enabled", "engineered", "established", "executed", "fabricated",
        "facilitated", "grew", "identified", "implemented", "improved",
        "increased", "integrated", "launched", "led", "leveraged",
        "managed", "migrated", "modeled", "optimized", "orchestrated",
        "overhauled", "pioneered", "published", "rebuilt", "redesigned",
        "reduced", "refactored", "resolved", "scaled", "secured",
        "spearheaded", "streamlined", "structured", "transformed",
    ]
    verb_pattern = re.compile(
        r"\b(" + "|".join(action_verbs) + r")\b", re.IGNORECASE
    )

    global_counts: dict[str, int] = {}
    local_verbs: dict[tuple[str, str], set[str]] = {}

    def _process_bullets(
        section_title: str, entry_id: str, bullets: list[str]
    ) -> None:
        key = (section_title, entry_id)
        if key not in local_verbs:
            local_verbs[key] = set()
        for bullet in bullets:
            for match in verb_pattern.finditer(bullet):
                verb = match.group(1).lower()
                global_counts[verb] = global_counts.get(verb, 0) + 1
                if not allow_repeat_in_role and verb in local_verbs[key]:
                    result.fail(
                        f'Verb "{verb}" used twice in "{entry_id}" '
                        f'(section "{section_title}")'
                    )
                local_verbs[key].add(verb)

    for section in data.get("sections", []):
        section_title = section.get("title", "?")
        section_type = section.get("type", "")
        content = section.get("content", [])

        if section_type == "workExperience":
            for entry in content:
                entry_id = f"{entry.get('role', '?')} @ {entry.get('companyName', '?')}"
                _process_bullets(
                    section_title, entry_id, entry.get("bulletPoints", [])
                )
        elif section_type == "projects":
            for entry in content:
                entry_id = entry.get("title", "?")
                _process_bullets(
                    section_title, entry_id, entry.get("bulletPoints", [])
                )

    for verb, count in global_counts.items():
        if count > max_global:
            result.fail(f'Verb "{verb}" used {count} times globally (max {max_global})')


# ---------------------------------------------------------------------------
# PDF validators
# ---------------------------------------------------------------------------

def validate_page_count(
    doc: pymupdf.Document, result: ValidationResult, *, max_pages: int = 1
) -> int:
    """CV must fit within max_pages.  Returns the page count."""
    page_count = len(doc)
    if page_count > max_pages:
        result.fail(f"CV is {page_count} pages (max {max_pages})")
    return page_count


def validate_summary_lines(
    data: dict, page: pymupdf.Page, result: ValidationResult, *, max_lines: int = 3
) -> None:
    """Summary must render in at most max_lines lines in the PDF."""
    summary = data.get("summary", "")
    if not summary:
        return
    line_count = _count_rendered_lines(page, summary)
    if line_count == 0:
        result.fail("Could not locate summary text in PDF to count lines")
    elif line_count > max_lines:
        result.fail(f"Summary occupies {line_count} lines in PDF (max {max_lines})")


def validate_bullet_lines(
    data: dict, page: pymupdf.Page, result: ValidationResult, *, max_lines: int = 2
) -> None:
    """Each bullet point must render in at most max_lines lines in the PDF."""
    for section in data.get("sections", []):
        section_type = section.get("type", "")
        content = section.get("content", [])

        if section_type == "workExperience":
            for entry in content:
                label = f"{entry.get('role', '?')} @ {entry.get('companyName', '?')}"
                for j, bullet in enumerate(entry.get("bulletPoints", [])):
                    line_count = _count_rendered_lines(page, bullet)
                    if line_count > max_lines:
                        result.fail(
                            f'Bullet #{j+1} in "{label}" occupies {line_count} lines '
                            f'in PDF (max {max_lines}): "{bullet[:80]}..."'
                        )
        elif section_type == "projects":
            for entry in content:
                label = entry.get("title", "?")
                for j, bullet in enumerate(entry.get("bulletPoints", [])):
                    line_count = _count_rendered_lines(page, bullet)
                    if line_count > max_lines:
                        result.fail(
                            f'Bullet #{j+1} in project "{label}" occupies {line_count} lines '
                            f'in PDF (max {max_lines}): "{bullet[:80]}..."'
                        )


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def run_all(
    json_path: Path,
    pdf_path: Path | None,
    schema_path: Path | None,
) -> ValidationResult:
    result = ValidationResult()
    prefs = load_preferences().get("cv", {})

    # --- JSON validations ---
    data = validate_json_parseable(json_path, result)
    if data is None:
        return result

    if schema_path and schema_path.exists():
        validate_schema_compliance(data, schema_path, result)

    validate_no_placeholder_text(data, result)
    validate_no_empty_sections(data, result)
    validate_work_experience_min_bullets(
        data, result,
        min_bullets=prefs.get("min_bullets_work_experience", 3),
    )
    validate_project_bullet_count(
        data, result,
        exact_bullets=prefs.get("exact_bullets_projects", 2),
    )
    validate_lexical_diversity(
        data, result,
        max_global=prefs.get("max_verb_repetitions_global", 2),
        allow_repeat_in_role=prefs.get("allow_verb_repeat_in_same_role", False),
    )

    # --- PDF validations ---
    if pdf_path and pdf_path.exists():
        if pymupdf is None:
            result.fail(
                "pymupdf package not installed — cannot validate PDF. "
                "Run: pip install pymupdf"
            )
        else:
            doc = pymupdf.open(pdf_path)
            validate_page_count(
                doc, result,
                max_pages=prefs.get("max_pages", 1),
            )
            page = doc[0]
            validate_summary_lines(
                data, page, result,
                max_lines=prefs.get("max_summary_lines", 3),
            )
            validate_bullet_lines(
                data, page, result,
                max_lines=prefs.get("max_bullet_lines", 2),
            )
            doc.close()

    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a generated CV")
    parser.add_argument("--json", required=True, help="Path to cv.json")
    parser.add_argument("--pdf", default=None, help="Path to cv.pdf")
    parser.add_argument("--schema", default=None, help="Path to schema.json")
    args = parser.parse_args()

    json_path = Path(args.json)
    pdf_path = Path(args.pdf) if args.pdf else None
    schema_path = Path(args.schema) if args.schema else None

    if not json_path.exists():
        print(f"FAIL\n  - cv.json not found: {json_path}")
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
