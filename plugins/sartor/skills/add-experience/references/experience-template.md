# Experience file format

One Markdown file per experience. It is a record of facts, long and detailed on
purpose: any future CV, for any role, is built by searching it. It holds no CV
wording. `example-experience.md` shows a finished one.

## Rules that keep it unambiguous

- **"I" is always the applicant.** Never "we", "our", or "the team" for
  something they did. Name everyone else by role: "the platform team deployed
  it; I wrote the Dockerfile".
- **Nothing is left silent.** A field or topic with no answer says why:
  - `no`: it didn't happen;
  - `unknown`: asked, and the applicant doesn't know or remember;
  - `not asked`: the interview didn't get there;
  - `n/a`: it makes no sense for this experience.

  An empty field can't be told apart from a "no", and a CV would have to guess.
- **Every section stands alone.** A search may find one section without the
  rest, so each work heading names the organization and the dates, and the text
  repeats names instead of "it", "there", or "the same tool".
- **Exact words for names:** tools, models, methods, metrics, and products as
  they are officially written, with the version when it matters. When a thing
  has several names, give them all once: "LLM-as-a-judge (LLM evaluation, judge
  model)".
- **Numbers carry their meaning:** the unit, the period, what they are compared
  to, how they were measured, and `exact` or `about`. A number remembered
  without its comparator stays, with "compared to: unknown".
- **Facts, not praise:** "failed about 4 times a month, then once in 8 months",
  not "greatly improved reliability".
- **Sources:** a fact from a document ends with its source, "(report.pdf)". A
  fact with no source comes from the interview. Nothing inferred goes in as a
  fact: it goes under Open questions.
- Write in English unless the applicant asks otherwise. Keep official names,
  titles, and local terms in the original language, explained once.

## The file

```markdown
# <Official title> at <Organization> (<start> - <end>)

## Facts
(the list for this type of experience, below)

## At a glance
<Two or three plain sentences: what this experience was, and what I did in it.>

| ID | Work | My part | Main result | Search words |
|---|---|---|---|---|
| W1 | <name> | alone / led / part of a team / helped | <one fact> | <domain, methods, tools, synonyms> |

## Context
- **Organization:** what it does, sector, size, country, who its customers are.
- **Team:** its purpose, size, the roles in it, who I reported to, who I worked
  with most.
- **Goal of the role:** why I was hired, or why this was started.
- **Situation at the start:** what existed, what was missing or broken.
- **How the work was organized:** planning, meetings, on-site or remote, working
  language.
- **What changed over time:** new responsibilities, team or priority changes.

## Work

### W1. <Name of the project or task> (<Organization>, <start> - <end>)
- **In one sentence:** what it was, for whom, and what came of it.
- **Search words:** domain, problem type, methods, tools, and their synonyms.
- **Problem:** what was wrong or needed, for whom, and what it cost them.
- **Goal:** what success meant, and any target set in advance.
- **My part:** alone, led, part of a team, or helped; then exactly what I did
  and what others did.
- **People:** who else was involved, by role, and how we worked together.
- **Timeline:** start, end, main stages, share of my time.
- **Data or inputs:** what, where from, volume, period, quality problems.
- **What I did:** numbered steps, in order, each a full sentence.
- **Decisions:** each option considered, what I chose, why, and who decided.
- **Methods:** models, algorithms, or techniques, with their exact names,
  variants, and how they were trained or set up.
- **Evaluation:** how I knew it worked: metric, data split, baseline, review.
- **Stack:** `tool: what I used it for here`, one per line.
- **Engineering:** version control, code review, tests, CI/CD, documentation.
- **Production:** deployment, serving, schedule, monitoring, scale, incidents, and
  who ran it.
- **Problems solved:** what went wrong or was hard, what I did, what happened.
- **Results:**

  | Result | Compared to | How it was measured | Exact or about |
  |---|---|---|---|

- **Users and audience:** who used it, how often, and to do what; who it was
  presented to, in what language, and what they decided.
- **Status:** in production, handed over, stopped, or a one-off, as of <date>.
- **Limits:** what it did not do, and what I must not claim about it.

(### W2, W3... the same way, the most substantial first)

## Practices
| Topic | Answer | Detail | Where |
|---|---|---|---|
| <topic> | yes / no / unknown / not asked / n/a | <what exactly, how often> | W1, W3 |

## Beyond the work
Interviews, onboarding, mentoring, training, talks, events, initiatives, awards,
feedback, promotions: one line each, with dates and numbers. "no" if asked and
there was none.

## Skills index
| Skill | Kind | How I used it | Depth | Where |
|---|---|---|---|---|
| Airflow | tool | wrote and ran 30 DAGs | daily, 8 months | W1 |

## Limits and confidentiality
- **Must not appear on a CV:** clients, figures, products; or "nothing".
- **Clients:** for each, whether it may be named, or how to describe it.
- **Do not claim:** things a reader could wrongly assume from this file.

## Open questions
What is missing and would help most, one per line, most useful first.

## Sources
The documents and links read, and the interview's date.
```

## Topics for the Practices table

Use every row that fits the kind of role, and add others that came up.

- **Everyone:** Worked alone; Led people; Led technically or coordinated;
  Worked with other teams; Worked with clients or external partners; Gathered
  requirements; Planned or estimated work; Presented results; Wrote
  documentation; Working language; Interviewed candidates; Onboarded colleagues;
  Mentored; Gave training or talks; Started something on my own initiative;
  Used AI assistants
- **Technical roles, also:** Code review given; Code review received; Unit tests;
  Integration or data tests; CI/CD; Deployment; Serving or APIs; Monitoring;
  Incidents or on-call; Scalability; Cost control; Security or privacy; Data
  quality checks; Open source

## Facts, by type

Give every line, with `unknown` or `n/a` where needed. **Type** uses one of the words
in bold below ("internship", "academic project", "certification").

- **Job, internship, apprenticeship, freelance, volunteering:** Type; Official
  title (as on the contract); Function (what the work was, in general terms);
  Organization; Department or team; Location; Work model; Start; End; Contract
  and hours; Reported to; Team size; People managed; Working languages; Reason
  for leaving
- **Project (personal, academic, open source, hackathon):** Type; Name; Made for;
  My role; Team size; Start; End; Time spent; Link; Status; Grade or ranking
- **Education:** Type; Degree (official name); Level; Field; School; Location;
  Start; End; Specialization; Grade; Ranking; Language of instruction;
  Thesis; Scholarships; Admission
- **Publication, thesis, patent, talk:** Type; Title; Authors (in order); My
  contribution; Venue; Date; Peer-reviewed; Link or identifier; Citations;
  Language
- **Achievement, award, certification, course:** Type; Name; Given by; Date;
  Valid until; What it required; Selection (how many took part, how many
  received it); Rank or score; Link

**Which sections each type needs.** Jobs, projects, and education with real work in
it use the whole file. Publications use one work entry for the research itself. Achievements,
certifications, small courses, and degrees with no project to tell use only Facts, At a glance (without the
table), Context, Skills index, Limits and confidentiality, Open questions, and
Sources.

## Name and place

`<start year>-<organization>-<short title>.md`, lowercase with hyphens, next to the
archive's other experience files, or in `experiences/` if there are none.
