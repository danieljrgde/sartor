# Writing guide

How to turn the report and the applicant's files into CV content. The report says
what this role needs and how the CV should read; this guide says how to write it.
Where the two differ, the report wins, because it is specific to the role.
`examples.md` shows the rules applied to the same raw material under different
reports; read it before drafting.

## What to take from the report

| Report part | Used for |
|---|---|
| Header: role archetype, outcome language | The hero role line, the summary, the vocabulary of results |
| Header: hard filters | The fit check before writing, and which filters the CV must make visible (years in the summary, degree, languages) |
| CV strategy: Foreground / cut | Which experience goes first, and what to drop |
| CV strategy: Must appear in a bullet doing real work | Keywords that need a bullet that proves them, not only a skills-list entry |
| CV strategy: Biggest risk | What to check the finished CV against |
| What the role needs: summary and priorities P1-P5 | What the bullets must prove, in order of importance |
| Priorities: Strong / Weak evidence | Which of the applicant's experiences count, and how to frame them |
| Hard-skills table (K IDs) | Keywords and their exact wordings ("Also written as") |
| CV strategy: Emphasis | What each bullet leads with |
| CV strategy: Vocabulary; Emphasis and wording: jargon and complexity | How technical and dense the wording can be |
| CV strategy: Calibration | CV language, kind and number of figures, bullet length |
| Emphasis and wording: Level signals | Scope words: what to claim, what would oversell or undersell |
| Competition: differentiators D1... | What to make prominent, if the applicant has it |
| Competition: archive-audit prompts | Questions to run against the applicant's files to find hidden evidence |

## Choosing the material

**Build from the archive, not from an old CV.** An existing CV in the files is
one source among many, a subset of what the applicant has done, written for
another role. Don't edit it into shape. For every application, ask: is there
something in the files that is not on the old CV and proves this role's
priorities better than something that is? The answer is often yes: a thesis, a
side project, a course with real output, a forgotten task inside a job.

**Sort every item by fit** before writing any bullet:

- **Direct fit:** same domain, same stack, same outcome language as the role.
  Most space, the differentiator bullets, results up front.
- **Adjacent fit:** a transferable method or skill in a different domain.
  **When the domain is wrong, make the method visible:** lead with the method
  (the statistics, the engineering, the validation) and keep the domain in the
  background. A carbon-accounting pipeline and a trading-data pipeline can rest
  on the same method; the bullet should show the method.
- **Tangential:** some keyword overlap, weak story. Include only to keep the
  timeline whole, with the minimum bullets, leaning on transferable skills only.

**Know each entry's ceiling.** A role in the wrong domain has a limit that better
writing can't raise. Write the best honest bullets within it and let the
stronger entries do the selling; never invent relevance.

## Page plan

- One page by default. Two pages only when the report's seniority is senior
  (about 8+ years, or senior, lead, staff, principal, manager) and the relevant
  material clearly fills more than a page and a half. Never a second page that
  is less than half full.
- Budget: one page of this template holds about 16-20 bullets of one to two
  lines, plus three degrees and three skill lines.
- Fill the page. If more than about 8% of the page height is empty at the bottom,
  add the next most relevant bullet or project rather than leaving space ("Resume
  fit: free" in the log says how much is left). When the relevant material runs
  out, spread the page with modest settings (see the latex guide) instead of adding bullets that serve no priority. Tailoring
  usually removes material, so expect to need the applicant's answers in step 4
  to fill a page well.

## Section order

The template order is: hero, summary, work experience, projects, education,
skills. Change it only for a reason:

- Projects go above work experience when they prove the top priorities better
  than any job does (common early in a career or when changing field).
- Drop the projects section when no project covers a priority, a must-have, or a
  differentiator that the jobs don't already cover.
- Education goes above work experience only for students and recent graduates,
  or when the report says the degree is a key filter.
- Skills stay last; they support the bullets, they don't replace them.

## Hero

- Name and contact details as in the applicant's files. The template's hero is
  a fictional placeholder; if the files have no contact details, ask for them.
- Role line: a short, true headline for the applicant that matches the target
  role, using the posting's wording where it truthfully describes the applicant
  (for example "Data Scientist" for someone whose work was data science under
  another title). Never a title the applicant can't defend, and never the exact
  posting title if it overstates their level.
- Photo: use one only if the applicant's files include a photo of them, and
  the report's language and market don't point to a market where photos are
  unusual (United States, United Kingdom, Ireland, Canada, Australia). Copy it
  into `assets/` in the build folder and add `photo=<file name without
  extension>` to the hero. Otherwise, no photo.

## Summary

The summary is an argument for why the applicant is not the median applicant,
not a career history. Two or three sentences, at most 45 words, no first person.

- **Sentence 1, the credibility marker:** who the applicant is in the role's
  terms (the report's archetype), accurate years of experience worked out from
  the dates in the files, the domain, a scale or brand anchor, and the posting's
  main keyword.
- **Sentence 2, the differentiators:** the differentiation vector from the
  plan, the one or two rare or hard things from the files that set the
  applicant apart from the median applicant, in the report's outcome language.
- **Sentence 3 (optional):** what the applicant wants to do in this role.
- Follow the report's Tone: **safe** puts credentials and proven outcomes first;
  **bold** opens with the differentiating claim.
- It must not claim anything the bullets below don't prove.
- Banned: passionate, results-driven, dynamic, experienced professional, proven
  track record, team player, self-motivated, go-getter, synergies, hit the
  ground running, thrives in, demonstrated ability to, highly motivated,
  detail-oriented, strong communicator, out-of-the-box thinker. Each stands in
  for a concrete fact: write the fact instead.

## Work experience and projects

- Reverse chronological within each section. Keep every job title, employer,
  type, location, and date exactly as in the files.
- Bullets per entry follow relevance and recency: the most relevant recent role
  gets the most (three to five); older or less relevant roles get one to three.
  A job with nothing relevant still appears, with one or two bullets, so the
  timeline has no gap.
- Inside an entry, order bullets by relevance to this role, not by date or
  size: the bullet that best proves P1 or the top differentiator comes first.
- The first bullet of the most recent role is the most-read line on the page
  after the summary. Put the strongest differentiator the applicant has there,
  if that role has one.

### Job titles

Background checks and reference calls confirm the employer and dates; some also
confirm the title, from HR records. So the official title stays, word for
word, and is what a check would find.

- When the official title hides the function (a grade such as "Associate" or
  "Analyst II", a generic "Consultant", an internal name), add a functional
  label in brackets after it, for what the files show the applicant did:
  "Associate (Data Engineering)", "Consultant (Machine Learning)". It helps the
  reader and the parser without changing the title.
- The label names the function, never a higher level: no "(Lead ...)" or
  "(Senior ...)" the title doesn't have.
- Skip the label when the title already says the function, and for a
  traditional French company unless the title is actually misleading.
- Translate a title into the CV's language only to its standard equivalent;
  if there is none, keep the original.
- The hero role line is where the applicant is positioned for the target role;
  the job entries record what they were called.

### Differentiator or proof of competence

Type every planned bullet before writing it:

- **Differentiator:** rare, hard, or top-priority work that most applicants
  for this role can't credibly claim; it serves a differentiator or a top
  priority with strong evidence by the report's definitions.
- **Proof of competence:** the table stakes the role expects. Necessary, never
  the selling point.

The required mix:

- the most recent role (or the most relevant one, if it is a career change):
  at least two differentiators, the first one leading;
- earlier roles: mostly proofs of competence is fine;
- the whole CV: at least four differentiators.

If the files can't support four, don't dress proofs of competence up as
differentiators. Write the honest bullets, note the gap in the plan, and say
it in the delivery message.

### Bullet anatomy

Follow the report's emphasis:

- **Methods-led:** the method or approach, how it was validated, then the result
  it produced. Name the technique precisely.
- **Application-led:** what was built or run, with which tools, then how it
  performed in use (scale, reliability, users, time to production).
- **Results-led:** the outcome first (money, time, adoption, a decision), then a
  few words on how.

Follow the report's vocabulary:

- **Specialist:** precise field terms, no explanations; a bullet may carry a
  method, its validation, and a result.
- **Standard:** common industry terms; one main idea per bullet, with a technical
  detail or two.
- **Plain:** short, readable by a non-specialist; translate technical terms into
  what they achieved and keep only the tool names the posting names.

For every bullet:

- Start with a strong past-tense verb (present tense for a current role). No
  pronouns, no "responsible for".
- Every bullet states a result: a number when the files have one, otherwise a
  qualitative outcome (adopted by the team, replaced the manual process, used
  in production). The method or stack is added per the emphasis above; when a
  bullet must shrink, cut method detail before the result.
- At most one subordinate clause. Two ideas make two bullets.
- **Verbs:** no action verb more than twice in the whole CV, and never twice
  within one entry. Plan the verbs before drafting.
- **Attribution:** pick the verb by what the applicant actually did, using this
  ladder, and when unsure, go one step down:
  - Drove / Owned: the main driver, accountable for the outcome.
  - Led: the main driver, with others doing part of the work under their
    direction.
  - Built / Shipped / Implemented: delivered the work themselves.
  - Contributed to: one of several people behind the outcome.
  - Supported: helped someone else who drove it.
- One to two lines in the rendered PDF. Three lines only for the single most
  important bullet. A last line holding one or two words wastes a line: reword
  until it fits or fills.
- Numbers only from the files or the applicant's answers, and only the kind the
  report's quantification line asks for. Keep "about" (~) when the source is
  approximate.
- **Every number gets one comparator**, so it means something: a baseline
  ("from 450 ms to 250 ms"), a scale ("across 12M daily requests"), or a time
  window ("per day"). One is required, a second is optional, a third is
  clutter. A bare number is weak; ask for the comparator in step 4 if the files
  lack it, and drop the number if no comparator exists.
- Scope words must also fit the report's level signals.

### Keywords

- Every keyword in the report's "Must appear" list goes into a bullet that
  proves it, if the applicant has the evidence.
- Use the posting's exact wording. An "Also written as" variant is fine when the
  applicant's material uses it, but prefer the posting's term in at least one
  place.
- A keyword appears at most two or three times in the CV. Repetition beyond that
  reads as stuffing and adds nothing for a parser.
- Never add a keyword the applicant has no evidence for. The one exception: a
  Must have or Nice to have keyword the files never mention, which the applicant
  confirmed in the step 4 question. It goes in the skills section only, unless
  they also described real work with it, which can then be a bullet.

### Bold

Recruiters skim a CV in seconds, mostly the start of each bullet. A few bold
words give that skim something to land on. Bold lightly: too much bold cancels
itself out and reads as keyword stuffing.

- **What to bold:** the report's keywords where a bullet proves them (Must have
  first, then the differentiators, then Nice to have), and key results
  or numbers ("\textasciitilde 10 TB/day"). Bold the keyword or a short phrase
  around it, at most about five words, never a whole clause.
- **How much:**
  - at most one bold phrase per bullet, and many bullets get none;
  - about 6 to 10 on a one-page CV (up to about 14 on two pages);
  - each keyword bolded once in the whole CV, at its strongest bullet;
  - at most one or two in the summary.
- **Where:** mostly in the first bullets of the most relevant entries. Little or
  none in tangential entries. Never in the hero, headings, or the skills section
  (it is already a keyword list).
- **Register:** with Plain vocabulary, or a French or descriptive market, use
  fewer (about 3 to 5).
- **Only bold:** no italics, underlining, color, or highlighting inside bullets.
- **The skim test:** read only the bold phrases, top to bottom. In about ten
  seconds they should say why the applicant fits this role. If they read like a
  list of tools, swap some for the results those tools produced.
- In LaTeX: `\kw{...}`, never `\textbf`. The log line "Resume fit: N keywords"
  gives the count to check against the limits. For the fewer-bold registers,
  `\renewcommand{\keywordFont}{}` in the preamble turns every `\kw` to plain
  text at once if even a few would be too many. Bold text is wider, so recompile and check the
  page fit after adding it.

## Education

- Keep every degree, with the school, degree name, and dates as in the files.
- Add a thesis, specialization, or coursework line only when it proves a
  priority or must-have that nothing else on the CV covers, and the template
  has room.

## Skills

- Exactly three groups, in this order:
  1. **Technical Stack:** languages, tools, frameworks, platforms, in order of
     relevance to the role; parenthetical sub-lists are fine for clusters
     ("Python (pandas, NumPy)").
  2. **A domain group** whose label a hiring manager in this field recognizes at
     once, derived from the posting: for example "Quantitative Methods" for a
     quant role, "Domain Expertise" for data science, "MLOps \& Reliability" for
     a platform role.
  3. **Languages:** spoken languages only, each with its level and any
     certificate.
- Label names short enough for the label column.
- Inside each category, order by the report: the posting's Must have and Nice to
  have skills the applicant has come first, in the posting's wording.
- Drop skills that are irrelevant to this role and take space. Keep spoken
  languages.
- Only skills the applicant actually has: those the files show, plus those the
  applicant confirmed when asked (step 4 of the skill).

## Language

Write the whole CV in the language the report names, including section titles
and dates. For French: "Expérience professionnelle", "Formation", "Projets",
"Compétences", and month names in French.

## Final review against the report

Before delivering, read the rendered page as the reader the report describes
("who reads the CV first"):

- Do the top third of the page and the first bullet of the latest role show the
  top priorities?
- Is the report's biggest risk avoided?
- Does every must-have the applicant has appear in a bullet doing real work?
- Are emphasis, vocabulary, and level consistent from top to bottom?
- Does every skill in the skills section show up in a bullet, or at least in
  the posting? A skill no bullet backs is weak; one irrelevant to the posting
  is noise.
- Are the verb, clause, comparator, and attribution rules met everywhere?
- Does the bold pass the skim test, within the limits in "Bold"?
- Does the summary's second sentence carry the differentiation vector, and does
  a bullet below prove it?
- Is the differentiator mix met (two in the most recent role, four in all), or
  is the gap noted?
- Do quantification and density match the report's calibration?
- **Every number on the page** appears in the applicant's files or in their
  answers in this chat, with the same meaning and comparator; "about" is kept
  where the source is approximate. Check each one; remove any that doesn't.
