# LaTeX guide

The template lives in `assets/template/`. It is a one-column, ATS-friendly
résumé class compiled with XeLaTeX. Write content only in `main.tex` and
`sections/*.tex`. Never edit `resume.cls`, `components/`, or `theme/`. The
sizes that decide how much fits on a page are **fit settings**, overridden only
in the preamble of `main.tex` (see "Fit settings").

The files in `sections/` hold fictional placeholder content ("Alex Martin").
They show how each macro is used; replace every line. All content comes from the
applicant's files and answers.

## Files

- `main.tex`: the document. Its preamble holds the fit-setting overrides; its
  body lists the sections with `\input`, in order. Reorder or remove `\input` lines
  to change the section order.
- `sections/hero.tex`: name, role line, photo, contacts.
- `sections/summary.tex`: the summary paragraph.
- `sections/work-experience.tex`, `sections/projects.tex`,
  `sections/education.tex`, `sections/skills.tex`.
- `assets/`: create it and put the applicant's photo there (for example
  `assets/photo.png`) only when the CV uses a photo. The template ships with
  none.

## Macros

```latex
\begin{Hero}[name=First Last, role={Data Scientist}, photo=photo]
  \Contact[icon=\faMapMarker*]{Paris, FR}
  \Contact[icon=\faEnvelope, link=mailto:me@example.com]{me@example.com}
  \Contact[icon=\faLinkedin, link=https://linkedin.com/in/me]{me}
\end{Hero}

\Section{Work Experience}   % written in normal case, printed in capitals

\begin{Job}[title=Data Scientist, company=Acme, type=Full-time,
            location={Paris, FR}, dates=Mar 2025 - Mar 2026]
  \item ...
\end{Job}

\begin{Project}[title=Project name, link=https://..., dates=Jul 2022]
  \item ...
\end{Project}

\Degree[school=School, name={MSc, Statistics}, dates=2020 - 2022]

\Skill{Technical Stack}{Python (pandas, NumPy), SQL, Git.}

\kw{data-quality monitoring}   % a keyword in bold, inside a bullet or the summary
```

- Optional keys can be left out: `company`, `type`, `location` (Job), `link`
  (Project, Contact), `role` and `photo` (Hero), `icon` (Contact).
- The summary is a plain paragraph inside `{\bodyFont ... \par}`, as in the
  sample.
- Dates use the sample's style: "Mar 2025 - Mar 2026", "2020 - 2022".
- Bold keywords and key results with `\kw{...}`, never `\textbf`: the template
  counts them in the log, and `\renewcommand{\keywordFont}{}` in the preamble
  turns them all to plain text at once.

## Fit settings

Every size that decides how much fits on a page is defined in one place,
`theme/settings.tex`, with its default, minimum, and step: the margins, the
body and entry line heights, the gaps around sections, entries, bullets, and
the banner, and the banner height. Override them in the preamble of `main.tex`:

```latex
\renewcommand{\plannedPages}{1}       % 1 or 2: the fit report checks it
\setlength{\pageMarginX}{17bp}        % only when the overflow guidelines say so
```

Set `\plannedPages` before the first compile and leave the rest at their
defaults. A value below a setting's minimum is raised to it, with a warning.
Never call `\geometry` or redefine the font commands directly.

## Pitfalls

- **Commas and equals signs inside a key's value need braces**, because the keys
  are comma-separated: `location={Paris, FR}`, `name={M2 (Bac+5), Finance}`.
- **Escape special characters** in text: `\&`, `\%`, `\$`, `\#`, `\_`, `\{`, `\}`.
  Use `\textasciitilde` for ~ ("\textasciitilde 2M"), `\textasciicircum` for ^,
  and `\textbackslash` for \. In URLs inside `link=...`, `%`, `#`, and `_` need
  escaping too (or the value needs braces and `\%`).
- Accented and typographic characters (é, ’, “ ”, –, α) can be typed directly:
  XeLaTeX reads UTF-8.
- Don't add tables, columns, text boxes, or images of text: the template is
  built for ATS parsers, and those break the reading order.
- Don't use `\\` or `\newline` inside bullets to force breaks; reword instead.

## Compiling

Run these commands yourself, from the build folder. The PDF comes from XeLaTeX
compiling the .tex you wrote; nothing else generates it.

**Once, before the first compile**, make sure the template's dependencies exist:

```bash
cd <build_dir>
# Icons: the template needs fontawesome5. If TeX lacks it, use the bundled copy.
kpsewhich fontawesome5.sty || cp <skill>/assets/vendor/fontawesome5/* .
# Font: the template uses Calibri, or Carlito as a free stand-in.
fc-list : family | grep -qiE 'carlito|calibri' || apt-get install -y fonts-crosextra-carlito
# PDF tools: pdfinfo (page count), pdftoppm (page images for the visual
# check), pdftotext (what check_cv.py reads, with pypdf as its fallback).
command -v pdftoppm >/dev/null || apt-get install -y poppler-utils
command -v pdftotext >/dev/null || python3 -c 'import pypdf' 2>/dev/null || pip install pypdf
```

If poppler-utils can't be installed, `check_cv.py` still works with pypdf, but
the pages can't be rendered: say in the delivery message that the layout
wasn't checked visually, and rely on the log's fit report.

If Carlito can't be installed, the template still compiles in Latin Modern and
logs a warning; the layout will differ, so check the page fit, and tell the user
the PDF uses a fallback font.

If `xelatex` itself is missing, try
`apt-get install -y texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-pictures`.
If that fails too, tell the user the PDF can't be compiled here.

**Compile** (the banner uses `remember picture`, which needs two passes;
latexmk does them for you):

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
# without latexmk: run this twice
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

**Read the result:**

```bash
pdfinfo main.pdf | grep Pages                       # page count
grep -E '^!|\.tex:[0-9]+:' -A3 main.log             # errors
grep -A3 'Class resume Warning' main.log            # the template's layout warnings
grep -E 'Overfull \\hbox|Missing character' main.log
grep -nE '[^\\]%' sections/*.tex                     # an unescaped % silently drops the rest of its line
grep 'Resume fit' main.log                          # pages vs plan, free space at the bottom, keywords
pdftoppm -png -r 110 main.pdf preview               # preview-1.png, ...: look at every page
```

The template reports its own fit at the end of every run:

```
Resume fit: 1 page(s), 1 planned
Resume fit: 23.9bp free at the bottom of page 1 (about 2.1 lines)
Resume fit: 8 keywords
```

When the CV runs past `\plannedPages`, a "Class resume Warning" says how many
lines spilled onto the extra page instead.

TeX wraps log lines at 79 characters, so a warning can continue on the next
line, sometimes mid-word.

### Warnings and what to do

- **"Entry heading and dates do not fit on one line"**: shorten the job title
  line (drop `type` or shorten `location`) or the project title.
- **"Hero role/contact line ... fits"**: shorten the role line or drop the least
  useful contact.
- **"Skill category wider than \skillLabelWidth"**: shorten the category name.
- **Overfull line**: a long unbreakable word or URL; reword or shorten.
- **Missing character**: a glyph the font lacks; replace the character.
- **"The CV runs to N pages, but M are planned"**: follow the overflow
  guidelines.
- **"\<setting> is below its minimum"**: the value was raised to the minimum;
  that setting can't tighten further.
- **Compilation error**: read the error lines in `main.log`; most are an
  unescaped special character or a comma inside an unbraced key value.

## Fitting the page

**When the CV runs over its planned pages**, follow
`references/overflow-guidelines.md`: compute the space needed, take it from
the fit settings in one jump, fine-tune step by step, and cut content only if
that isn't enough. Never change font sizes, colors, or fonts.

**When the page is short** instead, add content first: the next most relevant
bullet, project, or detail the applicant's files support. Never pad with
material that serves no priority. If relevant material runs out and the page
still has more than about two lines free at the bottom ("Resume fit: free"),
spread what is there with modest settings:

```latex
\setlength{\bulletGap}{1.5bp}        % up to 2bp
\setlength{\sectionTopGap}{7bp}      % up to 8bp
\setlength{\entryBottomGap}{4.5bp}   % up to 5bp
```

Never increase the font size to fill a page.
