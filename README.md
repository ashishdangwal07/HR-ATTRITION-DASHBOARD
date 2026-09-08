# HR Attrition Dashboard — Coding Version

A portfolio-friendly interactive HR Attrition dashboard built with **Python, Streamlit, Pandas and Plotly**.

## What is included

- Overview page with KPI cards and attrition breakdowns
- Department and job-role analysis
- Overtime, age, income and tenure views
- Attrition analysis for satisfaction, work-life balance, job level and business travel
- Optional Employee Risk page using the project's existing `attrition_risk_scores.csv`
- Sidebar filters for Department, Gender and OverTime
- Automatic support for the project's tab-delimited CSV and Excel file

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Put these project files beside `app.py` (or inside a `data/` folder):

- `WA_Fn-UseC_-HR-Employee-Attrition.csv`
- `HR_CLEANED_DATA.xlsx`
- `attrition_risk_scores.csv` (optional)

The app automatically detects the first available dataset.

## Portfolio notes

The dashboard uses descriptive analysis and association language. It does not claim that any single factor causes attrition.

The risk page does not invent model performance metrics. It only visualizes the existing risk-score file when that file is present.
