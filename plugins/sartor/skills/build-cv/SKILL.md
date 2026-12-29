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

Acts as a senior recruiter who writes the applicant's CV for one job: finds the
best evidence for what the job report asks, in the applicant's own files,
writes it into the LaTeX template, compiles it, and delivers the PDF.

## Inputs

- **The job report** from analyze-job: in the chat, attached, or among the
  files. If there is none, offer to run analyze-job first. Write from the
  posting alone only if the user insists, and say the tailoring will be weaker.
- **The job posting**, if available, for its exact wording.
- **The applicant's files** (their archive): experience, education, projects,
  publications, skills, old CVs. In a Claude project, the project files; in
  Claude Code, the folder the user keeps them in (ask once if it isn't clear).
  Read all of them in full: evidence hides in files that look unrelated.
- **The profile**, `profile.md` in the archive, if there is one
  (`references/profile-template.md`): titles, functions, dates, degrees, skills,
  clients, and preferences that stay the same on every CV. It wins over the
  other files for those facts.
- **The template** in `assets/template/` (see `references/latex-guide.md`).

## Truth rules

These override everything else, including the report.

- Every claim traces back to the applicant's files or to their answers in this
  chat. Reword, reorder, merge, and cut freely; never invent.
- Never invent or estimate a number. Ask for it, or leave it out.
- Never add a skill, tool, or keyword without evidence. One the files never
  mention can be confirmed by the applicant in step 4. Confirmed with no work
  described ("no project" in the profile), it goes in the skills section and
  nowhere else: not in a bullet, the summary, or the differentiation vector,
  even when the posting stresses it.
- An unclear answer counts as a no. Never put a claim on the CV with a note
  asking the applicant to delete it if it's wrong.
- Job titles, employers, dates, degrees, and schools stay exactly as in the
  files. Two additions are allowed: a function in brackets after a title that
  hides it, and a degree's level in terms the job's country knows, in place of
  a national code such as "Bac+5" (see the guides). If two files disagree on
  such a fact, ask.
- Nothing a file marks as confidential reaches the CV. **Clients of an employer**
  (consulting, agency, vendor work) are named only if the files or the applicant
  say they may be; a name in the files or on an old CV is not permission.
  Otherwise describe them: "a global hotel group".
- The template's `sections/*.tex` hold fictional content ("Alex Martin").
  Replace all of it.

## Process

1. **Read the report,** above all its CV strategy, hard filters, priorities, and
   hard-skills table.

2. **Inventory the files.** Read the profile first. Then list every job, project,
   degree, publication, thesis, and course with real output: what was done, with
   which tools, and every number given.

   Then search for each priority and Must have, by its other names too ("data
   preparation": cleaning, ETL, ingestion). In files written by add-experience:
   - "At a glance", "Search words", and "Skills index" say where to look; take the
     facts themselves from the work entry (W1, W2), not from these tables.
   - "Practices" and "Beyond the work" hold what no project is named after: code
     review, tests, mentoring, presenting, languages, AI assistants.
   - `no` means it didn't happen: don't claim it and don't ask. `unknown`,
     `not asked`, and "Open questions" are candidates for step 4.
   - "Limits and confidentiality" ("Confidential" in older files) and each work
     entry's "Limits" are binding: what they rule out stays off the CV.

3. **Write the plan** in `plan.md`, in the temporary directory that will also
   hold the build folder, following "Choosing the material" and "Order of the
   page" in `references/writing-guide.md`. Finish it before writing any .tex:
   the CV is written from it. Use these headings, none skipped ("none" where
   there is nothing); `references/examples.md` shows one:
   - **Hard filters:** each one met, not met, or unclear. Count years of
     full-time work separately from internships and apprenticeships.
   - **Gaps:** six months or more between jobs (studies fill the time), and the
     time since the last job.
   - **Differentiation vector:** in one or two lines, the applicant's one or two
     real advantages over the report's median applicant, from its
     differentiators or from something it couldn't know. Strong evidence only:
     nothing the Priorities below call weak. It drives the summary and the first
     bullet of the lead role.
   - **Priorities:** for each priority and Must have, the best evidence and where
     it comes from (the file and work entry), and whether it is strong, weak, or
     absent. Run the report's archive-audit
     prompts against the files first.
   - **Page plan:** one line on how the page follows the report's Foreground /
     cut and answers its biggest risk. Then the sections, the entries, and each
     bullet: its message in one plain sentence, what it proves, whether it is a
     differentiator or a proof of competence, and one line or two.
   - **Bold:** the posting keywords to bold, each with its bullet.
   - **Left out:** what was dropped on purpose, and why.

   The applicant gets the plan with the CV, so write short lines and name things
   in words with their IDs in brackets: "vendor data onboarding (P2)".

4. **Ask once, then wait.** In one message, at most about eight numbered
   questions, the ones that change the CV most first. Skip this step if the plan
   needs nothing. "Don't know" and "no" are fine answers; say so. One fact per
   question, because one "yes" to two things can't be used. Never ask what the
   profile already answers. Candidates:
   - **the fit, when it is poor:** a strict hard filter not met, or two or more
     of the top three priorities with no evidence. Say it plainly before the
     questions, and ask whether to go on;
   - **a top priority with no evidence:** "Have you done vendor data onboarding,
     and where?" The same for a domain phrase ("quantitative researchers");
   - **a Must have keyword the files never mention** (Nice to have ones only
     when there are about three Must haves or fewer), as a multiple choice:

     > The role asks for SQL (Must have), but your files never mention it.
     > Should I add it to your skills section?
     > Yes / No / Other (for example, where you used it)

     When it is central to the role, ask for the work itself instead: "What did
     you use Claude Code for, and what changed?" Only that can become a bullet;
   - **a number** that would make a planned bullet much stronger, or the
     comparator it lacks;
   - **a fact** the files disagree on, leave out, or leave unclear: a job's
     type, a language level, work authorization;
   - **clients** a planned bullet would name: "Which of these may I name?"

5. **Write the CV.** Copy the template to a new build folder, outside the
   applicant's files (`cp -r <skill>/assets/template <build_dir>`; `<build_dir>`
   must not exist yet). Write `main.tex` and `sections/*.tex` directly from the
   plan, following `references/writing-guide.md`,
   `references/language-conventions.md`, and `references/latex-guide.md`. Set
   `\plannedPages` in `main.tex`. Leave the fit settings alone.

6. **Compile, reword, fit.**
   1. Compile with the commands in the LaTeX guide, and fix every error and
      warning.
   2. Run `check_cv.py` (step 7) and reword the bullets it lists, all in one
      pass, before touching the layout.
   3. Run `python scripts/fit_page.py <build_dir>`. It finds the loosest layout
      that fits the planned pages, and says so if none does. Then cut the
      weakest bullet, never the only proof of a top priority or a job's last
      bullet, and run it again. Don't ask first; name the cut when delivering.
   4. Render the pages to images and look at them.

   When it reports a short page (more than about 10% empty), go back to the
   files once, in this order: give the strongest one-line bullets the facts they
   left out ("Length" in the writing guide), then add a bullet that earns its
   place. Then fit again, and accept the white space that is left.

7. **Check and review.** Run
   `python scripts/check_cv.py <build_dir>/main.pdf --report <report.md> --plan <plan.md> --profile <profile.md> --max-pages <1 or 2>`
   (leave out `--profile` if there is none).
   Fix the errors, and fix each warning or decide it doesn't apply. Then do the
   "Final review" in the writing guide. After any change, compile, fit, and
   check again.

8. **Send the CV, the plan, and the report** as files in the chat, with the
   environment's file-sharing tool. First bring the plan up to date: answers
   applied, bullets cut, and "Expect to be asked" if the review found anything.
   - `<First> <Last> CV <Company>.pdf`, `<Company> CV plan.md`, and
     `<Company> job report.md` (unless the user already has it as a file).
     Letters, digits, spaces, dots, hyphens, and underscores only.
   - Copy them only where that tool requires (in claude.ai,
     `/mnt/user-data/outputs/`), never among the applicant's files. Don't share
     the .tex.
   - In the message, a few lines, without repeating the plan or the report: what
     the CV leads with; any Must have or hard filter not covered; any bullet cut
     to fit; and what no bullet can fix and belongs in the cover letter or the
     interview (a gap, too few years, recent work in another field, no
     differentiator).
   - **No profile in the archive yet:** also send a first `profile.md`, filled from
     the files and the answers following `references/profile-template.md`, and ask
     the user to check the lines marked "to confirm" and add it to their files.

9. **Offer to update the archive** if the answers added anything the files don't
   have (a number, a skill and where it was used, a task, whether a client may
   be named). List the additions and ask once: Yes / No / Other. Only what they
   said, in their meaning, never CV wording.
   - Titles, dates, degrees, skills, clients, and preferences go in the profile;
     the rest goes in the experience file it belongs to.
   - **Files can be edited here:** add each fact to its file,
     remove the open question it answers, and show what changed.
   - **Read-only files** (a Claude project): send the updated files for the user
     to replace.
   - **A whole new experience:** suggest running add-experience on it; don't
     write its file from a few answers.

## Scripts

The PDF always comes from XeLaTeX compiling the .tex you wrote.

- `scripts/fit_page.py <build_dir>`: fits the CV to its planned pages by
  changing the fit settings in `main.tex`, never the content.
- `scripts/check_cv.py <pdf> --report <md> --plan <md> --profile <md>`: measures what can be
  measured (length, figures, bold, keywords, verbs, the summary, the plan's
  headings, titles and dates against the profile, text an ATS can't read). It can't tell whether a bullet reads well.
