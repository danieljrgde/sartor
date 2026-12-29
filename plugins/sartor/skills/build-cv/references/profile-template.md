# Profile template

`profile.md` sits in the applicant's archive and holds the facts that must be
the same on every CV. Experience files say what was done; the profile settles
what each thing is called and when it happened. build-cv copies from it, and
`check_cv.py` compares the CV with it, so keep the headings and columns as below.

```markdown
# Profile

## Contact
- Name:
- City, country:
- Phone, email, links:
- Work authorization:

## Jobs
| Official title | Function | Employer | Type | Location | Dates |
|---|---|---|---|---|---|
| Analyst II | Data Engineering | Northwind Freight | Full-time | Lyon, France | Jan 2023 - Present |

## Education
| Degree | School | Level | Dates |
|---|---|---|---|
| M2, Statistics | Example University | Master's | 2020 - 2022 |

## Languages
- French (native), English (C1)

## Skills
| Skill | Used in |
|---|---|
| SQL | Northwind Freight: carrier reports |
| Kafka | no project |
| Scala | not used |

## Clients
| Client | On a CV |
|---|---|
| Example Hotels | a global hotel group |

## Preferences
- Photo: never / only where the market expects it / always
```

## Rules

- **Function** is the label shown in brackets after a title that hides the work,
  or "-". It names what the job was, in general terms ("Machine Learning"), and
  it is the same on every CV. It is never adapted to a posting.
- **Skills** lists only what the experience files leave open. "Used in" names the
  work; "no project" means confirmed with no work described (skills section
  only); "not used" means don't ask again and don't list it.
- **Clients:** the client's name when it may be named, otherwise the description
  to use.
- Every line comes from the applicant's files or answers. Where the files
  disagree or are silent, write "to confirm" and never guess.
