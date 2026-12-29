---
name: sartor
description: >-
  Turns a job posting (pasted text or a URL) into a CV tailored to it, as a
  PDF sent in the chat: analyzes the posting with analyze-job, then writes and
  compiles the CV with build-cv from the applicant's experience archive. Use
  whenever the user pastes a job description or a job link, or asks for a CV
  or resume for a specific job, unless they ask only for the job analysis.
---

# Sartor

Runs the whole application chain for one job posting: the job report, then the
tailored CV. The user pastes a posting and gets a PDF back, with one round of
questions in between when the CV needs facts only they have.

This skill adds no rules of its own about the report or the CV. It sequences
the two skills that own them, and changes only how they hand over to each
other.

## The skills it runs

- **analyze-job** (`../analyze-job/SKILL.md`): the job report.
- **build-cv** (`../build-cv/SKILL.md`): the CV, from the report and the
  archive.

Run each by reading its `SKILL.md` and following it in full, with the changes
below. Paths inside a skill (`references/...`, `scripts/...`, `assets/...`)
are relative to that skill's own folder. If a skill tool is available, invoking
the skill by name is the same thing, as long as the changes below still apply.
If a `../<skill>/` path doesn't exist (some environments copy each skill on its
own), find the folder by name, for example
`find / -path '*/analyze-job/SKILL.md' -not -path '/proc/*' 2>/dev/null`, or load
the skill by name; if neither works, tell the user that skill isn't installed.

## Inputs

- **One job posting:** pasted text or a URL. If the user gives several, do one
  at a time, in the order given, and say so.
- **The applicant's archive:** their experience files. In a Claude project, the
  project files; in Claude Code, the folder the user keeps them in (ask once if
  it isn't clear).

## Process

1. **Set up.** Create one work folder for this application in a temporary or
   scratch directory, never among the applicant's files, for example
   `<tmp>/sartor-<company>-<role>/`. Everything this run produces lives there:
   `report.md`, `plan.md`, and the CV build in `cv/`.

2. **Check the archive.** Look at what the archive holds. If it has no
   experience files at all (no CV, no experience notes), stop before reading
   the posting: say the CV can only be as good as the archive, and offer to run
   add-experience (`../add-experience/SKILL.md`) first. If it is thin but
   usable, go on and let build-cv's questions fill the gaps.

3. **Get and read the posting.** Follow analyze-job steps 1 and 2.

4. **Write the report.** Follow analyze-job steps 3 to 5, and replace step 6
   (Deliver): don't publish the report yet and don't end the turn. Save it to
   `<work>/report.md`, tell the user in one line the emphasis and vocabulary
   and the most important takeaway, and say the full report comes with the
   CV. Then go straight on.

5. **Build the CV.** Follow build-cv from step 1, with these changes:
   - The report is `<work>/report.md`; the posting is the one from step 3.
   - The plan is `<work>/plan.md`, and the build folder (build-cv step 5) is
     `<work>/cv/`, created by the template copy (don't create it beforehand).
   - Step 4 (ask once, then wait) is the run's single round of questions,
     including the fit warning when a strict hard filter isn't met. Put
     everything only the applicant can answer in that one message.
   - Step 7: the report and the plan are already files; pass both to the check
     script.
   - Step 8 (send) and step 9 (update the archive) run as written. The report
     hasn't been shared yet, so it goes with the CV and the plan.

## Changes after delivery

If the user asks for changes to the CV ("make it shorter", "lead with the
thesis", "drop the projects"), edit the `.tex` in `<work>/cv/`, then
compile, fit, and check following build-cv steps 6 and 7, and send the new PDF.
Send the plan again only if the change altered it (a bullet cut, added, or
moved to another entry), updated first; the report doesn't change. Keep
build-cv's truth rules: a change can reorder, reword, or cut, never invent.
If the work folder is gone (a new session), rebuild from the report and plan
files in the chat, or start the chain again.
