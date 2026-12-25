# HarborView | Which retention actions fit a 60-hour budget?

[View the 15-slide group presentation](Presentation.pdf) · [View the dashboard image](dashboard.png)

Revenue fell from $49.0M to $44.3M. Management had $18,000 and 60 staff hours to respond. Were experienced employees leaving because of issues the company could address? Could lost orders explain the sales decline independently?

**Our recommendation was to spend $8,500 and use 58 hours** on a Production retention pilot and a review of lost orders. Only two hours would remain, so the unused $9,500 could not fund another proposed action within the time limit.

## Where departures were concentrated

We used Excel to review 311 HR records from the course dataset and excluded 16 dismissals for cause. We compared 88 voluntary departures with 207 active employees.

| Group | Voluntary exits | Records included | Exit share |
|---|---:|---:|---:|
| Production | 75 | 201 | 37.3% |
| All other departments | 13 | 94 | 13.8% |
| Overall | 88 | 295 | 29.8% |

These shares describe the historical sample. Calculating annual turnover would require headcount by period. The data also cannot establish that departures caused the revenue decline.

![Tableau dashboard comparing departments, Production teams, employee survey measures and exit reasons](dashboard.png)

## Why we chose a department pilot

In Orange, we compared a decision tree and k-nearest neighbors against a constant classifier using five-fold cross-validation. Predicting that everyone stayed already achieved 70.2% accuracy. The best tree scored 69.8% and identified 29 of 88 leavers. Only 29 of the 59 people flagged actually left, so we avoided using individual predictions to select employees for intervention.

The team also clustered 207 active employees. Two clusters produced the highest silhouette score (0.58). A group of 15 showed lower engagement and more late days. We proposed stay interviews to understand their experience. Cluster membership does not establish that someone will leave.

## How many exits should we plan for?

Exponential smoothing with α = 0.9 gave the lowest mean absolute error among the tested forecasts over 2013–2018. We used its forecast of roughly seven Production exits for 2019 as a planning estimate.

## How we allocated the budget

Excel Solver maximized expected departures avoided subject to the budget and time limits. We required stay interviews and a lost-order review to investigate both issues.

| Selected action | Cost | Hours |
|---|---:|---:|
| Publish internal vacancies and promotion criteria | $2,000 | 12 |
| Review teams with high turnover | $1,500 | 12 |
| Make schedules more predictable | $1,000 | 10 |
| Conduct stay interviews | $1,000 | 8 |
| Review lost orders | $3,000 | 16 |
| **Total** | **$8,500** | **58** |

The three retention actions address reasons cited by 37 of 75 Production leavers. Assuming the same mix of reasons and 30% effectiveness, the pilot could prevent **6.99 × 37/75 × 0.30 ≈ 1.03 departures** if it works.

## How does the pilot compare with waiting?

Using the group’s 50% success assumption, the combined plan has the lowest expected cost. Waiting limits the downside if the actions fail.

| Option | Expected 2019 cost | Worst-case cost |
|---|---:|---:|
| Wait | $104,700 | $104,700 |
| Workforce only | $104,200 | $113,200 |
| Customers only | $100,700 | $107,700 |
| Combined pilot | $98,400 | $113,200 |

The $6,300 expected advantage over waiting is a scenario estimate based on rounded figures from slide 9. The combined plan also minimizes maximum regret across the two scenarios.

## What could change the decision?

At an assumed $14,988 per departure and $14,100 in recovered profit if successful, the plan beats waiting when its chance of success exceeds 28.7%. With no sales recovery, that threshold rises to about 55%. Costs, hours and effectiveness are scenario assumptions. No actual savings were measured.

At the June review, compare voluntary exits against the forecast and check lost-order reasons before expanding the pilot.

## Explore the original analysis

| Stage | File | What to check |
|---|---|---|
| Prepare | [Excel analysis](HarborView_Analysis.xlsx) | Review the Data, Inputs and Data_Quality sheets for source fields, assumptions and exclusions. |
| Describe | [Tableau workbook](HarborView_Tableau.twbx) | Open the packaged dashboard in Tableau and compare department and team patterns with the Descriptive sheet in Excel. |
| Predict and cluster | [Orange workflow](HarborView_Orange.ows) and [input workbook](HarborView_Orange_Input.xlsx) | Follow the classification and clustering branches below. |
| Forecast | Excel, Forecast sheet | Compare moving averages and exponential smoothing using the same six evaluation years. |
| Optimise and decide | Excel, Knapsack and Decision_Analysis sheets | Maximise avoided departures using binary action choices. Keep both evidence-gathering actions selected and enforce the budget and time limits. Compare the four options under both outcomes. |

### Open the Orange workflow

Download both Orange files into the same folder. Open the workflow in Orange. If prompted, browse to the input workbook in each File widget and confirm the following settings.

1. **Model_295** uses Sheet1. Set LeftVoluntarily as the target, use the nine predictors and skip the extra check column if shown. In Test and Score, use stratified five-fold cross-validation. Inspect the depth-three tree in Confusion Matrix with Yes as the positive class.
2. **Current_207** uses Current_207. Keep EmpID, Department and Position as metadata. Cluster on engagement, satisfaction, absences and days late. Compare normalised k-means solutions from 2 to 8 clusters and inspect the groups in Box Plot.

### Data and limitations

The instructor provided HRDataset_v14.csv for the case. The [public v14 codebook](https://rstudio-pubs-static.s3.amazonaws.com/762456_43a3bdd743c24630bdd04261ef3d9801.html) by Rich Huebner and Carla Patalano describes a synthetic dataset with the same schema. The exact source of the course copy is unconfirmed.

The Tableau package contains its own workbook snapshot. Saved TenureYears values differ from the standalone analysis workbook, while voluntary departure flags agree. Use the standalone Excel workbook for the decision model and verify tenure calculations before comparing tenure-based results.

## Credits

QM410E Business Analytics group project at Rennes School of Business by Diana Sozinova, Akash Radhakrishna Pillai, Dennis Aglago-Cofie and Wangzheng Wanyan. Original tools included Excel, Solver, Tableau and Orange. The dashboard comes from the group's Tableau analysis of HRDataset_v14.
