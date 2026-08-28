# HR Attrition Dashboard

Analysis of 1,470 employee records to figure out why people actually leave — which departments, which roles, and what factors correlate with turnover.

## Why I built this

Attrition is expensive. Every person who leaves means recruiting cost, lost institutional knowledge, and a gap someone else has to cover. I wanted to see what the data actually says instead of relying on gut feeling.

## What I found

- Overall attrition: 16.1%
- Sales has the highest turnover, ~20.6%
- HR isn't far behind at ~19.0%
- R&D is the most stable department, ~13.8%
- People who leave tend to earn less than people who stay
- Overtime shows up as one of the strongest predictors of who leaves

## What's in this repo

- `WA_Fn-UseC_-HR-Employee-Attrition.csv` — the raw dataset
- `HR_CLEANED_DATA.xlsx` — cleaned version I worked with in Excel
- `HR_Attrition_Dashboard_pbix.zip` — the Power BI dashboard
- `PROJECT_SUMMARY.md` — short write-up for anyone who doesn't want to open the dashboard

## What I'd actually recommend based on this

1. Look at pay and retention practices in Sales and HR first — that's where the bleeding is worst.
2. Cut down on overtime in the teams that show it.
3. Sales Reps and Lab Technicians attrite more than other roles — worth digging into why.
4. Keep tracking this over time instead of treating it as a one-off report.

## Tools

Excel for cleaning, Power BI for the dashboard, Python for the supporting analysis.

## Running it
