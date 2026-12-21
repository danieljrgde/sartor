# Experience file template

One Markdown file per experience. It records facts for any future CV, not
wording for one: plain sentences, the applicant's meaning, every number with
its comparator. build-cv reads these files, so keep the headings as below; a
section with nothing to say is left out, except "Open questions".

Write the file in English, whatever the CV language will be, unless the
applicant asks otherwise. Keep proper names, official titles, and quoted terms
in their original language.

```markdown
# <Official title> @ <Organization>

- **Type:** full-time job | internship | apprenticeship | freelance | personal
  project | academic project | thesis | publication | course | open source |
  volunteer
- **Organization:** what it is, in a few words (sector, size, where it is
  known), and the team or department.
- **Official title:** exactly as on the contract or HR records.
- **Function:** what the work actually was, in two or three words, only when
  the title hides it ("Analyst II" doing data engineering). build-cv uses it
  for the bracketed label after the title.
- **Location and work model:** city, country; on-site, hybrid, or remote.
- **Dates:** Mon YYYY - Mon YYYY (or "Present").
- **Team:** its size, who the applicant reported to, who reported to them (if
  anyone), and who they worked with most.
- **Confidential:** what must not appear on a CV (client names, figures,
  product names), or "nothing".
- **Sources:** the files, repositories, and links this file was built from,
  one per line.

## Context

Two to four sentences: why the role or project existed, what the team or
organization was trying to achieve, and the state of things when the
applicant arrived (what existed, what was broken or missing).

## Work

One subsection per main piece of work, the most substantial first.

### <Short name of the task or project>

- **Problem:** what needed solving, and for whom. Who asked for it, or
  whether it was the applicant's own initiative.
- **Role:** owned | led | built | contributed | supported, and what that meant
  here (for example "built it alone; the lead reviewed the design"; "one of
  three engineers; owned the ingestion part").
- **What was done:** the steps, in plain sentences, in the order they happened.
- **Decisions:** the options considered, the one chosen and why, and anything
  tried and dropped.
- **Methods:** techniques, models, statistical approaches, algorithms, design
  patterns, with their exact names.
- **Validation:** how the result was tested or checked (held-out data, A/B
  test, backtest, code review, user testing), if anything.
- **Stack:** languages, libraries, frameworks, platforms, tools, used for this
  task.
- **Data and scale:** volumes, users, requests, records, money, sites,
  countries, with the time unit (per day, per month).
- **Results:** each outcome on its own line, a number with its comparator
  (before vs after, vs a baseline, out of a total, per time window) and its
  source, or a qualitative outcome (adopted by, replaced, still in use,
  presented to). Mark approximate figures "about".
- **Users and stakeholders:** who used the work, who it was presented to, and
  what they did with it.
- **Duration:** how long it took, if known.
- **Status:** in production | still used | handed over | abandoned | one-off,
  as of the last time the applicant knew.
- **Evidence:** public links (repositories, papers, demos, articles), if any.

## Skills

A flat list of the tools, methods, and domain knowledge used in this
experience, each followed by the task it was used in, in brackets. Only what
the work above shows.

- Python (delay model, ingestion pipeline)
- Airflow (ingestion pipeline)

## Other

Anything else a CV or interview could use: promotions, awards, feedback
received, a talk given, mentoring or onboarding of others, the reason the
applicant left, things they want to emphasize or avoid talking about.

## Open questions

What is still unknown and would make this file stronger, one per line, most
useful first: a missing comparator, an unconfirmed tool, a result nobody
measured. Write "none" if nothing is left.
```

## Rules

- Facts, not CV bullets: "Built the pipeline alone; on-call pages went from
  about 12 to 2 a month after launch." Not "Spearheaded a robust pipeline...".
- One fact in one place. A tool appears under the task that used it and in
  Skills; a result appears once, under its task.
- Attribution in the applicant's words, made precise. Never upgrade it.
- Never leave a number without what it is compared to. If the applicant has no
  comparator, keep the number, say there is none, and add it to Open questions.
- Dates, titles, and names exactly as the sources or the applicant give them.
