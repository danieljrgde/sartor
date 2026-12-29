<!-- Fictional examples for calibrating the writing rules. The applicant, companies, and numbers are invented: never copy their wording, facts, or figures into a real CV. -->

# Examples

The same raw material, written for different reports. The point is what
changes between versions, and why: the applicant's experience never changes,
only the calibration does.

## The raw material

What the applicant's files say about one job, before any tailoring:

> Northwind Freight (logistics), Data Engineer, Jan 2023 - Present. Built alone
> a new ingestion pipeline for carrier tracking data, replacing a nightly cron
> script that failed several times a month. Airflow on AWS, Spark on EMR, about
> 2 TB/day from 14 carriers, 30 DAGs generated from one template, failures
> isolated per carrier. On-call pages went from about 12 a month to 2. Also,
> on my own initiative, built a gradient-boosting model predicting delivery
> delays, validated on the last three months held out by time; mean absolute
> error 29 min vs 41 min for the planners' rule of thumb. The ops team now
> uses it for daily planning.

## One experience, five calibrations

Each one starts from a message in plain words (see "Writing a bullet"
in the writing guide), then takes the form the report asks for. All of them
are sentences, and all of them fill one line or more than one and a half.

**1. Methods-led, Specialist, US market** (an ML research role: heavy
quantification, medium-high density):

> Built a gradient-boosting model that predicts delivery delays with a mean
> absolute error of 29 minutes, against 41 for the planners' rule of thumb,
> tested on three held-out months and now used in daily planning.

- Message: "Planners guessed delays with a rule of thumb; I built a model that
  is clearly better on data it had never seen, and they switched to it."
- Leads with the method, and says how it was validated, because that is what
  makes the number credible to a technical reader.
- "Against 41 for the planners' rule of thumb" spells the comparator out; "MAE
  29 vs 41" would make the reader decode it.

**2. Application-led, Standard, UK market** (a data engineering role: moderate
quantification, medium density):

> Replaced a nightly script that kept failing with Airflow DAGs on AWS (EMR,
> Spark) that load ~2 TB a day and isolate each carrier, so one failure no
> longer stops the rest; on-call pages fell from ~12 to 2 a month.

- Leads with what was built, then how it performed in use.
- "So one failure no longer stops the rest" explains why the design matters.
  "With per-carrier failure isolation" states it and leaves the reader to work
  out the benefit.
- The posting's stack appears as literal words, inside the sentence. Two
  figures; the 30 DAGs and 14 carriers stay out because they add nothing here.

**3. Results-led, Plain** (a data analyst role, CV screened by HR):

> Gave the operations team a delay forecast they now use in daily planning,
> about 30% more accurate than the old rule of thumb.

- Leads with the outcome for the user. The method disappears because this
  reader can't weigh it. One full line, no wrap.
- "About 30%" is (41 - 29) / 41, a restatement of the files' numbers, not a new
  figure. Rounding a figure the files give is fine; estimating one is not.

**4. Traditional French company**, in French (light quantification, fuller
sentences):

> Conception, en toute autonomie, d'un modèle qui prévoit les retards de
> livraison, testé sur trois mois de données récentes puis adopté par l'équipe
> d'exploitation, qui l'utilise chaque jour pour sa planification.

- Opens with an action noun, the French form; "Conçu un modèle" is not one.
- Ownership and adoption carry the bullet. No number: this reader trusts the
  adoption more than an error rate.

**5. Brazilian tech company**, in Portuguese (moderate quantification):

> Desenvolvimento de um modelo de machine learning que prevê atrasos de entrega
> com erro médio de 29 minutos, contra 41 da regra prática anterior, e que a
> equipe de operações usa todos os dias no planejamento.

- Impersonal action noun, then real verbs ("prevê", "usa") so the sentence
  stays light.
- "Machine learning" stays in English because people there say it; "erro médio"
  is Portuguese for the same reason.

## From unreadable to readable

Each "before" follows the rules on keywords, numbers, and tools, and still
fails: a stranger can't say what was done or why it mattered.

| Before | What goes wrong | After |
|---|---|---|
| Implemented gradient-boosting models (one per carrier, time holdout) to estimate delays for 14 carriers; accepted by ops, generated daily usage. | Fragments in brackets and after a semicolon; "generated daily usage" is nobody's English; no sense of whether it worked. | Example 1. |
| Combined template generation and per-carrier isolation, with Airflow, to load tracking data, using retries to contain failures and allow reruns. | Five ideas, no problem, no outcome. "Allow reruns" means nothing to an outsider. | Example 2. |
| Construí modelo de aprendizado de máquina (reforço de gradiente) para previsão de atrasos, viabilizando o primeiro planejamento desse tipo. | First person; technical terms nobody says in Portuguese; a missing article; "desse tipo" refers to nothing. | Example 5. |
| Used an LLM as judge with embeddings search to pick categories, with cache. | A list of techniques: for what, and did it help? | Say what was being categorized and for whom, how the check works in a few words, and what it changed. If the files don't say what it changed, ask in step 4. |

A bullet can also fail by saying nothing more after its first line:

| Padded to two lines | Cut to one |
|---|---|
| Built an alerting API for the data pipelines, which colleagues on the operations team then started to use in their own projects, so that none of them had to write that same logic again in their own code. | Built an alerting API for the data pipelines that colleagues on the operations team now use in their own projects. |

Everything after "projects" follows from "use": the reader learns nothing from
it. With a second fact in the files (how many projects, an incident it caught),
two lines would be right.

## A plan, in short

The shape of `plan.md` for the report in example 2 (a UK data engineering
role):

```
Hard filters
- 3+ years in data engineering (strict): met, 3 years 11 months from the dates.
- Right to work in the UK (strict): unclear -> ask.

Gaps
- None.

Differentiation vector
- Sole builder of a production pipeline at ~2 TB/day, with the reliability
  result to show for it (D1).
- Built a model the ops team adopted, so data engineering plus ML that
  reached users (not in the report's D list; median applicants rarely
  have it).

Priorities
- Reliable pipelines (P1): strong, Northwind rebuild.
- ...

Page plan
Foreground: pipelines in production, so Northwind leads with five lines on
them; the web analytics job (to cut) keeps one bullet. 13 bullets in all. Biggest risk, "a model
builder who can't run systems": answered by the first bullet.

Northwind Freight, 4 bullets (message -> what it proves)
1. "The nightly load kept breaking; I rebuilt it so one carrier's failure no
   longer stops the others, and the team is woken up far less."
   -> reliability (P1), Airflow (K1), Spark (K3). Differentiator. Two lines.
2. "Planners guessed delays; I built a model that beats their rule, and they
   use it every day."
   -> impact on users (P4), the vector's second line. Differentiator. Two lines.
3. ...

Mix: 2 differentiators in the lead role, 2 more in earlier roles. Met.

Bold
- Airflow, Spark: Northwind bullet 1. Data quality: Northwind bullet 3. ...

Left out
- Streamlit dashboard, from the old CV: serves no priority. The thesis replaces
  it, because it proves one (noisy text data, P3).
- Kafka: the answer didn't say whether it was used or only studied.

Expect to be asked
- How the 29-minute error was measured (three months held out by time).
```

## Smaller fixes

| Rule | Before | After |
|---|---|---|
| Every number has a comparator | Reduced pipeline failures by 80%. | Cut on-call pages from ~12 to 2 a month. |
| The verb matches what was done | Led the migration to Airflow. (one of three engineers) | Contributed to the migration to Airflow, owning the 14 carrier DAGs. |
| No stock phrases in the summary | Results-driven data engineer passionate about scalable pipelines. | Data engineer with nearly 4 years building production pipelines in logistics, at up to 2 TB/day. |
| Bold marks posting keywords only | Loaded **~2 TB a day** with Airflow and Spark... | Loaded ~2 TB a day with **Airflow** and **Spark**... |
| The official title stays | ~~Senior Data Engineer~~ (files: "Analyst II") | Analyst II (Data Engineering) |

## In LaTeX

Example 2 as it goes into `sections/work-experience.tex`, with the
posting's keywords in bold (Airflow and Spark, not the figures) and the special
characters escaped:

```latex
\item Replaced a nightly script that kept failing with \kw{Airflow} DAGs on AWS
  (EMR, \kw{Spark}) that load \textasciitilde 2 TB a day and isolate each carrier, so
  one failure no longer stops the rest; on-call pages fell from
  \textasciitilde 12 to 2 a month.
```
