# Report template

The report is about the CV only. Two readers use it: the applicant, who skims
it, and build-cv, which matches the applicant's experience against it. So:
conclusions first, evidence after, plain words, and stable IDs.

## Conventions

- **IDs:** priorities P1, P2...; differentiators D1, D2...; hard-skill
  keywords K1, K2.... Define each ID once, in bold where the item starts
  (`- **P1** Dataset onboarding`). Wherever you refer to one, name the thing in
  words with the ID in parentheses: "dataset onboarding (K10)". Every ID
  referenced must be defined.
- **One job per section.** State each idea and fact once, in the section that
  owns it, and refer to it elsewhere.
- **Evidence** is the posting: where something appears in it and how strongly
  (required, repeated, placed first). Anything not in the posting is marked
  "(inferred)".
- **No CV text:** no sample bullets and no sample summary. Describe what strong
  evidence looks like instead.
- **No generic CV advice** (structure, length, verbs, summary formulas): build-cv
  owns it. Only what is specific to this role.

## Structure

```
# <job title> @ <company>

🏢 <company> · 📍 <location, work model> · 📅 posted <date> · 📈 <seniority> · 👥 <team>

- **Role archetype:** one phrase ("buy-side quantitative researcher at a
  systematic fund").
- **Business problem:** what the hire is meant to solve.
- **Outcome language:** 3-6 terms for what success looks like (alpha, latency,
  retention...). The CV should use this vocabulary.
- **Hard filters:** see below.
- **Conflict in the posting:** only when the posting contradicts itself, and
  what that changes for the CV.

## 🎯 CV strategy
## 🧩 What the role needs
## 🔬 Emphasis and wording
## 🏆 Competition and differentiation
```

The fact line holds short values; write "not stated" for anything missing.

**Hard filters:** the non-skill requirements a screen can reject on: years of
experience, degree level or field, spoken languages, location or work
authorization, certifications, clearance. Mark each **strict** (required,
must, minimum, or repeated) or **soft** (preferred, ideally, a plus, a range),
for example "5+ years in data engineering (strict); MSc in a quantitative
field (soft); fluent French (strict)". Write "none stated" if there are none.
Skills and tools go in the hard-skills table, not here.

## CV strategy

At most about 180 words of short bullets, written last, from the other
sections. This is the only place the emphasis, vocabulary, and calibration are
stated; the emphasis and wording section gives the reasoning behind them.

- **Emphasis:** Methods-led, Application-led, or Results-led, with the
  confidence, and what a bullet should lead with.
- **Vocabulary:** Specialist, Standard, or Plain, with the confidence, and how
  technical the wording can be.
- **Calibration:** CV language and market; quantification (heavy, moderate, or
  light, and what kind of numbers); density (medium-high, medium, or fuller
  sentences).
- **Must appear in a bullet doing real work:** the 3-5 items, in words, with
  their K or P IDs.
- **Foreground / cut:** which experience to put first and what to drop.
- **Tone:** safe or bold, with a few words of reason.
- **Biggest risk:** the most likely way a CV misreads this role.

## What the role needs

Three parts, in this order.

**1. Summary paragraph.** Three to five sentences describing the person the
team wants, as a recruiter would brief a colleague. Bold the phrase naming
each priority with its ID after it: "someone with **statistical rigor on noisy
data** (P1)". Use the posting's own wording for these phrases where it has
one, so the CV can mirror it. Cover all five priorities, most important first,
and fold in the working style: autonomy or teamwork, ownership, stakeholder
communication, pace, and whether leadership or mentoring is expected (say so
if it isn't).

**2. Hard-skills table.** A line `**Hard skills:**`, then one table with
exactly these columns, which build-cv's check script reads:

```
| ID | Keyword | Priority | Evidence | Also written as |
|---|---|---|---|---|
| **K1** | Python | Must have | Named four times; first requirement | Python 3 |
```

- **Keyword:** one hard skill per row (tool, language, method, standard, domain
  technique), including any topic the posting names as a plus, however soft it
  sounds. Also include the domain phrases the posting repeats, even when they
  aren't a tool: who the work is for and what kind of work it is
  ("quantitative researchers", "clinical trials"). A specialist reader looks
  for them first. Leave out generic tools every candidate has (Office, Git) unless
  the posting names them.
- **Priority:** **Must have** (required), **Nice to have** (preferred, a plus),
  or **Expected** (not stated, but every such role needs it; inferred, high
  confidence only).
- **Evidence:** a few words on where and how strongly the posting says it; for
  Expected, "(inferred)" and why.
- **Keyword wording:** exactly as the posting writes it, in the posting's
  language; an English term in a non-English posting stays in English.
- **Also written as:** other wordings the CV can use (synonyms, older or newer
  names, the posting's variants); "-" if none. An alternative the posting
  offers ("pandas or Polars") goes here, not in its own row.
- Order: Must have, then Nice to have, each by the posting's emphasis, then
  Expected.

**3. Priorities in detail.** A line `**Priorities in detail:**`, then the five
priorities, ranked. This is where each P ID is defined, and what tells build-cv
which experience counts:

```
- **P1** The priority, in one phrase
  - In the posting: where and how it appears.
  - ✅ Strong evidence: the kind of experience that fully satisfies it (what
    was done, with what, and what result), with the keywords it would show (K1, K4).
  - ⚠️ Weak evidence: what looks related but doesn't count.
```

## Emphasis and wording

The reasoning behind the CV strategy's emphasis, vocabulary, and calibration
(see `emphasis-and-wording.md`), and how to apply them. Don't restate the
conclusions.

- **Evidence:** three short bullets: company type, team type, and the task
  wording, each with what it points to.
- **Who reads the CV first:** recruiter or ATS, hiring manager, or technical
  reviewer, inferred from the company type and size, and what that does to the
  top of the CV. Say when it is a guess.
- **How to write the bullets:** short bullets, each with a one-line reason:
  lead with; technical depth; jargon and complexity; keyword mirroring; and
  why the quantification and density fit this reader.
- **Level signals:** what a CV at this seniority should show (scope owned,
  kind of impact, decisions made alone), and the overselling and underselling
  risks.
- **Conflicting signals:** which wins and why, or "none".

## Competition and differentiation

- **Median applicant:** two sentences: background, years, likely employer type,
  strengths, probable blind spots. Inferred from the posting's level and
  requirements.
- **Table stakes:** what every applicant is expected to have.
- **Differentiators**, ranked, each starting with its bold ID (**D1**...), at
  most about five:
  - Experience-based: rare, hard, or top-priority work few applicants can
    credibly claim.
  - Beyond experience: publications, open source, competitions,
    certifications, familiarity with the company's product or data, only where
    the posting or the company's known profile points to them.
- **Archive-audit prompts:** 6-10 concrete questions an applicant should ask of
  their full history (projects, thesis, side work, coursework, freelance, tools
  built) to find material more relevant than what is on their current CV, each
  ending with the IDs it serves: "(-> P2, D1)".
- **Transferable methods:** which methods from other domains transfer to this
  role, and how to surface them when the domain doesn't match.
