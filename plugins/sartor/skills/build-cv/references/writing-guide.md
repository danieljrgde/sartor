# Writing guide

How to turn the report and the applicant's files into CV content. The report
wins where the two differ, because it is specific to the role. Read
`examples.md` and `language-conventions.md` too before drafting.

**When rules pull against each other, in this order:** the truth rules in
`SKILL.md`, then a bullet the reader understands at first read, then the rest.

## Choosing the material

**Build from the archive, not from an old CV.** An old CV is one source among
many, written for another role. For every application, ask: do the files hold
something that proves this role's priorities better than what the old CV shows?
Often they do: a thesis, a side project, a forgotten task inside a job.

**Sort every item by fit:**

- **Direct:** same domain, stack, and kind of result as the role. Most space.
- **Adjacent:** a method or skill that transfers from another domain. Lead with
  the method (the statistics, the engineering, the validation) and keep the
  domain in the background.
- **Tangential:** little in common. Only what the timeline needs.

**Fewer, stronger bullets.** A bullet earns its place by proving a priority, a
Must have, or a differentiator, better than the bullets already there. The
reader remembers the average, so a weak bullet costs more than a white line.

- One page holds about 18 bullets with three degrees and three skill lines.
  That is a ceiling; 12 to 16 good ones make a complete CV, if the strongest
  are told in full. Never add a weak bullet or project to fill the page.
- The most relevant role gets three to five bullets, the others one to three.
  A job with nothing relevant keeps one, so the timeline has no gap.
- What the report says to cut or compress gets one or two bullets however
  recent it is, and no project.
- One page by default. Two only when the report's seniority is senior (about 8+
  years, or a senior, lead, staff, principal, or manager title) and strong
  material fills more than a page and a half.

**Two kinds of bullet.** A **differentiator** is rare, hard, or top-priority
work that most applicants for this role can't claim. A **proof of competence**
is what the role expects of everyone: necessary, never the selling point. Aim
for two differentiators in the lead role (the first job on the page), one of
them first, and four in the whole CV. If the files don't hold that many, say so
in the plan; never dress up a proof of competence.

## Order of the page

Hero, summary, work experience, projects, education, skills. Change it only for
a reason:

- **The relevant jobs are the older ones:** when the report foregrounds earlier
  jobs and the latest are in another field, split work experience in two
  sections, the relevant one first, each named for what it holds ("Quantitative
  Finance Experience", "Machine Learning Experience") and in reverse
  chronological order. Every job appears once, with its real dates and type.
  The latest job no longer comes first, so do it only when the older jobs
  clearly prove a top priority better, never to hide a gap, and say so when
  delivering. Both sections go in `work-experience.tex`.
- **Projects first** when they prove the top priorities better than any job.
  No projects section when no project earns its place.
- **Education first** only for students and recent graduates, or when the
  report makes the degree a key filter.

Inside a section, reverse chronological order. Inside an entry, the bullet most
relevant to this role comes first. The first bullet of the lead role is the
most-read line after the summary: the strongest differentiator there that
states a result.

## Writing a bullet

A bullet is a sentence someone reads once, in a few seconds, knowing nothing
about the applicant's work.

1. **The message.** In `plan.md`, one plain sentence, as the applicant would
   tell a friend who works elsewhere: what was needed, what they did, what
   changed because of it (STAR in one breath).
2. **The bullet.** The message in CV wording, in the CV's language and form
   (`language-conventions.md`). Still a sentence, with the words that connect
   its parts: "so that", "which", "by", "because".
3. **Keywords and numbers,** only where the sentence still reads naturally. Each
   item in the report's "Must appear" gets a bullet if there is evidence, in the
   posting's own word when that is the natural name for the thing.
   Never an adjective or a clause added just to hold a keyword ("an AI-enabled
   pipeline"): the skills section can hold it. No keyword in more than three
   bullets, not even the main one.
4. **The cold read.** Can a stranger say what was done, what it was for, and
   what came of it? If not, write it again from the message; don't patch it.

What it must have:

- **One idea,** and a purpose for every tool or method it names. At most about
  three tools and two figures.
- **A result:** a number when the files have one, otherwise what changed:
  adopted by the team, replaced the manual process, used in production. "The
  first of its kind" is not a result; who can now do what is.
- **Nothing only an insider understands:** a test's abbreviation, an internal
  name, a comparison with something never introduced. Explain it in three or
  four words, or drop it.
- **Numbers from the files or the answers,** of the kind the report asks for,
  with "about" (~) kept when the source is approximate, and each with something
  to compare it to: a baseline ("from 450 to 250 ms"), a scale, or a time window
  ("a day"). No comparator in the files: ask, or drop the number.
- **A verb that matches what was done.** Owned: accountable for the outcome.
  Led: others worked under their direction. Built, shipped, implemented: did it
  themselves. Contributed to: one of several. Supported: helped whoever drove
  it. When unsure, one step down, and never above the report's level signals.
- **Its own opening:** no verb or action noun opens two bullets of one entry, or
  more than two on the CV.

**Emphasis and vocabulary come from the report.** Methods-led: the method, how
it was validated, the result. Application-led: what was built, with what, how
it performed in use. Results-led: the outcome, then a few words on how.
Specialist vocabulary uses precise terms unexplained; Standard, common industry
terms; Plain, what the technique achieved, with only the tools the posting
names.

**Length: one line, or one and a half to two.** A line holds about 130
characters, so up to about 125, or about 200 to 255. The bullets that prove a top
priority usually deserve two: before settling for one line, look in the files for
what a stranger would ask next (the scale, that they did it alone, who used it,
what it replaced, what changed). The others get one. When a draft falls in
between:

1. cut it to one line, keeping the result and the words that make it a sentence;
2. or go past the middle of the second line with a new fact, not more words:
   what it was for, who used it, what changed;
3. or leave it short, for one bullet on the page at most. Padding is worse than
   a short line, but 1 or 2 almost always works.

**No padding.** Delete each ending and ask what the reader no longer knows. If
nothing, it stays deleted: a clause that restates the one before, a qualifier
already assumed, an empty intensifier.

## Bold

Bold marks **the posting's keywords and nothing else**: never a number, a
result, a volume, or a phrase that only sounds important.

- Go through the Must have and Nice to have rows of the report's hard-skills
  table. Bold each keyword a bullet proves, once, in the bullet that proves it
  best, preferring the entries the report foregrounds. Only the keyword itself:
  `\kw{RAG}`, not `\kw{a RAG prototype}`.
- At most two in a bullet, about 6 to 12 on a page; with Plain vocabulary or a
  French or descriptive market, 3 to 5. Never fill up with other phrases.
- Bullets only: not the summary, hero, headings, or skills.

## The other sections

**Hero.** Name and contact details from the files (ask if they are missing). The
role line is a true headline in the posting's words, never a title the applicant
can't defend or one above their level. A photo only if the files include one,
the profile doesn't rule it out, and the market expects it (not the US, UK, Ireland, Canada, or Australia).

**Summary.** Why the applicant isn't the median applicant, in two or three
sentences and at most 45 words, with no first person. First who they are in the
role's terms: years worked out from the dates, domain, a scale or known name,
the main keyword. Then the plan's differentiation vector. A **bold** Tone in the
report swaps the two. Nothing the bullets don't prove, and no stock phrases
("results-driven", "passionate", "proven track record").

**Jobs.**

- Title, employer, type, location, and dates exactly as in the files. Every job
  shows its type (full-time, internship, apprenticeship, freelance): next to
  others that do, a missing one gets guessed badly.
- **Titles:** the official title stays, because reference checks confirm it.
  When it hides the function ("Associate", "Analyst II"), add the function in
  brackets: "Associate (Data Engineering)". The label names what the job was and
  is the same on every CV, as in the profile; the hero's role line is what adapts
  to the posting. Never a higher level, not when the
  title already says it, and rarely for a traditional French company. Translate
  a title only to its standard equivalent.

**Projects.** The title is the project's name and nothing else: no team size,
school, or "master's thesis". Shared work shows in the verb.

**Education.** Every degree, with its level in terms the job's country knows. A
thesis or coursework line only when it proves something nothing else does.

**Skills.** Three groups: **Technical Stack**; a **domain group** named as the
field names it ("Quantitative Methods", "MLOps"); **Languages**, with levels.
The posting's keywords first, in its wording; nothing irrelevant to the role.
Only skills the files show in use or the applicant confirmed in this chat; the
plan notes which. Being in the posting, or only in an old CV, is not evidence.

## Final review

`check_cv.py` covers what can be measured. These need judgment. Read the
rendered page, not the .tex, and fix what fails before going on:

1. **The cold read,** on every bullet, and the padding test. Say in words what
   came of the first bullet of the lead role; if you can't, it isn't the first
   bullet, or it is missing its result.
2. **The page:** is what the report foregrounds in the top half, and does what
   it cuts take one or two bullets (the script prints where each entry sits)?
   Name the report's biggest risk, and what a reader sees in the top half that
   answers it. If nothing does, go back to the order before polishing.
3. **The weakest bullet:** find it. It is often one written for a keyword, that
   names a tool but no task or result. Would the CV be stronger without it? If so,
   remove it and look again.
4. **The expert's read:** as the most demanding specialist who will interview
   the applicant, what would you doubt? A score on training data or with no
   baseline; one significant result out of many tests, told as a finding; data
   collected by getting around a site's blocks. Fix it from the files or drop
   it. An honest point that will still raise a question, such as a key skill
   the applicant confirmed but no bullet shows, stays and goes in the plan
   under "Expect to be asked".
5. **The native read:** would a professional in the job's country write it this
   way, and understand every term (`language-conventions.md`)?
6. **The truth:** every number, skill, scope word, and client name traces to the
   files or to an answer, with the same meaning. Remove any that doesn't.
   The summary rests only on what the plan calls strong, and a skill confirmed
   with no work behind it appears only in the skills section.
