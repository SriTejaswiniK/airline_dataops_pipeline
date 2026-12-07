# Airline Passenger Satisfaction - DataOps Pipeline (Prefect Cloud)

**Course:** AIMLCZG549 - API-driven Cloud Native Solutions, Assignment I
**Business problem:** An airline wants to know which passenger, trip and service factors drive
(dis)satisfaction so it can prioritise improvements and spot at-risk passengers.
**Data:** Kaggle "Airline Passenger Satisfaction" (`train.csv`, 103,904 rows, 24 columns,
310 missing values in `Arrival Delay in Minutes`, target ~57% neutral/dissatisfied vs ~43% satisfied).

## Folder layout
```
flows/workflow_airline.py   main Prefect flow, scheduled every 2 minutes
flows/prefect_api.py        calls Prefect Cloud REST API, prints 6 application details
flows/config.py             reads credentials from .env
tasks/                      10 task scripts (each also runnable on its own) + common.py
data/train.csv              <- put the Kaggle file here
output/                     charts produced by the pipeline
docs/Postman_Collection.json  import into Postman for the API-testing screenshots
```

## Pipeline (maps to the assignment)
| Step | Task | Assignment item |
|---|---|---|
| 1 | BasicStats - shape, dtypes, missing values, summary stats, target balance | 1.2, 1.3 |
| 2 | Imputation - median fill for numeric NaNs | 1.3 |
| 3 | Normalization - min-max scaling | 1.3 |
| 4 | Encoding - binary, ordinal (Class), one-hot | 1.4 |
| 5 | Binning - equal-width and equal-frequency (Age, Flight Distance) | 1.4 |
| 6 | ChiSquare - categorical vs target, with Cramer's V | 1.4 |
| 7 | CorrelationCoefficient - matrix + heatmap | 1.4 |
| 8 | PearsonCorrelation - numeric vs numeric | 1.4 |
| 9 | Visualization - 3 univariate + 4 bivariate charts | 1.4 |
| 10 | FeatureImportance - Decision Tree + Random Forest | 1.4 |

The pipeline works on a fixed random sample of 30,000 rows (`SAMPLE_SIZE` in `tasks/common.py`)
so a full run takes about 15-20 s, far inside the 2-minute schedule. Set it to `None` for all rows.

## Setup
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then fill in YOUR Prefect Cloud values
```
Create a free account at https://app.prefect.cloud, then:
```bash
prefect cloud login          # opens the browser; or: prefect cloud login -k <API_KEY>
```
Account ID and workspace ID are in the Prefect Cloud URL:
`https://app.prefect.cloud/account/<ACCOUNT_ID>/workspace/<WORKSPACE_ID>/dashboard`.
Create an API key under your profile -> API Keys. **Never commit `.env`.**

## Run
```bash
cd flows
python -c "from workflow_airline import main_flow; main_flow()"   # one test run
python workflow_airline.py                                        # scheduled: every 2 min (keep running)
```
Open the **Prefect Cloud dashboard -> Runs** to see runs, task states and logs (this is the
"cloud dashboard" required by 1.5). Let it run for 10+ minutes before taking screenshots.

## API access (Sub-objective 2)
```bash
cd flows && python prefect_api.py
```
Prints flow, deployment (schedule/tags), recent runs, run count, task runs and logs, each with its
HTTP status code. For 3.3, import `docs/Postman_Collection.json` into Postman, fill the
`account_id`, `workspace_id`, `api_key` collection variables, send each request and screenshot
the 200 responses. Request 7 is a deliberate 404 test.
