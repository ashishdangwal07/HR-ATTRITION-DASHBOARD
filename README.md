# HR Attrition Dashboard

This project analyzes employee attrition using HR workforce data to understand turnover patterns across departments, job roles, income, age, and overtime. The objective is to identify where attrition is concentrated and support workforce planning with a clear, interactive dashboard and supporting analysis.

The repository includes a Python-based attrition analysis, a Streamlit dashboard, and supporting documentation built around the employee attrition dataset. It is designed as a practical portfolio project for HR and workforce analytics work.

## 📊 Live Dashboard

https://ashishdangwal07-hr-attrition-dashboard-app-wbew2y.streamlit.app/

## 🛠️ Tech Stack

- Python
- Pandas
- Streamlit
- Plotly
- Excel / CSV
- Jupyter Notebook
- Power BI
- Git & GitHub

## 📌 Business Questions

- What is the overall employee attrition rate?
- Which departments have higher attrition?
- Which job roles show higher employee turnover?
- How does overtime relate to attrition?
- Does monthly income differ between employees who left and those who stayed?
- How do age and years at the company relate to attrition?
- Which employee groups may require further retention analysis?

## 📈 Key Findings

Based on the existing dataset and project analysis:

- The dataset contains 1,470 employees, with 237 employees recorded as leaving.
- The overall observed attrition rate is approximately 16.1%.
- Sales has the highest observed department attrition rate at about 20.6%.
- Human Resources shows an observed attrition rate of about 19.0%.
- Sales Representative is the highest-risk job role in the dataset, with an observed attrition rate of about 39.8%.
- Employees working overtime had a higher observed attrition rate of about 30.5%.
- Employees with 0-1 year at the company had an observed attrition rate of about 34.9%.
- Employees aged 18-29 had the highest attrition among age groups, about 27.9%.
- Groups to review first for retention: employees with 0-1 year tenure, Sales Representatives, and overtime workers.
- Employees who left had a lower average monthly income (approximately $4,787) than employees who stayed (approximately $6,833).

These findings are based on observed patterns in the dataset and should be interpreted as business insights, not proof of causation.


## 📂 Project Structure

```
HR-ATTRITION-DASHBOARD/
├── .streamlit/
│   └── config.toml
├── app.py
├── requirements.txt
├── HR_CLEANED_DATA.xlsx
├── WA_Fn-UseC_-HR-Employee-Attrition.csv
├── attrition_risk_scores.csv
├── analysis.py
├── hr_attrition_predictive.ipynb
├── HR_Attrition_Dashboard_pbix.zip
├── PROJECT_SUMMARY.md
├── outputs/
│   └── attrition_summary.txt
├── tests/
│   └── test_analysis.py
├── README.md
└── .gitignore
```

## 👨‍💻 Skills Demonstrated

- Data Cleaning and Preparation
- Exploratory Data Analysis
- KPI Development
- Data Visualization
- Interactive Dashboard Development
- Python and Pandas
- Streamlit
- Plotly
- Power BI
- Business-Oriented Data Analysis
- Attrition and Workforce Analysis
- Basic Predictive Analytics
- Git and GitHub

This project demonstrates an HR analytics workflow using the fictional IBM HR Attrition sample dataset.
