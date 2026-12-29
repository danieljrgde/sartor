# Sartor

A Claude plugin that turns a job posting into a CV tailored to it. Paste a job
description or a link, answer a few questions, and get back, in the chat, a
one-page PDF along with the job report and the plan behind the CV.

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
   <First> <Last> CV <Company>.pdf      the CV
   <Company> CV plan.md                 why each choice was made
   <Company> job report.md              what the role needs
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
   sent as a PDF, with two companion files:
   - **the job report**: what the role needs, the keywords, how the CV should
     read, and who you are competing with;
   - **the plan**: how your evidence maps to each priority, the hard filters
     you meet, your differentiators, what each bullet is meant to prove, and
     what was left out or cut, and why.
5. **The archive grows.** Anything new you said (a number, a confirmed skill, a
   task) is offered back into your files, so the next CV doesn't ask again.

## The skills

| Skill | What it does | Use it when |
|---|---|---|
| `sartor` | Runs the whole chain: job report, then CV | You paste a job posting or link, or ask for a CV for a job |
| `analyze-job` | Writes the job report only | You want the analysis without a CV |
| `build-cv` | Builds the CV from an existing report | You already have a report |
| `add-experience` | Interviews you about one experience, by voice or in writing, and writes its archive file | You want to add or deepen a job, project, degree, publication, award, or course |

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

The best way to build it is `add-experience`, one experience at a time:

1. In a text chat, say which experience you want to add and attach what you have
   (reports, code, slides, papers, reviews, certificates).
2. Claude reads it all and posts an interview sheet: what it knows, and what it
   will ask.
3. Tap the voice icon in the same chat and say "start", or answer in writing. It
   goes from the general to the detailed: facts, context, everything you worked
   on, each piece in depth, how you worked, and everything around it.
4. Go back to text and say "write the file". Check the names and numbers it lists,
   then add the file to your archive.

The result is long on purpose: it is what every future CV searches. Every topic
has an answer, even if it is `no`, `unknown`, or `not asked`, so nothing has to
be guessed later. The format is in
[`experience-template.md`](plugins/sartor/skills/add-experience/references/experience-template.md),
with a [finished example](plugins/sartor/skills/add-experience/references/example-experience.md).

One more file, `profile.md`, holds what must be the same on every CV: contact
details, official titles and dates, degrees, confirmed skills, which clients may
be named, and preferences such as the photo. The first CV drafts it for you;
check the lines marked "to confirm" and add it to your archive. The format is in
[`profile-template.md`](plugins/sartor/skills/build-cv/references/profile-template.md).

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

After the files arrive you can ask for changes ("lead with the thesis",
"drop the projects section", "make the summary bolder"). Sartor edits the
LaTeX, recompiles, and sends a new PDF (and the plan again if the change altered
it); changes can reorder, reword, or cut, never invent. The plan is the best
place to see why something is or isn't on the CV before asking.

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
- **Readable first.** Every bullet starts as one plain sentence (what was needed,
  what you did, what changed) and must make sense to a stranger at first read.
  Keywords and numbers go in only where the sentence still reads naturally.
- **Native, not translated.** Each CV follows the conventions of its language and
  country, and keeps the English terms people there use at work.
- **Ask once.** One round of questions per CV, the ones that change it most
  first.
- **Fewer, stronger bullets.** Each one has to prove something the job asks for.
  A page with some white space beats one filled with weak bullets.
- **Beat the median applicant.** The summary and the first bullet of the first
  job on the page carry what sets you apart, not a career history.

## Customizing

| To change | Edit |
|---|---|
| The CV's look (layout, fonts, colors) | `build-cv/assets/template/` (`resume.cls`, `theme/`, `components/`) |
| How much fits on a page | `build-cv/assets/template/theme/settings.tex` (defaults and minimums) |
| Bullet, summary, skills, and bold rules | `build-cv/references/writing-guide.md` |
| How a CV reads in each language, and which terms stay in English | `build-cv/references/language-conventions.md` |
| Worked examples of the rules | `build-cv/references/examples.md` |
| How the page is fitted (which setting gives way first) | `build-cv/scripts/fit_page.py` |
| What is checked automatically, and the limits | `build-cv/scripts/check_cv.py` |
| What the job report contains | `analyze-job/references/report-template.md` |
| How emphasis and vocabulary are judged | `analyze-job/references/emphasis-and-wording.md` |
| The archive file format (the check follows it) | `add-experience/references/experience-template.md` |
| How the interview runs | `add-experience/references/interview-guide.md` |
| What it asks, by kind of role and experience | `add-experience/references/question-bank.md` |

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
      references/             writing, language, and LaTeX guides, examples
      scripts/fit_page.py     finds the loosest layout that fits the page
      scripts/check_cv.py     lengths, keywords, bold, plan, profile, ATS checks
      assets/template/        the LaTeX résumé class and sections
      assets/vendor/          bundled Font Awesome 5
    add-experience/           archive interviews
      references/             file template and example, interview guide, question
                              bank, sources guide
      scripts/check_experience.py  finds gaps and ambiguity in an archive file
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
