#!/usr/bin/env python3
"""Fit a compiled CV to its planned number of pages.

Usage:
  python fit_page.py <build_dir>

Finds the loosest layout that fits \\plannedPages, by compiling main.tex with
different values of the template's fit settings. It never touches the content
or the font sizes.

  - Too long: tightens the settings one step at a time, in ORDER below, each
    down to the minimum that theme/settings.tex gives it.
  - Short: opens up the gaps of LOOSEN a little, and says so when more than
    SHORT_PAGE of the last page is still empty.
  - Already full (at most FULL_LINES lines free): changes nothing.

The result is written to the preamble of main.tex, between two marker lines
that a later run replaces, and main.pdf is compiled with it.

Exit code: 0 when it fits, 1 when it doesn't fit even at the tightest (the
content must be cut; main.tex goes back to the default layout), 2 when the
CV doesn't compile.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

# Which setting gives way first when the CV is too long.
ORDER = [
    "pageMarginX", "pageMarginBottom", "heroHeight", "sectionTopGap", "sectionBottomGap",
    "entryBottomGap", "bulletTopGap", "heroBottomGap", "entryLeading", "bodyLeading",
]
# How far each gap may open when the CV is short, in LOOSE_LEVELS equal steps.
LOOSEN = {"bulletGap": 2.0, "sectionTopGap": 8.0, "entryBottomGap": 5.0}
LOOSE_LEVELS = 8
FULL_LINES = 2.0
SHORT_PAGE = 0.10
PAGE_HEIGHT = 842  # A4, in bp

START = "% Page fit, set by fit_page.py"
END = "% End of page fit"


def read_settings(build):
    """{name: (default, minimum, step)} in bp, from theme/settings.tex."""
    text = (build / "theme" / "settings.tex").read_text(encoding="utf-8")
    pattern = r"\\FitSetting\{\\(\w+)\}\s*\{([\d.]+)bp\}\s*\{([\d.]+)bp\}\s*%\s*([\d.]+)?"
    return {m[1]: (float(m[2]), float(m[3]), float(m[4] or 0)) for m in re.finditer(pattern, text)}


def layouts(settings):
    """Every layout from the loosest to the tightest, and the default's position."""
    loose = []
    for level in range(LOOSE_LEVELS, 0, -1):
        loose.append({
            name: round(settings[name][0] + (top - settings[name][0]) * level / LOOSE_LEVELS, 2)
            for name, top in LOOSEN.items()
        })
    tight, current = [], {}
    for name in ORDER:
        value, minimum, step = settings[name]
        while value > minimum:
            value = max(minimum, round(value - step, 2))
            current = {**current, name: value}
            tight.append(current)
    return loose + [{}] + tight, len(loose)


def apply(main, layout):
    """Write a layout into the preamble of main.tex, replacing the previous one."""
    text = main.read_text(encoding="utf-8")
    text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n", "", text, flags=re.S)
    if layout:
        lines = [f"\\setlength{{\\{name}}}{{{value:g}bp}}" for name, value in layout.items()]
        block = "\n".join([START, *lines, END]) + "\n"
        head, found, body = text.partition("\\begin{document}")
        if not found:
            sys.exit("main.tex has no \\begin{document}")
        text = head + block + found + body
    main.write_text(text, encoding="utf-8")


class CompileError(Exception):
    pass


def compile_cv(build, final=False):
    """Compile once (twice when final, for the banner); return the fit report."""
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error"]
    cmd += ["main.tex"] if final else ["-no-pdf", "main.tex"]
    for _ in range(2 if final else 1):
        # A long print line keeps TeX from wrapping the messages read below.
        try:
            res = subprocess.run(cmd, cwd=build, capture_output=True, text=True, errors="replace",
                                 timeout=180, env={**os.environ, "max_print_line": "1000"})
        except FileNotFoundError:
            raise CompileError("xelatex not found")
        except subprocess.TimeoutExpired:
            raise CompileError("xelatex took more than three minutes")
        if res.returncode:
            bad = [l for l in res.stdout.splitlines() if re.match(r"!|\S+\.tex:\d+:", l)]
            raise CompileError("\n".join(bad[:5]) or res.stdout[-500:])
    log = (build / "main.log").read_text(encoding="utf-8", errors="replace")
    pages = re.search(r"Resume fit: (\d+)\s+page\(s\), (\d+)\s+planned", log)
    if not pages:
        raise CompileError("no 'Resume fit' line in main.log")
    free = re.search(r"(-?[\d.]+)bp\s+free.*?\(about (-?[\d.]+)\s+lines\)", log, re.S)
    over = re.search(r"([\d.]+)\s+lines\s+spilled", log)
    return {
        "pages": int(pages[1]), "planned": int(pages[2]), "fits": int(pages[1]) <= int(pages[2]),
        "free": float(free[2]) if free else 0.0,
        "empty": float(free[1]) / PAGE_HEIGHT if free else 0.0, "over": float(over[1]) if over else 0.0,
    }


def fit(build):
    build = Path(build)
    main = build / "main.tex"
    options, default = layouts(read_settings(build))
    runs = 0

    def attempt(i):
        nonlocal runs
        runs += 1
        apply(main, options[i])
        return compile_cv(build)

    first = attempt(default)
    if first["fits"] and first["free"] <= FULL_LINES:
        best = default
    else:
        # Halve the range between a layout that is too loose and one that fits.
        if first["fits"]:
            too_loose, best = -1, default
        else:
            last = attempt(len(options) - 1)
            if not last["fits"]:
                apply(main, {})
                compile_cv(build, final=True)
                extra = f"{last['over']:g} lines" if last["pages"] == last["planned"] + 1 else "more than a page"
                print(f"DOES NOT FIT: {extra} too long at the tightest layout "
                      f"({first['over']:g} lines at the default one). Cut content, then run this again.")
                return 1
            too_loose, best = default, len(options) - 1
        while best - too_loose > 1:
            middle = (best + too_loose) // 2
            if attempt(middle)["fits"]:
                best = middle
            else:
                too_loose = middle

    apply(main, options[best])
    result = compile_cv(build, final=True)
    settings = read_settings(build)
    changed = ", ".join(f"{n} {settings[n][0]:g} -> {v:g}bp" for n, v in options[best].items())
    kind = "default" if best == default else "tightened" if best > default else "opened up"
    print(f"FITS: {result['pages']} page(s), {result['free']:g} lines free, layout {kind}"
          + (f" ({changed})" if changed else "") + f"; {runs} trial compiles")
    if result["empty"] > SHORT_PAGE:
        print(f"SHORT PAGE: {result['empty']:.0%} of page {result['pages']} is empty. Look in the files for facts "
              "the strongest bullets left out, then for a bullet that earns its place; never pad.")
    if best > default:
        print("The side margins changed, so line breaks moved: run check_cv.py again.")
    return 0


def main():
    if len(sys.argv) != 2 or not (Path(sys.argv[1]) / "main.tex").is_file():
        sys.exit("Usage: python fit_page.py <build_dir>   (the folder that holds main.tex)")
    try:
        sys.exit(fit(sys.argv[1]))
    except CompileError as e:
        print(f"DOES NOT COMPILE: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()
