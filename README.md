# Sartor

A Claude plugin that turns a job posting into a CV tailored to it. Paste a job
description or a link, answer a few questions, and get a one-page PDF back in
the chat.

Every claim on the CV comes from your own experience files (your *archive*):
Sartor reorders, reframes, and cuts, but never invents a skill, a number, or a
title.

## How it works

```
                 job posting (text or URL)
                            │
                            ▼
┌───────────────────── sartor ─────────────────────┐
│                                                  │
│  analyze-job ──► report.md                       │
│   what the role needs, keywords, how the CV      │
│   should read, competition, differentiators      │
│                     │                            │
│                     ▼                            │
│  build-cv ◄── your archive (experience files)    │
│   plan ─► questions ─► LaTeX ─► compile ─► check │
│                     │                            │
└─────────────────────┼────────────────────────────┘
                      ▼
             <First> <Last> CV <Company>.pdf
```

1. **The job first.** `analyze-job` reads the posting closely, before looking at
   you: the role archetype, the hard filters (years, degree, languages, work
   authorization), the five priorities with what counts as strong and weak
   evidence for each, the keywords, how bullets should be written for this
   reader, and who the median applicant is.
2. **Then your archive.** `build-cv` inventories all your files, not just your
   last CV, and maps your best evidence to each priority. A thesis or side
   project often proves a role's needs better than what is on your current CV.
3. **One round of questions.** At most about eight: missing numbers or
   comparators, must-have skills your files never mention, unclear hard filters,
   and a warning if the fit is poor.
4. **The CV.** Written straight into a LaTeX template, compiled with XeLaTeX,
   fitted to the page, checked for keyword coverage and text-layer problems, and
   sent as a PDF.
5. **The archive grows.** Anything new you said (a number, a confirmed skill, a
   task) is offered back into your files, so the next CV doesn't ask again.

## The skills

| Skill | What it does | Use it when |
|---|---|---|
| `sartor` | Runs the whole chain: job report, then CV | You paste a job posting or link, or ask for a CV for a job |
| `analyze-job` | Writes the job report only | You want the analysis without a CV |
| `build-cv` | Builds the CV from an existing report | You already have a report |
| `add-experience` | Interviews you about one experience and writes its archive file | You want to add or deepen a job, project, thesis, or course |

## Install

### claude.ai (or the Claude desktop app)

1. Zip the plugin folder, not the repository root and not the `plugins/`
   folder:

   ```bash
   cd plugins && zip -r ../sartor.zip sartor -x '*.DS_Store'
   ```

   The zip must have `sartor/.claude-plugin/plugin.json` at its top.
2. Go to **Customize → Plugins → Add → Upload plugin** and pick `sartor.zip`.
3. Turn on **code execution** in your settings: the skills compile the CV in the
   code execution sandbox.
4. Re-upload the zip after every change to the skills.

### Claude Code

In a Claude Code session, add this repository as a marketplace and install
the plugin from it:

```
/plugin marketplace add /path/to/sartor
/plugin install sartor@sartor
```

Or push the repository to GitHub and add it with
`/plugin marketplace add <owner>/<repo>`, so updates come from git.

### Requirements for compiling

The environment that runs `build-cv` needs:

- **XeLaTeX** (`texlive-xetex`, `texlive-latex-extra`,
  `texlive-fonts-recommended`, `texlive-pictures`), ideally with `latexmk`;
- **Carlito** (`fonts-crosextra-carlito`) as a free stand-in for Calibri; the CV
  still compiles without it, in a fallback font;
- **poppler-utils** (`pdftoppm`, `pdfinfo`, `pdftotext`) to render and check the
  PDF, or at least `pypdf` for the check script.

The skill installs what is missing when it can (`apt-get`, `pip`). Font Awesome 5
is bundled in `build-cv/assets/vendor/`.

## Set up your archive

The archive is your experience files. Its quality caps the quality of every CV:
a fact that isn't in the archive can't reach a CV.

- **In a Claude project:** add your files to the project: old CVs, experience
  notes, project reports, thesis, anything about your professional life. Project
  files are read-only to Claude, so when Sartor offers to update the archive, it
  sends you the updated files to replace in the project.
- **In Claude Code:** keep them in a folder and tell Sartor where; it edits them
  in place after you agree.

The best way to build it is `add-experience`, one experience at a time. It asks
for sources first (reports, code, slides, papers, reviews), reads them, then
interviews you in short rounds on what you did, with what, at what scale, and
with what result, and writes one Markdown file per experience. The format is in
[`experience-template.md`](plugins/sartor/skills/add-experience/references/experience-template.md):
facts rather than CV wording, every number with its comparator, your actual
part in the work, what is confidential, and what is still unknown.

Start with your two most recent roles and anything substantial that isn't on
your current CV (a thesis, a side project).

## Using it

```
Add my internship at Acme to my archive. Here's the final report I wrote.
```

```
https://www.linkedin.com/jobs/view/1234567890
```

```
<pasted job description>
```

```
Just analyze this posting, no CV: <posting>
```

After the PDF arrives you can ask for changes ("lead with the thesis",
"drop the projects section", "make the summary bolder"). Sartor edits the
LaTeX, recompiles, and sends a new PDF; changes can reorder, reword, or cut, never
invent.

If a link won't load (LinkedIn often needs a login), Sartor says so and asks you
to paste the text.

## Principles

- **Truth first.** Every claim traces back to your files or your answers in the
  chat. Numbers are never estimated, skills are never added without your
  confirmation, and official job titles never change (a functional label in
  brackets, like "Analyst II (Data Engineering)", is the only addition).
- **Archive, not old CV.** Your current CV is one source among many, written for
  another job. The CV is rebuilt from the archive for each role.
- **The job before the applicant.** The report is written without looking at
  your experience, so the analysis isn't bent toward what you happen to have.
- **The posting is the evidence.** No web research: the report works from the
  posting itself plus general knowledge, marked as inferred.
- **Ask once.** One round of questions per CV, the ones that change it most
  first.
- **Beat the median applicant.** The summary and the first bullet of your latest
  role carry what sets you apart, not a career history.

## Customizing

| To change | Edit |
|---|---|
| The CV's look (layout, fonts, colors) | `build-cv/assets/template/` (`resume.cls`, `theme/`, `components/`) |
| How much fits on a page | `build-cv/assets/template/theme/settings.tex` (defaults and minimums) |
| Bullet, summary, skills, and bold rules | `build-cv/references/writing-guide.md` |
| Worked examples of the rules | `build-cv/references/examples.md` |
| How the page is fitted when it overflows | `build-cv/references/overflow-guidelines.md` |
| What the job report contains | `analyze-job/references/report-template.md` |
| How emphasis and vocabulary are judged | `analyze-job/references/emphasis-and-wording.md` |
| The archive file format and interview | `add-experience/references/` |

All paths are under `plugins/sartor/skills/`. The template's `sections/*.tex`
hold fictional placeholder content ("Alex Martin"); the skill replaces all of it.

## Repository layout

```
.claude-plugin/
  marketplace.json            marketplace entry (for git-based installs)
plugins/sartor/
  .claude-plugin/plugin.json  plugin manifest
  skills/
    sartor/                   the orchestrator
    analyze-job/              job report
      references/             report template, emphasis rubric, example report
    build-cv/                 the CV
      references/             writing guide, examples, LaTeX guide, overflow guide
      scripts/check_cv.py     page count, keyword coverage, ATS text-layer checks
      assets/template/        the LaTeX résumé class and sections
      assets/vendor/          bundled Font Awesome 5
    add-experience/           archive interviews
      references/             file template, interview guide, sources guide
```

## Limitations

- One page by default; two only for senior profiles with enough relevant
  material.
- `sartor` reads its sibling skills by relative path (`../analyze-job/`). If an
  environment copies each skill on its own, it searches for them by name, and
  says so if one isn't installed.
- The report has no web research, so for an unknown company with a vague
  posting, its judgment of emphasis is marked lower confidence.
- The CV is only as good as the archive.
