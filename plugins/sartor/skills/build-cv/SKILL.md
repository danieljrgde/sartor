---
name: build-cv
description: >-
  Builds a CV tailored to one job as a PDF, from the user's LaTeX template, by
  crossing the job report (from analyze-job) with the
  applicant's experience, education, and project files. Writes the
  .tex directly and compiles it with XeLaTeX. Use when a job report
  already exists and the user asks to build, write, or tailor a CV from it.
  For a job posting with no report yet, the sartor skill runs the whole chain.
---

# Build CV

Acts as a senior recruiter who writes the applicant's CV for one job. Reads the
job report, finds the applicant's best evidence for what the role needs
in their own files, writes the CV straight into the LaTeX template, compiles it,
and delivers the PDF.

This is the second step of a chain. The first step (analyze-job)
analyzed the job; this one decides what to say about the applicant and how.

## Inputs

- **The job report.** In the chat, attached, or among the files. If
  there is none, say so and ask for it, or offer to run analyze-job
  first. Write a CV from the posting alone only if the user insists, and say the
  tailoring will be weaker.
- **The job posting**, if available: the report quotes it, but the posting's
  exact wording helps.
- **The applicant's files** (their archive): work experience, education,
  projects, publications, skills, older CVs, anything about their professional
  life. In a Claude project, these are the project files; in Claude Code, the
  folder the user keeps them in (ask once if it isn't clear). Read all of them;
  evidence often hides in files that look unrelated. Files written by
  add-experience follow its template: their "Confidential" line says what must
  stay off the CV, and their "Open questions" are good candidates for step 4.
- **The template** in `assets/template/` (see `references/latex-guide.md`).

## Truth rules

These override everything else, including the report.

- Every claim on the CV must trace back to the applicant's files or to their
  answers in this chat. Reword, reorder, merge, split, and cut freely; never
  invent.
- Never invent or estimate a number. When a figure would make a bullet stronger
  and the files don't have it, ask (step 4). If the applicant doesn't know it,
  leave the number out.
- Never add a skill, tool, or keyword the applicant has no evidence for, unless
  they confirm it in this chat. For each Must have keyword the files never
  mention (and Nice to have ones when the role has few Must haves), ask them
  (step 4): they may know it without having used it at work. A confirmed keyword goes in the skills section only; it enters a
  bullet only if they also describe real work that used it. An unconfirmed one
  stays off the CV, which can surface honest adjacent evidence instead.
- Keep job titles, employers, dates, degrees, and schools exactly as in the
  files. The one allowed addition to a title is a functional label in brackets
  after it, when the official title hides the function (see "Job titles" in the
  writing guide); the official title itself never changes. Scope words ("led",
  "owned", "built") must match what the files show.
- If two files disagree on a fact that would appear on the CV (dates, title,
  degree), ask before using it.
- Nothing a file marks as confidential reaches the CV.
- The template's `sections/*.tex` hold fictional placeholder content ("Alex
  Martin"): a formatting example only. Replace all of it; none of it may reach
  the CV.

## Process

1. **Read the report.** Note the hard filters, the emphasis and vocabulary, the
   calibration (language and market, quantification, density), level
   signals, priorities with their strong and weak evidence, the hard-skills
   table, Foreground / cut, the differentiators, the archive-audit prompts, and
   the biggest risk.
   `references/writing-guide.md` maps each part of the report to its use.

2. **Inventory the applicant's files.** List every job, project, degree,
   publication, thesis, course with real output, and other item, with what was
   done, with which tools, and every number the files give. An old CV is one
   source among these, not the draft to edit: the best material for this role
   is often in the files but not on any CV.

3. **Map evidence to the report.** In a scratch file, `plan.md`, in the
   temporary directory that will also hold the build folder (never
   delivered), for each priority (P1-P5), Must have keyword,
   and differentiator, write the applicant's best evidence and whether it is
   strong, weak (by the report's definitions), or absent. Run the report's
   archive-audit prompts against the files. Sort every item by fit (direct,
   adjacent, tangential; see "Choosing the material" in the writing guide).
   Then add, still in the plan:
   - **Hard filters:** for each one in the report's header, met, not met, or
     unclear from the files.
   - **Differentiation vector:** in one or two lines, the applicant's one or
     two genuine differentiators against the report's median applicant. Start
     from the report's differentiators (D1...), but the applicant's real edge
     may be something the report couldn't know about (a rare combination of
     domains, an unusual project); if so, name it. This line drives the
     summary's second sentence and the first bullet of the most recent role.
     If nothing qualifies, write "none" and say so in the delivery message.
   - **Page plan:** section order, which entries, how many bullets each, what
     each bullet proves, which keywords it carries, and whether it is a
     Differentiator or a Proof of Competence (see "Differentiator or proof of
     competence" in the writing guide), checking the required mix.

4. **Ask once, then wait.** Collect, in one message, what only the applicant
   can answer, at most about eight questions in all, the ones that change the
   CV most first (the fit and missing Must haves, then the biggest numbers).
   Leave out anything that would only polish a minor bullet. Candidates:
   - numbers that would materially strengthen a planned bullet ("How many
     datasets did you onboard at your last job?"), or the comparator a number
     needs ("Reduced it from what?");
   - each Must have keyword from the report's hard-skills table that the files
     never mention, and Nice to have ones only when the report lists about
     three Must haves or fewer, as a multiple-choice question (with the
     question tool when there is one, otherwise in plain text):

     > The role asks for SQL (Must have), but your files never mention it.
     > Should I add it to your skills section?
     > Yes / No / Other (for example, where you used it)

     Yes puts it in the skills section; No leaves it out; Other follows what
     they say, and if they describe real work with it, it can go in a bullet
     too;
   - top priorities with no evidence in the files ("The role's top priority is
     vendor data onboarding; nothing in your files shows it. Have you done it,
     and where?");
   - facts the files disagree on, and hard filters the files leave unclear
     (a language level, work authorization);
   - **the fit, when it is poor:** a strict hard filter the applicant doesn't
     meet, or two or more of the top three priorities with no evidence at all.
     Say it in one or two plain sentences first, before the questions (no
     better wording fixes a missing filter), and ask whether to go on with the
     CV. A soft filter not met is only worth a line.
   Number the questions and say that "don't know" or "no" is a fine answer.
   Don't write the CV until they reply. (The only later question is the
   archive update in step 9.) If the plan needs nothing from them, skip this
   step.

5. **Write the CV.** Copy the template into a new build folder in a temporary
   or scratch directory, never among the applicant's files
   (`cp -r <skill>/assets/template <build_dir>`, with `<build_dir>` not yet
   existing, so the copy creates it), then write `main.tex` and the
   files in `sections/` directly, following `references/writing-guide.md`
   (with its `references/examples.md`) and `references/latex-guide.md`,
   including the light bold (`\kw{...}`) on keywords and key results the
   writing guide describes. Set `\plannedPages` in
   the preamble of `main.tex` to the planned page count, and leave the other
   fit settings at their defaults. Apply the answers: use the numbers given and
   drop the ones they didn't have. No intermediate format: write the .tex
   itself.

6. **Compile and fix.** Write the first version with the template's original
   layout. Compile with XeLaTeX yourself, using the commands in
   the "Compiling" part of `references/latex-guide.md`. Fix every error and
   warning in the log, and recompile. Then render the pages to images, look at
   them, and fix what the log can't show: bullets with one or two
   words on their last line, a page that overflows or leaves more than about 8%
   empty at the bottom, a cramped or unbalanced section. Fix short last lines
   before anything else: they often cause a small overflow on their own. Only if
   the result still has more pages than planned, follow
   `references/overflow-guidelines.md`: it computes the space needed, takes it
   from the fit settings in one jump, fine-tunes near the boundary, and gives
   back any excess so the page ends full. It cuts a bullet only as a last
   resort, without asking, and the cut is named in the delivery message. If
   the page is short, see "Fitting the page" in the latex guide; never pad
   with bullets that serve no priority. Repeat until it is clean.

7. **Check against the report.** Save the report as Markdown in the build folder
   if it isn't a file already, and run
   `python scripts/check_cv.py <build_dir>/main.pdf --report <report.md> --max-pages <1 or 2>`.
   Fix errors. For each Must have it reports missing, either cover it where the
   applicant has evidence or confirm there is none. Then do the final review in
   the writing guide: read the page as the report's first reader.

8. **Send the PDF in the chat.** Rename a copy of `main.pdf` to
   `<First> <Last> CV <Company>.pdf`, using only letters, digits, spaces, dots,
   hyphens, and underscores, and send it in the chat as a file the user can
   open and download, with the environment's file-sharing tool. Copy it only
   where that tool requires (in claude.ai, `/mnt/user-data/outputs/`), never
   among the applicant's files or into a folder of your own choosing. Don't
   share the .tex or the plan. In the reply, give one or two sentences: what
   the CV leads with, any Must have or hard filter left uncovered for lack of
   evidence, any bullet cut to fit the page, and any problem no bullet can fix (recent roles in an unrelated
   domain, a career story that drifts away from this role, no differentiator),
   which belongs in the cover letter or interview.

9. **Offer to update the archive.** If the applicant's answers in this chat
   added anything the files don't have (a number, a comparator, a confirmed
   skill and where it was used, a task, a whole experience), list each addition
   in a few words and ask once, as a multiple-choice question (Yes / No /
   Other), whether to add them to their files, so the next CV doesn't ask
   again. Only what they said, in their meaning; never your CV wording.
   - **Yes:** if the files can be edited here (Claude Code, a writable
     folder), add each fact to the file it belongs to, in that file's style,
     and remove any open question it answers. Show what changed. For a whole
     experience the files don't have, write a short file following
     add-experience's template (`../add-experience/references/experience-template.md`;
     if that path doesn't exist, find `experience-template.md` by name)
     with only what was said here, and suggest running add-experience on it
     later to go deeper. If they can't (a Claude project's files are read-only),
     send the updated files in the chat for the user to replace in the project.
   - **No:** change nothing.
   - **Other:** follow what they say.
   Skip this step if nothing new came up.

## Script

The PDF is always produced by running `xelatex` (or `latexmk -xelatex`) on the
.tex you wrote; no script generates it. The one script only checks the result:

- `scripts/check_cv.py <pdf> --report <md>`: page count, keyword coverage
  against the report's hard-skills table, and text-layer problems an ATS
  parser would hit.
