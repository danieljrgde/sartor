#!/usr/bin/env python3
"""Check a compiled CV against the job report.

Usage:
  python check_cv.py <cv.pdf> [--report report.md] [--plan plan.md]
                      [--profile profile.md] [--max-pages N]

Reads the PDF's text layer (what an ATS parser reads) and reports:
  - the page count (over --max-pages, default 1, is an error)
  - each keyword from the report's hard-skills table (Must have and Nice to
    have, plus Expected) found in the CV, found only as one of its
    alternative wordings, found only in part, or missing
  - text-layer problems: joined letters (ligatures), replacement characters,
    and words that come out split by a hyphen
  - leftover placeholders ([X], XX%, TODO, TBD, ??)
  - bullet lengths: every bullet that wraps onto a last line less than half
    full, or runs over two lines (needs pdftotext, for the word positions),
    and those that only just pass half, which are often padded
  - bullets with more than three figures
  - from the sections/*.tex next to the PDF: bold (\\kw) that is not a keyword
    of the posting, posting keywords that a bullet has but that are not bold,
    Must have keywords on the CV that no bullet proves,
    and project titles with a note in brackets
  - where each entry starts on the page, and how many bullets it has
  - from the same .tex: opening words used too often, first-person or
    participle openings, more than one pair of brackets or two bold keywords in
    a bullet, the summary's length and stock phrases, national degree codes, and
    the number of skill groups
  - posting keywords repeated in more than three bullets
  - with --profile: job titles and dates that differ from the profile, and
    skills with no project behind them used outside the skills section
  - headings missing from the plan (an error: the CV is written from it)

A missing Must have is not always wrong: the CV must not claim a skill the
applicant lacks. Each one needs a decision: covered somewhere, or knowingly
left out because there is no evidence for it.

Exit code: 1 on errors (too many pages, placeholders, unreadable text),
otherwise 0.
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

PRIORITY_ORDER = ["must have", "nice to have", "expected", "edge"]

# A bullet that wraps should fill at least this share of its last line.
MIN_LAST_LINE = 0.5
MAX_LINES = 2
JUST_PAST_HALF = 0.6
MAX_FIGURES = 3
MAX_KEYWORD_BULLETS = 3
MAX_SHORT_LINES = 1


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


def pdf_words(pdf):
    """Words with positions, as (page, x0, y0, x1, y1, text); None without pdftotext."""
    if not shutil.which("pdftotext"):
        return None
    res = subprocess.run(
        ["pdftotext", "-bbox", "-enc", "UTF-8", str(pdf), "-"],
        capture_output=True, text=True, errors="replace",
    )
    return parse_bbox(res.stdout) if res.returncode == 0 else None


def parse_bbox(xml):
    words, page = [], 0
    pattern = re.compile(
        r'<page\b|<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>'
    )
    for m in pattern.finditer(xml):
        if m.group(1) is None:
            page += 1
        else:
            x0, y0, x1, y1 = (float(m.group(i)) for i in range(1, 5))
            words.append((page, x0, y0, x1, y1, html.unescape(m.group(5))))
    return words


def text_lines(words):
    """Group words into printed lines: [(page, y, [words, left to right])]."""
    lines = []
    for w in sorted(words, key=lambda w: (w[0], (w[2] + w[4]) / 2)):
        y = (w[2] + w[4]) / 2
        if lines and lines[-1][0] == w[0] and abs(lines[-1][1] - y) < 3:
            lines[-1][2].append(w)
        else:
            lines.append((w[0], y, [w]))
    return [(page, y, sorted(ws, key=lambda w: w[1])) for page, y, ws in lines]


def bullet_fill(words):
    """Measure every bullet: [(text, number of lines, share of the last line filled)],
    and the average number of characters on a full line."""
    bullets, lines = [], text_lines(words)
    for i, (page, y, ws) in enumerate(lines):
        if ws[0][5] != "\u2022" or len(ws) < 2:
            continue
        left, rows, last_y = ws[1][1], [ws[1:]], y
        for page2, y2, ws2 in lines[i + 1:]:
            # A wrapped line starts where the bullet's text starts; headings
            # start further left.
            if page2 != page or y2 - last_y > 18 or abs(ws2[0][1] - left) > 2:
                break
            rows.append(ws2)
            last_y = y2
        bullets.append((left, rows))
    if not bullets:
        return [], 0
    right = max(row[-1][3] for _, rows in bullets for row in rows)
    join = lambda row: " ".join(w[5] for w in row)
    out = [
        (" ".join(join(r) for r in rows), len(rows), (rows[-1][-1][3] - left) / (right - left))
        for left, rows in bullets
    ]
    full = [len(join(r)) for _, rows in bullets for r in rows[:-1]]
    return out, round(sum(full) / len(full)) if full else 0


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


def has_any(text, terms):
    """True if any term is in the text, singular or plural."""
    return any(contains(text, f) for t in terms for f in (t, t + "s", re.sub(r"s$", "", t)))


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


SMALL_WORDS = set(
    "a an and as at by for from in of on or the to with "
    "ao com da das de do dos e em na no o os para por um uma "
    "au aux avec d des du en et l la le les pour un une "
    "con del el los y di per und mit von der die das im zur".split()
)


def tex_sources(pdf):
    """The CV's sections/*.tex next to the PDF, comments removed: {name: text}."""
    return {
        f.stem: re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
        for f in sorted((Path(pdf).resolve().parent / "sections").glob("*.tex"))
    }


def braced(tex, start):
    """The text of the {group} whose opening brace is at start."""
    depth = 0
    for i in range(start, len(tex)):
        if tex[i] in "{}" and tex[i - 1] != "\\":
            depth += 1 if tex[i] == "{" else -1
            if depth == 0:
                return tex[start + 1:i]
    return tex[start + 1:]


def plain(tex):
    tex = tex.replace("\\textasciitilde", "~")
    tex = re.sub(r"\\([%&#_$])", r"\1", tex)
    tex = re.sub(r"\\[A-Za-z]+\*?", " ", tex)
    return re.sub(r"\s+", " ", re.sub(r"[{}]", "", tex)).strip()


def stems(s):
    """Word beginnings, without accents: 'experimento' and 'experimentação' match."""
    s = unicodedata.normalize("NFKD", norm(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return {w[:6] for w in s.split() if w not in SMALL_WORDS}


def check_bold(sources, rows, cv=""):
    """Compare \\kw{...} and the bullets with the posting's keywords:
    (bold phrases, warnings). cv is the whole CV's text, normalised."""
    out = []
    bold = [
        (name, plain(braced(tex, m.end() - 1)))
        for name, tex in sources.items() for m in re.finditer(r"\\kw\{", tex)
    ]
    phrases = [b for _, b in bold]
    wanted = [r for r in rows if r[2] in ("must have", "nice to have")]
    known = set().union(*(stems(w) for r in wanted for w in [r[1]] + r[3])) if wanted else set()
    wrong = [b for b in phrases if not stems(b) or not stems(b) <= known]
    if wrong:
        out.append("Bold that is not a keyword of the posting; remove it: " + "; ".join(wrong))
    outside = [b for name, b in bold if name not in ("work-experience", "projects")]
    if outside:
        out.append("Bold outside the bullets; remove it: " + "; ".join(outside))
    seen = [norm(b) for b in phrases]
    twice = sorted({b for b in phrases if seen.count(norm(b)) > 1})
    if twice:
        out.append("Bold more than once; keep the best bullet only: " + "; ".join(twice))
    items = norm(" ".join(
        plain(part) for name in ("work-experience", "projects")
        for part in re.split(r"\\item\b", sources.get(name, ""))[1:]
    ))
    in_bold = " | ".join(seen)
    plain_kw = [
        f"{kw} ({pr})" for _, kw, pr, alts in wanted
        if has_any(items, [kw] + alts)
        and not has_any(in_bold, [kw] + alts)
        # Part of a longer keyword counts: 'maintainable' for 'maintainable software design'.
        and not any(stems(b) and stems(b) <= stems(w) for b in phrases for w in [kw] + alts)
    ]
    unproven = [
        kw for _, kw, pr, alts in rows
        if pr == "must have" and has_any(cv, [kw] + alts)
        and not has_any(items, [kw] + alts)
    ]
    per_bullet = [
        norm(plain(part)) for name in ("work-experience", "projects")
        for part in re.split(r"\\item\b", sources.get(name, ""))[1:]
    ]
    repeated = [(kw, sum(has_any(b, [kw]) for b in per_bullet)) for _, kw, _, _ in rows]
    repeated = [f"{kw} ({n} bullets)" for kw, n in repeated if n > MAX_KEYWORD_BULLETS]
    if repeated:
        out.append(f"Keyword in more than {MAX_KEYWORD_BULLETS} bullets, which reads as stuffing: " + "; ".join(repeated))
    if unproven:
        out.append(
            "Must-have keywords on the CV that no bullet uses: " + "; ".join(unproven)
            + ". Fine if a bullet proves it in other words; otherwise prove it where there is evidence"
        )
    if plain_kw:
        out.append("Posting keywords a bullet has but that are not bold: " + "; ".join(plain_kw))
    return phrases, out


def figures(text):
    """Numbers in a bullet; a range counts once, digits in names (B3, GPT-4o) don't."""
    return re.findall(r"(?<![\w.,-])\d[\d.,]*(?:\s?[-\u2013]\s?\d[\d.,]*)?(?=[%+MKkB]?(?:\W|$))", text)


PLAN_HEADINGS = [
    "Hard filters", "Gaps", "Differentiation vector", "Priorities", "Page plan", "Bold", "Left out",
]
STOCK_PHRASES = [
    "passionate", "results driven", "dynamic", "experienced professional", "proven track record",
    "team player", "self motivated", "go getter", "synergies", "hit the ground running",
    "thrives in", "demonstrated ability", "highly motivated", "detail oriented",
    "strong communicator", "out of the box", "apaixonado", "apaixonada", "proativo", "proativa",
    "orientado a resultados", "orientada a resultados", "passionn\u00e9", "passionn\u00e9e", "dynamique",
]
# First-person verbs or bare participles opening a bullet, by CV language.
WRONG_OPENING = {
    "pt": r"\w+(?:ei|[^aeou]i|u\u00ed)$",
    "es": r"\w+(?:\u00e9|\u00ed)$",
    "fr": r"(?:j'\w+|je|\w*(?:(?<!it)\u00e9|\u00e7u|duit|mis|struit))$",
}


def language(sources):
    """The CV's language, from its section titles: pt, es, fr, or None."""
    titles = " ".join(re.findall(r"\\Section\{([^}]*)\}", " ".join(sources.values()))).lower()
    for code, sign in (("pt", "experi\u00eancia"), ("es", "experiencia"), ("fr", "exp\u00e9rience")):
        if sign in titles:
            return code
    return None


def check_writing(sources):
    """What the .tex shows about openings, brackets, the summary, degrees, and skills."""
    out, openings, entry_twice = [], [], []
    wrong = WRONG_OPENING.get(language(sources))
    for name in ("work-experience", "projects"):
        for entry in re.split(r"\\begin\{(?:Job|Project)\}", sources.get(name, ""))[1:]:
            own = []
            for item in re.split(r"\\item\b", re.split(r"\\end\{(?:Job|Project)\}", entry)[0])[1:]:
                text = plain(item)
                word = re.match(r"[\w'\u2019-]+", text)
                if word:
                    own.append(word[0].lower().replace("\u2019", "'"))
                if text.count("(") > 1:
                    out.append(f"More than one pair of brackets: {text[:70]}...")
                if len(re.findall(r"\\kw\{", item)) > 2:
                    out.append(f"More than two bold keywords: {text[:70]}...")
            entry_twice += sorted({w for w in own if own.count(w) > 1})
            openings += own
    often = sorted({w for w in openings if openings.count(w) > 2})
    if entry_twice:
        out.append("Opening word used twice in one entry: " + ", ".join(entry_twice))
    if often:
        out.append("Opening word used more than twice on the CV: " + ", ".join(often))
    person = sorted({w for w in openings if wrong and re.fullmatch(wrong, w)})
    if person:
        out.append("Bullets should open with an action noun in this language, not: " + ", ".join(person))
    summary = plain(re.sub(r"\\Section\{[^}]*\}", "", sources.get("summary", "")))
    count = len(summary.split())
    if count > 45:
        out.append(f"Summary has {count} words; the limit is 45")
    stock = [s for s in STOCK_PHRASES if contains(norm(summary), s)]
    if stock:
        out.append("Stock phrases in the summary: " + ", ".join(stock))
    if language(sources) != "fr" and re.search(r"bac\s*\+\s*\d", sources.get("education", ""), re.I):
        out.append("'Bac+N' in the education section; give the level the job's country knows")
    groups = len(re.findall(r"\\Skill\{", sources.get("skills", "")))
    if sources.get("skills") and groups != 3:
        out.append(f"{groups} skill groups; the guide asks for three")
    return out


# Month names by their first letters, in the CV languages (accents removed).
MONTHS = [
    ("jan", "ene", "gen"), ("feb", "fev"), ("mar",), ("apr", "abr", "avr"), ("may", "mai", "mag"),
    ("jun", "juin", "giu"), ("jul", "juil", "lug"), ("aug", "ago", "aou"), ("sep", "set"),
    ("oct", "out", "okt", "ott"), ("nov",), ("dec", "dez", "dic"),
]


def month_dates(text):
    """Every 'Month YYYY' in a text, as {(month number, year)}."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    found = set()
    for word, year in re.findall(r"([a-z]{3,})\.?\s+((?:19|20)\d\d)", text):
        # Longest prefix first: 'juin' and 'juil' share their first letters.
        hits = [(len(p), i) for i, names in enumerate(MONTHS, 1) for p in names if word.startswith(p)]
        if hits:
            found.add((max(hits)[1], int(year)))
    return found


def profile_table(profile, heading):
    """The rows of the table under a '## heading' of the profile, as dicts."""
    section = re.search(rf"^##\s+{heading}\s*$(.*?)(?=^##\s|\Z)", profile, re.M | re.S)
    lines = [l.strip() for l in (section[1] if section else "").splitlines() if l.strip().startswith("|")]
    cells = [[c.strip() for c in l.strip("|").split("|")] for l in lines]
    return [dict(zip([c.lower() for c in cells[0]], r)) for r in cells[2:]] if len(cells) > 2 else []


def check_profile(profile, raw, sources):
    """Titles, dates, and unproven skills that don't match the profile."""
    raw = re.sub(r"\s+", " ", raw)  # a title can wrap in the text layer
    out, cv, dates = [], norm(raw), month_dates(raw)
    for job in profile_table(profile, "Jobs"):
        title, label, employer = job.get("official title", ""), job.get("function", "-"), job.get("employer", "")
        if employer and not contains(cv, employer):
            out.append(f"Job missing from the CV: {employer}")
            continue
        if title and not contains(cv, title):
            out.append(f"{employer}: the profile's title is '{title}' (fine if translated to its standard equivalent)")
        shown = re.search(re.escape(title) + r"\s*\(([^)]*)\)", raw) if title else None
        if shown and norm(shown[1]) != norm(label):
            out.append(f"{employer}: the label in brackets is '{shown[1]}', the profile says '{label}'")
        wrong = month_dates(job.get("dates", "")) - dates
        if wrong:
            out.append(f"{employer}: the profile's dates are {job['dates']}, but the CV doesn't show them")
    used = norm(" ".join(plain(sources.get(n, "")) for n in ("summary", "work-experience", "projects")))
    for row in profile_table(profile, "Skills"):
        skill, where = row.get("skill", ""), row.get("used in", "").lower()
        if where == "no project" and contains(used, skill):
            out.append(f"'{skill}' has no project behind it: keep it in the skills section only")
        if where == "not used" and contains(cv, skill):
            out.append(f"'{skill}' is on the CV, but the profile says it was not used")
    return out


def entry_map(words):
    """Where each entry with bullets starts: [(share of the page above it, page, heading, bullets)]."""
    lines, entries = text_lines(words), []
    bottom = max((w[4] for w in words), default=1)
    for i, (page, y, ws) in enumerate(lines):
        if ws[0][5] != "\u2022" or len(ws) < 2:
            continue
        above = lines[i - 1] if i else None
        # A line above that starts left of the bullet text is a heading.
        if above and above[2][0][5] != "\u2022" and above[2][0][1] < ws[1][1] - 2:
            entries.append([above[1] / bottom, page, " ".join(w[5] for w in above[2])[:60], 0])
        if entries:
            entries[-1][3] += 1
    return entries


def missing_headings(plan):
    """Required headings that no short line of the plan starts with."""
    heads = [norm(re.sub(r"^[#*\s-]+", "", l)) for l in plan.splitlines()]
    return [h for h in PLAN_HEADINGS if not any(l.startswith(norm(h)) for l in heads)]


def noted_titles(projects_tex):
    """Project titles that carry a note in brackets."""
    titles = []
    for m in re.finditer(r"\btitle\s*=\s*", projects_tex):
        rest = projects_tex[m.end():]
        titles.append(plain(braced(rest, 0) if rest.startswith("{") else re.split(r"[,\]\n]", rest)[0]))
    return [x for x in titles if re.search(r"\(.*\)", x)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--report", help="the job report, as Markdown")
    ap.add_argument("--plan", help="the plan the CV was written from, as Markdown")
    ap.add_argument("--profile", help="the applicant's profile.md")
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

    words = pdf_words(args.pdf)
    if words is None:
        warnings.append("pdftotext not found: bullet lengths not measured; check them on the page image")
    else:
        bullets, per_line = bullet_fill(words)
        short = [b for b in bullets if b[1] > 1 and b[2] < MIN_LAST_LINE]
        long = [b for b in bullets if b[1] > MAX_LINES]
        print(
            f"Bullets: {len(bullets)}, {len(short)} with a last line under half full"
            + (f"; a full line holds about {per_line} characters" if per_line else "")
        )
        for text_, n, fill in short:
            warnings.append(f"Short last line ({n} lines, last one {fill:.0%} full): {text_[:90]}...")
        if short:
            warnings.append(
                "For the short last lines above: cut to one line, or add a real fact; never pad"
                + (f". {len(short)} is too many: at most {MAX_SHORT_LINES} can stay" if len(short) > MAX_SHORT_LINES else "")
            )
        for text_, n, _ in long:
            warnings.append(f"Bullet runs to {n} lines: {text_[:90]}...")
        edge = [b for b in bullets if b[1] > 1 and MIN_LAST_LINE <= b[2] < JUST_PAST_HALF]
        if edge:
            print("Just past half of the last line; delete any padding: "
                  + "; ".join(f"{b[0][:45]}... ({b[2]:.0%})" for b in edge))
        for text_, _, _ in bullets:
            if len(figures(text_)) > MAX_FIGURES:
                warnings.append(f"{len(figures(text_))} figures in one bullet ({', '.join(figures(text_))}): {text_[:70]}...")

        print("Page map (how far down each entry starts):")
        for share, page, heading, count in entry_map(words):
            print(f"  p{page} {share:4.0%}  {count} bullet{'s' if count != 1 else ' '}  {heading}")

    if args.plan:
        gone = missing_headings(Path(args.plan).read_text(encoding="utf-8"))
        if gone:
            errors.append("The plan has no: " + ", ".join(gone) + ". Finish it, then check the CV against it")

    sources = tex_sources(args.pdf)
    warnings += check_writing(sources)
    if args.profile:
        warnings += check_profile(Path(args.profile).read_text(encoding="utf-8"), raw, sources)
    noted = noted_titles(sources.get("projects", ""))
    if noted:
        warnings.append("Project titles should be the name only, with no note in brackets: " + "; ".join(noted))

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
            if sources:
                phrases, notes = check_bold(sources, rows, text)
                print(f"\nBold ({len(phrases)}): " + ("; ".join(phrases) or "none"))
                warnings += notes
            else:
                warnings.append("No sections/*.tex next to the PDF: bold not checked")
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
