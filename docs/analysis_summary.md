# Exploratory Data Analysis Summary

## Dataset quality

- Valid customer records: 2,200.
- Original dataset fields: 15.
- Customer ID range: C00001–C02200.
- Missing cells among valid customers: 0.
- Duplicate customer IDs: 0.
- Blank/footer/LMS instruction rows are excluded based on the customer ID format.

## Overall customer outcomes

- Churned: 643 (29.23%).
- Retained: 1,557 (70.77%).
- Average tenure: 30.89 months.
- Average monthly spend: INR 4,815.42.
- Average satisfaction score: 3.04/5.

## Segment and region observations

| Segment | Churned | Customers | Churn rate |
|---|---:|---:|---:|
| Growth | 227 | 755 | 30.07% |
| Premium | 216 | 729 | 29.63% |
| Value | 200 | 716 | 27.93% |

| Region | Churned | Customers | Churn rate |
|---|---:|---:|---:|
| East | 142 | 439 | 32.35% |
| West | 137 | 454 | 30.18% |
| South | 140 | 477 | 29.35% |
| North | 112 | 412 | 27.18% |
| Central | 112 | 418 | 26.79% |

## Descriptive comparisons by outcome

| Indicator | Retained mean | Churned mean |
|---|---:|---:|
| Satisfaction score | 3.12 | 2.82 |
| Days since last purchase | 58.03 | 63.97 |
| Payment failures in 90 days | 1.85 | 2.27 |
| Support tickets in 90 days | 3.34 | 3.83 |
| App logins in 30 days | 17.86 | 17.14 |

## Interpretation and boundaries

The observed churn rate is 29.23%. East has the highest regional churn rate (32.35%), while Central has the lowest (26.79%). Growth has the highest segment churn rate (30.07%), but the difference between segments is small. Churned customers have lower mean satisfaction, somewhat more payment failures, and more support tickets than retained customers.

These are descriptive associations, not proof that any variable causes churn. Results describe only the supplied anonymised dataset and should not be generalised without additional evidence.

Run python -m scripts.generate_analysis to recreate the analysis figures and JSON summary locally.
