#!/usr/bin/env python3
"""Check that an experience file leaves nothing silent or ambiguous.

    python check_experience.py <experience.md>

The required sections, facts, work fields, and practice topics are read from
references/experience-template.md, so changing the template changes the check.

Lists: missing sections, facts, work fields, and practice topics; empty values
and leftover placeholders; practice answers outside the allowed words; results
with no comparator; references to work that doesn't exist; and "we" or "our".
Exit code 0 if nothing is listed, 1 otherwise.
"""
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "references" / "experience-template.md"
ANSWERS = {"yes", "no", "unknown", "not asked", "n/a"}
# Sections an achievement, a course, or a degree with no project can do without.
OPTIONAL_WHEN_SMALL = {"Work", "Practices", "Beyond the work"}


def sections(text, level):
    """{heading: body} for the headings of one level."""
    parts = re.split(rf"^{'#' * level} +(.+)$", text, flags=re.M)
    return {h.strip(): b for h, b in zip(parts[1::2], parts[2::2])}


def fields(body):
    """{label: value} for '- **Label:** value', indented lines included."""
    found = re.findall(r"^- \*\*(.+?):\*\*(.*(?:\n(?:[ \t]+.*|[ \t]*(?=\n[ \t])))*)", body, re.M)
    return {label.strip(): value.strip() for label, value in found}


def rows(body):
    """Table rows as lists of cells, without the header."""
    lines = [l.strip() for l in body.splitlines() if l.strip().startswith("|")]
    return [[c.strip() for c in re.split(r"(?<!\\)\|", l.strip("|"))] for l in lines[2:]]


def read_template():
    text = TEMPLATE.read_text(encoding="utf-8")
    form = re.search(r"```markdown\n(.*?)\n```", text, re.S)[1]
    rest = text.replace(form, "")
    top = sections(form, 2)
    names = lambda s: [re.sub(r"\s+", " ", re.sub(r"\(.*?\)", "", x, flags=re.S)).strip(" .\n") for x in s.split(";")]
    by_type = {k: names(v) for k, v in fields(sections(rest, 2)["Facts, by type"]).items()}
    topics = {k: names(v) for k, v in fields(sections(rest, 2)["Topics for the Practices table"]).items()}
    work = next(iter(sections(top["Work"], 3).values()))
    return {
        "sections": list(top), "context": list(fields(top["Context"])), "work": list(fields(work)),
        "facts": by_type, "everyone": topics["Everyone"], "technical": topics["Technical roles, also"],
    }


def check(text):
    form, out = read_template(), []
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    top = sections(text, 2)
    facts = fields(top.get("Facts", ""))

    kind = facts.get("Type", "").lower()
    # The last matching word decides: a "hackathon award" is an award.
    place = {k: max((kind.rfind(w) for w in re.findall(r"[a-z]{3,}", k.lower())), default=-1) for k in form["facts"]}
    kinds = [k for k in sorted(place, key=place.get, reverse=True) if place[k] >= 0]
    if not kinds:
        out.append(f"Facts: Type '{facts.get('Type', '')}' matches none of: " + " / ".join(form["facts"]))
    small = bool(kinds) and kinds[0].startswith(("Achievement", "Education")) and "Work" not in top

    for name in form["sections"]:
        if name not in top and not (small and name in OPTIONAL_WHEN_SMALL):
            out.append(f"Section missing: {name}")
        elif name in top and not top[name].strip():
            out.append(f"Section empty: {name}")

    def need(where, wanted, have):
        missing = [w for w in wanted if w.lower() not in {h.lower() for h in have}]
        if missing:
            out.append(f"{where}: missing {', '.join(missing)}")
        empty = [k for k, v in have.items() if not v]
        if empty:
            out.append(f"{where}: empty {', '.join(empty)} (write no, unknown, not asked, or n/a)")

    if kinds:
        need("Facts", form["facts"][kinds[0]], facts)
    if "Context" in top and not small:
        need("Context", form["context"], fields(top["Context"]))

    work = sections(top.get("Work", ""), 3)
    ids = set()
    for heading, body in work.items():
        found = re.match(r"(W\d+)\b", heading)
        if not found:
            out.append(f"Work heading without an ID (W1, W2...): {heading}")
            continue
        ids.add(found[1])
        if not re.search(r"\(.*(19|20)\d\d.*\)", heading):
            out.append(f"{found[1]}: the heading needs the organization and the dates in brackets")
        have = fields(body)
        need(found[1], form["work"], have)
        for row in rows(have.get("Results", "")):
            if len(row) < 4 or not all(row[:4]):
                out.append(f"{found[1]}: a result with an empty cell: {row[0][:60]}")
    if "Work" in top and not work:
        out.append("Work: no entry (### W1. ...)")

    listed = {r[0] for r in rows(top.get("At a glance", "")) if r}
    if work and listed != ids:
        out.append(f"At a glance lists {', '.join(sorted(listed)) or 'nothing'}, Work has {', '.join(sorted(ids))}")

    practices = {r[0]: r for r in rows(top.get("Practices", "")) if r}
    if "Practices" in top:
        have = {t.lower() for t in practices}
        technical = [t for t in form["technical"] if t.lower() in have]
        wanted = form["everyone"] + (form["technical"] if technical else [])
        missing = [t for t in wanted if t.lower() not in have]
        if missing:
            out.append(f"Practices: missing {', '.join(missing)}")
    for topic, row in practices.items():
        answer = row[1].lower() if len(row) > 1 else ""
        if answer not in ANSWERS:
            out.append(f"Practices: '{topic}' must be answered with one of: {', '.join(sorted(ANSWERS))}")
        elif answer == "yes" and (len(row) < 3 or row[2] in ("", "-")):
            out.append(f"Practices: '{topic}' is a yes with no detail")

    for name in ("Practices", "Skills index"):
        for row in rows(top.get(name, "")):
            unknown = set(re.findall(r"\bW\d+\b", row[-1])) - ids
            if unknown:
                out.append(f"{name}: '{row[0]}' points to {', '.join(sorted(unknown))}, which doesn't exist")
            if name == "Skills index" and not all(row):
                out.append(f"Skills index: empty cell for '{row[0]}'")

    for number, line in enumerate(text.splitlines(), 1):
        if re.search(r"<[A-Za-z][^>]*>|\bTODO\b|\bTBD\b", line):
            out.append(f"Placeholder left: {line.strip()[:80]}")
        # Quoted words are somebody's, not the file's.
        if re.search(r"\b(we|our|ours)\b", re.sub(r'"[^"]*"', "", line), re.I):
            out.append(f"Says 'we' or 'our' (who exactly?): {line.strip()[:80]}")
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    problems = check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("\n".join(f"- {p}" for p in problems) if problems else "OK: complete and unambiguous")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
