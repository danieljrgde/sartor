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

## One bullet, four calibrations

**1. Methods-led, Specialist, US market** (an ML research role at a US
logistics-tech company: heavy quantification, telegraphic density):

> Built a gradient-boosting delay forecaster validated on a time-based
> holdout, cutting mean absolute error from 41 to 29 min vs. the planners'
> heuristic; adopted for daily planning.

- Leads with the method and the validation design, because that is what makes
  the number credible to a technical reader.
- The comparator is the baseline the model beat, not the data size.
- "Time-based holdout" is the one detail that separates this from a shuffled
  cross-validation; at Specialist, it stays without explanation.

**2. Application-led, Standard, UK market** (a data engineering role:
moderate quantification, medium density):

> Replaced a failure-prone nightly script with 30 templated Airflow DAGs on
> AWS EMR/Spark, ingesting ~2 TB/day from 14 carriers and cutting on-call
> pages from ~12 to 2 a month.

- Leads with what was built and the architectural decision (monolith to
  templated DAGs), then how it performed in use.
- The posting's stack (Airflow, AWS, EMR, Spark) appears early, as literal
  tokens.
- Two anchors (volume and pages) because both earn their place here; at
  moderate quantification, a third (14 carriers) is the most it should carry.
- The "~" stays because the source says "about".

**3. Results-led, Plain** (a data analyst role in an operations team, CV
screened by HR):

> Gave the operations team a delivery-delay forecast they now use for daily
> planning, about 30% more accurate than their previous rule of thumb.

- Leads with the outcome for the user and the adoption; the method shrinks to
  nothing because the reader can't weigh it.
- "About 30% more accurate" is (41 - 29) / 41, a restatement of the files'
  numbers, not a new figure. Rounding a figure the files give is fine;
  estimating one they don't give is not.

**4. France, descriptive register**, in French (a "Chargé(e) de projets data"
role at an industrial group: light quantification, fuller sentences):

> Conçu de façon autonome un modèle de prévision des retards de
> livraison, validé sur des données récentes, puis adopté par l'équipe
> d'exploitation pour sa planification quotidienne.

- A complete sentence about ownership ("de façon autonome"), process,
  and the stakeholder outcome (adoption). Telegraphic, number-dense bullets
  read as *trop commercial* in this register.
- No number: adoption is the outcome this reader trusts. Forcing "-29 %" here
  would hurt more than help.
- The method moves to the background as context ("validé sur des données
  récentes").

## The archive swap

The applicant's old CV, written for general data engineering, lists under
Projects: "Built a personal finance dashboard in Streamlit." The report is for
an NLP engineer role (top priority: fine-tuning transformer models on noisy
real-world text).

Step 3 asks: is there something in the files, not on the old CV, that proves
this role's priorities better? The files hold a master's thesis: a BERT-based
classifier fine-tuned on 1.2M customer-support tickets with heavy class
imbalance and custom preprocessing. It goes in; the dashboard goes out.

In the plan:

```
Projects
- Thesis, ticket classification -> P1 strong (fine-tuning, noisy text),
  K2 (BERT), K5 (class imbalance). Differentiator. Replaces the Streamlit
  dashboard (serves nothing in the report).
```

No new work, no exaggeration: only the audit question, asked before any
bullet was edited.

## A plan, in short

The shape of `plan.md` for the report in example 2 (a UK data engineering
role):

```
Hard filters
- 3+ years in data engineering (strict): met, 3 years 11 months from the dates.
- Right to work in the UK (strict): unclear -> ask.

Differentiation vector
- Sole builder of a production pipeline at ~2 TB/day, with the reliability
  result to show for it (D1).
- Built a model the ops team adopted, so data engineering plus ML that
  reached users (not in the report's D list; median applicants rarely
  have it).

Northwind Freight, 4 bullets
1. Templated DAGs replacing the cron script -> P1, K1 Airflow, K3 Spark. Differentiator.
2. Delay model adopted by ops -> P4, the vector's second line. Differentiator.
3. Per-carrier data checks -> P2, K6 data quality. Proof of competence.
4. ...

Mix: 2 differentiators in the latest role, 2 more in earlier roles. Met.
```

## Before and after

| Rule | Before | After |
|---|---|---|
| Every number gets one comparator | Reduced pipeline failures by 80%. | Cut on-call pages from ~12 to 2 a month. |
| Attribution matches what was done | Led the migration to Airflow. (the files: one of three engineers) | Contributed to the migration to Airflow, owning the 14 carrier DAGs. |
| At most one subordinate clause | Built a model, which predicted delays, using gradient boosting, which the ops team adopted after a pilot. | Two bullets: the model and its validated result; the adoption. |
| The result survives compression | Used Python, Spark, Airflow, and AWS EMR to process data. | Ingested ~2 TB/day on Airflow and EMR/Spark with failures isolated per carrier. |
| No banned summary phrases | Results-driven data engineer passionate about scalable pipelines. | Data engineer with nearly 4 years building production pipelines in logistics, at up to 2 TB/day. |
| Verbs: at most twice in the CV, once per entry | Built..., Built..., Built... | Built..., Replaced..., Shipped... |
| The official title stays | ~~Senior Data Engineer~~ (files: "Analyst II") | Analyst II (Data Engineering) |

## In LaTeX

Example 2 as it goes into `sections/work-experience.tex`, with one light bold
and the special characters escaped:

```latex
\item Replaced a failure-prone nightly script with 30 templated
  \kw{Airflow DAGs} on AWS EMR/Spark, ingesting \textasciitilde 2 TB/day from
  14 carriers and cutting on-call pages from \textasciitilde 12 to 2 a month.
```
