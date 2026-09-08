# HR Attrition Dashboard

This project analyzes employee attrition using HR workforce data to understand turnover patterns across departments, job roles, income, age, and overtime. The objective is to identify where attrition is concentrated and support workforce planning with a clear, interactive dashboard and supporting analysis.

The repository includes a Python-based attrition analysis, a Streamlit dashboard, and supporting documentation built around the employee attrition dataset. It is designed as a practical portfolio project for HR and workforce analytics work.

## 📊 Dashboard Preview

![HR Attrition Dashboard](screenshots/dashboard-preview.png)

> The dashboard screenshot file has not been added to the repository yet. Place the final screenshot at screenshots/dashboard-preview.png to complete the preview section.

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
- Employees who left had a lower average monthly income (approximately $4,787) than employees who stayed (approximately $6,833).

These findings are based on observed patterns in the dataset and should be interpreted as business insights, not proof of causation.

## ▶️ How to Run the Streamlit App

1. Clone the repository:

   git clone https://github.com/ashishdangwal07/HR-ATTRITION-DASHBOARD.git

2. Enter the project directory:

   cd HR-ATTRITION-DASHBOARD

3. Install dependencies:

   python -m pip install -r requirements.txt

4. Run the dashboard:

   python -m streamlit run app.py

5. Open the app in your browser:

   http://localhost:8501

The dashboard data files are included in the repository and are used by the app when available.

## 📂 Project Structure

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
├── screenshots/
│   └── dashboard-preview.png  (add the project screenshot here)
└── .gitignore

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

This project demonstrates a practical HR analytics workflow using real employee attrition data and a dashboard-focused portfolio approach.
