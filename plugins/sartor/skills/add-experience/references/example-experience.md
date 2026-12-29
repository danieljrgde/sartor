<!-- Fictional example of the format and the level of detail. Never copy its facts. It has one work entry; a real job file usually has two to five. -->

# Data Engineer at Northwind Freight (Jan 2023 - Present)

## Facts
- **Type:** job
- **Official title:** Data Engineer
- **Function:** data engineering, with some machine learning
- **Organization:** Northwind Freight
- **Department or team:** Data Platform
- **Location:** Lyon, France
- **Work model:** hybrid, 3 days on site
- **Start:** Jan 2023
- **End:** Present (as of Nov 2026)
- **Contract and hours:** permanent, full-time
- **Reported to:** the Head of Data
- **Team size:** 4 (Head of Data, 2 analysts, me)
- **People managed:** none
- **Working languages:** English with the operations teams, French in the data team
- **Reason for leaving:** n/a

## At a glance
I was the only data engineer of a mid-size freight company. I rebuilt how it
loads tracking data from its carriers.

| ID | Work | My part | Main result | Search words |
|---|---|---|---|---|
| W1 | Carrier ingestion pipeline | alone | on-call pages fell from about 12 to 2 a month | logistics, ETL, data pipeline, orchestration, Airflow, Spark, AWS, reliability |

## Context
- **Organization:** Northwind Freight moves goods by road in 6 European countries; about 900 employees; its customers are retailers.
- **Team:** Data Platform gives the operations teams their data. I worked most with the operations manager.
- **Goal of the role:** I was hired to make carrier tracking data reliable.
- **Situation at the start:** one Python script, run by cron every night, loaded all carriers. When one carrier's file was late or broken, nothing was loaded for any carrier.
- **How the work was organized:** two-week sprints, a daily 15-minute meeting in English.
- **What changed over time:** from Oct 2023 I also ran the pipeline's on-call.

## Work

### W1. Carrier ingestion pipeline (Northwind Freight, Jan 2023 - Sep 2023)
- **In one sentence:** I replaced the nightly script that loaded carrier tracking data with a pipeline that loads each carrier separately, for the operations teams.
- **Search words:** ETL, ELT, data ingestion, orchestration, batch processing, Airflow, Spark, EMR, AWS, S3, data quality, reliability, logistics
- **Problem:** the script failed about 4 times a month, and the operations teams then planned the day without tracking data.
- **Goal:** tracking data for every healthy carrier by 6:00 each day. The Head of Data set this target.
- **My part:** alone. I designed, wrote, and deployed the pipeline. The Head of Data reviewed the design once. The infrastructure team created the AWS accounts.
- **People:** the operations manager listed the carriers by priority; one contact at each carrier for file formats.
- **Timeline:** design Jan 2023, first 3 carriers in Mar 2023, all 14 in Sep 2023; about 80% of my time.
- **Data or inputs:** tracking events from 14 carriers, about 2 TB a day in total, as CSV and JSON files over SFTP; dates came in 5 formats.
- **What I did:**
  1. I listed the 14 carriers' formats and failure causes from 6 months of logs.
  2. I wrote one Airflow DAG template and a configuration file per carrier, which generates 30 DAGs.
  3. I moved the transformations from pandas to Spark on EMR.
  4. I added checks on row counts and missing dates before each load.
- **Decisions:** Airflow or AWS Step Functions; I chose Airflow because the analysts could read the DAGs. I decided; the Head of Data agreed.
- **Methods:** templated DAG generation; idempotent daily partitions.
- **Evaluation:** both systems ran in parallel for 3 weeks, and I compared row counts per carrier.
- **Stack:**
  - Python: all pipeline code
  - Airflow 2 (AWS MWAA): scheduling and retries
  - Spark on EMR: transformations
  - S3: storage
- **Engineering:** Git; no code review, because I was the only engineer; 60 unit tests with pytest; GitHub Actions ran the tests and deployed the DAGs.
- **Production:** daily schedule on AWS; Slack alerts on failure; I was on call for it.
- **Problems solved:** Spark jobs ran out of memory on the largest carrier. I split its load by region, and the job then finished in 25 minutes.
- **Results:**

  | Result | Compared to | How it was measured | Exact or about |
  |---|---|---|---|
  | 2 on-call pages a month | 12 a month with the old script | pager history, 6 months before and after | about |
  | 14 of 14 carriers loaded by 6:00 | target set by the Head of Data | Airflow run times, Oct 2023 | exact |

- **Users and audience:** 25 operations planners use the data every morning. I presented the pipeline to the operations managers, in English, in Sep 2023.
- **Status:** in production, as of Nov 2026.
- **Limits:** batch only, no streaming. I did not administer the EMR or AWS accounts.

## Practices
| Topic | Answer | Detail | Where |
|---|---|---|---|
| Worked alone | yes | the only engineer | W1 |
| Led people | no | - | - |
| Led technically or coordinated | yes | I chose the design; nobody else wrote code | W1 |
| Worked with other teams | yes | operations, infrastructure | W1 |
| Worked with clients or external partners | yes | contacts at 14 carriers, about file formats | W1 |
| Gathered requirements | yes | 3 meetings with the operations manager | W1 |
| Planned or estimated work | yes | the order in which carriers moved | W1 |
| Presented results | yes | once, to the operations managers | W1 |
| Wrote documentation | yes | a guide to add a carrier | W1 |
| Working language | yes | English and French | all |
| Interviewed candidates | yes | 4 candidates for an analyst role, 2024 | - |
| Onboarded colleagues | yes | 1 analyst, 2024 | - |
| Mentored | no | - | - |
| Gave training or talks | unknown | - | - |
| Started something on my own initiative | yes | the checks before each load | W1 |
| Used AI assistants | yes | GitHub Copilot, for test cases; I reviewed all its output | W1 |
| Code review given | no | - | - |
| Code review received | no | the design was reviewed once, not the code | W1 |
| Unit tests | yes | 60, pytest | W1 |
| Integration or data tests | yes | row counts and missing dates, before each load | W1 |
| CI/CD | yes | GitHub Actions | W1 |
| Deployment | yes | I deployed the DAGs | W1 |
| Serving or APIs | no | - | - |
| Monitoring | yes | Slack alerts on failure | W1 |
| Incidents or on-call | yes | since Oct 2023, about 2 pages a month | W1 |
| Scalability | yes | from pandas to Spark, for about 2 TB a day | W1 |
| Cost control | not asked | - | - |
| Security or privacy | n/a | no personal data | - |
| Data quality checks | yes | row counts, missing dates | W1 |
| Open source | no | - | - |

## Beyond the work
- **Interviews:** I interviewed 4 candidates for an analyst role in 2024, on SQL.
- **Onboarding:** I onboarded 1 analyst in 2024, over 2 weeks.

## Skills index
| Skill | Kind | How I used it | Depth | Where |
|---|---|---|---|---|
| Python | language | all pipeline code | daily, 9 months | W1 |
| Airflow | tool | 30 generated DAGs, on AWS MWAA | daily, 9 months | W1 |
| Spark | tool | transformations on EMR | weekly, 6 months | W1 |
| pytest | tool | 60 unit tests | during W1 | W1 |
| Data quality checks | method | row counts and missing dates before each load | designed them | W1 |
| Logistics | domain | carrier tracking data | since 2023 | W1 |

## Limits and confidentiality
- **Must not appear on a CV:** the carriers' names.
- **Clients:** n/a
- **Do not claim:** streaming, AWS administration, managing people.

## Open questions
- How much did the pipeline cost to run, compared to the script?
- Did you give any training or talk?

## Sources
- Interview, 12 Nov 2026
- design-note.pdf
