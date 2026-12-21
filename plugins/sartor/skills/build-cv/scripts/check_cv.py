#!/usr/bin/env python3
"""Check a compiled CV against the job report.

Usage:
  python check_cv.py <cv.pdf> [--report report.md] [--max-pages N]

Reads the PDF's text layer (what an ATS parser reads) and reports:
  - the page count (over --max-pages, default 1, is an error)
  - each keyword from the report's hard-skills table (Must have and Nice to
    have, plus Expected) found in the CV, found only as one of its
    alternative wordings, found only in part, or missing
  - text-layer problems: joined letters (ligatures), replacement characters,
    and words that come out split by a hyphen
  - leftover placeholders ([X], XX%, TODO, TBD, ??)

A missing Must have is not always wrong: the CV must not claim a skill the
applicant lacks. Each one needs a decision: covered somewhere, or knowingly
left out because there is no evidence for it.

Exit code: 1 on errors (too many pages, placeholders, unreadable text),
otherwise 0.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

PRIORITY_ORDER = ["must have", "nice to have", "expected", "edge"]


def pdf_text(pdf):
    if shutil.which("pdftotext"):
        res = subprocess.run(
            ["pdftotext", "-enc", "UTF-8", str(pdf), "-"],
            capture_output=True, text=True, errors="replace",
        )
        if res.returncode == 0:
            return res.stdout
    try:
        from pypdf import PdfReader

        return "\n".join(p.extract_text() or "" for p in PdfReader(str(pdf)).pages)
    except Exception as e:
        sys.exit(f"Cannot read the PDF text: {e}")


def page_count(pdf):
    try:
        from pypdf import PdfReader

        return len(PdfReader(str(pdf)).pages)
    except Exception:
        pass
    if shutil.which("pdfinfo"):
        out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", out)
        if m:
            return int(m.group(1))
    return None


def norm(s):
    s = s.lower()
    s = s.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    s = re.sub(r"\[s\d+\]", " ", s)
    s = s.replace("-", " ")
    s = re.sub(r"[^\w+#./' ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def contains(text, term):
    term = norm(term)
    if not term:
        return False
    return re.search(r"(?<![\w])" + re.escape(term) + r"(?![\w])", text) is not None


def parse_table(report_text):
    """Rows of the hard-skills table: (id, keyword, priority, alternatives)."""
    rows = []
    header = None
    for line in report_text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = None if not rows else header
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        low = [c.lower() for c in cells]
        if "keyword" in low and "priority" in low:
            header = low
            continue
        if header is None or re.match(r"^[\s:|-]+$", s.replace("|", "")):
            continue
        rec = dict(zip(header, cells))
        kid = re.sub(r"[*\s]", "", rec.get("id", ""))
        kw = rec.get("keyword", "")
        pr = rec.get("priority", "").strip().lower()
        alts = rec.get("also written as", "")
        alts = [a.strip() for a in re.split(r",|;", re.sub(r"\[S\d+\]", "", alts))]
        alts = [a for a in alts if a and a != "-"]
        if kw:
            rows.append((kid, kw, pr, alts))
    return rows


def parts_of(keyword):
    """'Rates, bonds, swaps and derivatives' -> ['rates', 'bonds', 'swaps', 'derivatives']."""
    bits = re.split(r",|\band\b|\bor\b|/|\(|\)", keyword)
    return [b.strip() for b in bits if len(b.strip()) > 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--report", help="the job report, as Markdown")
    ap.add_argument("--max-pages", type=int, default=1)
    args = ap.parse_args()

    errors, warnings = [], []
    raw = pdf_text(args.pdf)
    text = norm(raw)

    pages = page_count(args.pdf)
    print(f"Pages: {pages}")
    if pages and pages > args.max_pages:
        errors.append(f"{pages} pages; the plan allows {args.max_pages}")

    # Text-layer problems an ATS parser would trip on.
    if re.search("[\ufb00-\ufb06]", raw):
        errors.append("Joined letters (ligatures) in the text layer; keyword matching will fail")
    if "\ufffd" in raw:
        errors.append("Replacement characters in the text layer; a glyph did not map to text")
    split = re.findall(r"\b\w{2,}-\n\w{2,}\b", raw)
    if split:
        warnings.append("Words split across lines by a hyphen: " + ", ".join(s.replace("\n", "") for s in split[:5]))

    ph = re.findall(r"\[[^\]]*\b(?:X|XX|N|TBD|TODO)\b[^\]]*\]|\bXX+%?|\bTODO\b|\bTBD\b|\?\?", raw)
    if ph:
        errors.append("Placeholders left in the CV: " + ", ".join(sorted(set(ph))[:8]))

    if args.report:
        rows = parse_table(Path(args.report).read_text(encoding="utf-8"))
        if not rows:
            warnings.append("No hard-skills table found in the report; keyword coverage not checked")
        else:
            print("\nKeyword coverage (report's hard-skills table):")
            rows.sort(key=lambda r: PRIORITY_ORDER.index(r[2]) if r[2] in PRIORITY_ORDER else 9)
            missing_must = []
            for kid, kw, pr, alts in rows:
                if contains(text, kw):
                    status = "found"
                else:
                    hit = next((a for a in alts if contains(text, a)), None)
                    if hit:
                        status = f"found as '{hit}'"
                    else:
                        parts = [p for p in parts_of(kw) if contains(text, p)]
                        status = ("partly: " + ", ".join(parts)) if parts else "MISSING"
                label = pr.capitalize() if pr else "?"
                print(f"  {kid:5} {label:13} {kw}: {status}")
                if status == "MISSING" and pr == "must have":
                    missing_must.append(f"{kw} ({kid})")
            if missing_must:
                warnings.append(
                    "Must-have keywords not in the CV: " + ", ".join(missing_must)
                    + ". Cover each one where the applicant has real evidence; leave it out only if there is none."
                )

    print()
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    if not errors and not warnings:
        print("OK: all checks passed")
    elif not errors:
        print("OK with warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
