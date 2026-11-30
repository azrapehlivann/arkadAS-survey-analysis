# arkadAS: Student Insurance Package Concept

A two-person group project from a summer internship (July 2026) in a bancassurance unit. We designed a student-friendly package for university students, aged 18 to 25, that combines insurance cover with everyday assistance services and is offered through a bank's mobile app. The goal is long-term customer acquisition: build the relationship at the student stage and keep it through graduation and beyond.
This repository holds my part of the data work: the analysis of a short survey we ran to test demand for the concept.

## What the project covered

- Competitor and market review, including local and international student packages
- A tiered package design (core cover, extended cover, optional modules)
- Pricing logic: cover priced as probability x average payout, services priced as usage rate x unit cost
- Risk controls and regulatory considerations
- A final presentation to company managers

The concept itself is not published here.

## Survey analysis

- **Sample:** 36 respondents (fellow interns)
- **Questions:** willingness to pay, and up to three most-wanted items from a list of 12

| Finding | Result |
|---|---|
| Open to paying | 32 of 36 (89%) |
| Interested in nothing | 0 of 36 |
| Most wanted item | Psychological support / therapy (21 of 36 respondents) |
| Next most wanted | Erasmus / visa support (17), phone / laptop insurance (14) |
| Classic accident / hospital cash | 0 picks |

![Willingness to pay](willingness_to_pay.png)
![Most wanted items](most_wanted_features.png)

### Limitations

- The sample is small and made up of interns, not a random sample of students.
- Responses were collected through a messaging app and were not anonymous, so willingness to pay is probably overstated.
- One item (tuition-loss cover) received no picks, but respondents asked what it meant, so the result may reflect confusion rather than lack of need.
- Percentages describe this sample only and should not be generalized to all students.

## Run it

```bash
pip install -r requirements.txt
python analysis.py
```

The script uses the aggregated counts. To rerun on raw responses, load an anonymized CSV with pandas and replace the two series with `value_counts()` of the matching columns. Do not commit raw responses that contain names, phone numbers or other personal data.

## Tools

Python, pandas, matplotlib
