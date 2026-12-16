
import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="HR Attrition Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Styling
# -----------------------------
st.markdown("""
<style>
    .block-container {padding-top: 1.0rem; padding-bottom: 1.2rem;}
    [data-testid="stMetric"] {
        border: 1px solid rgba(49, 51, 63, 0.10);
        border-radius: 10px;
        padding: 11px 14px;
        background: white;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }
    .section-title {
        font-size: 1.05rem;
        font-weight: 700;
        margin: 0.45rem 0 0.25rem 0;
    }
    div[data-testid="stHorizontalBlock"] {gap: 1rem;}
    .small-note {
        color: #6b7280;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Data loading
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
CANDIDATE_FILES = [
    BASE_DIR / "WA_Fn-UseC_-HR-Employee-Attrition.csv",
    BASE_DIR / "HR_CLEANED_DATA.xlsx",
    BASE_DIR / "data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv",
    BASE_DIR / "data" / "HR_CLEANED_DATA.xlsx",
]

@st.cache_data
def load_file(path: str):
    p = Path(path)
    if p.suffix.lower() == ".xlsx":
        return pd.read_excel(p)
    # The project CSV is tab-delimited even though its extension is .csv.
    return pd.read_csv(p, sep="\t")

def load_default_data():
    for path in CANDIDATE_FILES:
        if path.exists():
            return load_file(str(path)), path.name
    return None, None

df, source_name = load_default_data()

if df is None:
    st.title("HR Attrition Dashboard")
    st.info("Place the project CSV/XLSX next to app.py, or upload the dataset below.")
    uploaded = st.file_uploader("Upload HR dataset", type=["csv", "xlsx"])
    if uploaded is not None:
        if uploaded.name.lower().endswith(".xlsx"):
            df = pd.read_excel(uploaded)
        else:
            raw = uploaded.getvalue()
            try:
                from io import BytesIO
                df = pd.read_csv(BytesIO(raw), sep="\t")
                if len(df.columns) == 1:
                    df = pd.read_csv(BytesIO(raw))
            except Exception:
                from io import BytesIO
                df = pd.read_csv(BytesIO(raw))
        source_name = uploaded.name
    else:
        st.stop()

# Normalize a few common variants.
rename_map = {
    "Attrition": "Attrition",
    "MonthlyIncome": "MonthlyIncome",
    "OverTime": "OverTime",
    "Department": "Department",
    "JobRole": "JobRole",
    "Gender": "Gender",
}
df = df.rename(columns=rename_map)

required = ["Attrition", "Department", "JobRole", "Gender", "OverTime"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error(f"Missing required columns: {', '.join(missing)}")
    st.stop()

# Numeric conversions where present.
for col in [
    "Age", "MonthlyIncome", "YearsAtCompany", "JobLevel",
    "JobSatisfaction", "WorkLifeBalance", "StockOptionLevel",
    "EmployeeNumber", "TotalWorkingYears",
]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Derived fields
df["AttritionFlag"] = (df["Attrition"].astype(str).str.strip().str.lower() == "yes").astype(int)
df["AttritionLabel"] = df["AttritionFlag"].map({0: "Stayed", 1: "Left"})

if "Age" in df.columns:
    df["Age Group"] = pd.cut(
        df["Age"],
        bins=[0, 29, 39, 49, 59, 200],
        labels=["20–29", "30–39", "40–49", "50–59", "60+"],
        include_lowest=True,
    )

if "MonthlyIncome" in df.columns:
    df["Income Range"] = pd.cut(
        df["MonthlyIncome"],
        bins=[0, 3000, 6000, 9000, 12000, float("inf")],
        labels=["< 3k", "3k–6k", "6k–9k", "9k–12k", "> 12k"],
        include_lowest=True,
    )

if "YearsAtCompany" in df.columns:
    df["Tenure Group"] = pd.cut(
        df["YearsAtCompany"],
        bins=[-0.1, 1, 3, 5, 10, float("inf")],
        labels=["< 1 year", "1–3 years", "3–5 years", "5–10 years", "> 10 years"],
    )


def attrition_rate(frame):
    return frame["AttritionFlag"].mean() * 100 if len(frame) else 0


def rate_by(frame, column):
    g = frame.groupby(column, dropna=False)["AttritionFlag"].agg(["mean", "count"])
    g["Attrition Rate"] = g["mean"] * 100
    return g.reset_index().drop(columns="mean").sort_values("Attrition Rate", ascending=False)


# -----------------------------
# Chart styling
# -----------------------------
PRIMARY = "#0F766E"
SECONDARY = "#64748B"
NEUTRAL = "#94A3B8"

def show_chart(fig, height=265):
    fig.update_layout(
        height=height,
        template="plotly_white",
        margin=dict(t=48, l=8, r=12, b=28),
        font=dict(size=11),
        title=dict(font=dict(size=14)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})


# -----------------------------
# Sidebar filters
# -----------------------------
st.sidebar.title("HR Attrition")
st.sidebar.caption("People • Insights • Better Decisions")

departments = ["All"] + sorted(df["Department"].dropna().astype(str).unique().tolist())
genders = ["All"] + sorted(df["Gender"].dropna().astype(str).unique().tolist())
overtime = ["All"] + sorted(df["OverTime"].dropna().astype(str).unique().tolist())

selected_department = st.sidebar.selectbox("Department", departments)
selected_gender = st.sidebar.selectbox("Gender", genders)
selected_overtime = st.sidebar.selectbox("OverTime", overtime)

filtered = df.copy()
if selected_department != "All":
    filtered = filtered[filtered["Department"].astype(str) == selected_department]
if selected_gender != "All":
    filtered = filtered[filtered["Gender"].astype(str) == selected_gender]
if selected_overtime != "All":
    filtered = filtered[filtered["OverTime"].astype(str) == selected_overtime]

st.sidebar.divider()
st.sidebar.caption(f"Source: {source_name}")
st.sidebar.caption("IBM HR Analytics Employee Attrition dataset")


# -----------------------------
# Header
# -----------------------------
st.title("HR Attrition Dashboard")
st.caption("Exploring employee attrition patterns across departments, roles, overtime, income and tenure.")

tab1, tab2, tab3 = st.tabs(["Overview", "Attrition Analysis", "Employee Risk"])


# -----------------------------
# PAGE 1
# -----------------------------
with tab1:
    total = len(filtered)
    left = int(filtered["AttritionFlag"].sum())
    rate = attrition_rate(filtered)
    avg_income = filtered["MonthlyIncome"].mean() if "MonthlyIncome" in filtered else float("nan")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Employees", f"{total:,}")
    c2.metric("Employees Left", f"{left:,}")
    c3.metric("Attrition Rate", f"{rate:.2f}%")
    c4.metric("Avg. Monthly Income", f"{avg_income:,.0f}" if pd.notna(avg_income) else "N/A")

    st.markdown('<div class="section-title">Department & Role</div>', unsafe_allow_html=True)
    a, b = st.columns(2)

    with a:
        dep = rate_by(filtered, "Department")
        fig = px.bar(
            dep, x="Department", y="Attrition Rate",
            text="Attrition Rate", title="Department-wise Attrition Rate",
            color_discrete_sequence=[PRIMARY]
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(yaxis_title="Attrition Rate (%)", xaxis_title="", margin=dict(t=44, l=8, r=10, b=24))
        show_chart(fig)

    with b:
        roles = rate_by(filtered, "JobRole").head(10).sort_values("Attrition Rate")
        fig = px.bar(
            roles, x="Attrition Rate", y="JobRole",
            orientation="h", text="Attrition Rate",
            title="Top Job Roles by Attrition Rate",
            color_discrete_sequence=[PRIMARY]
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(xaxis_title="Attrition Rate (%)", yaxis_title="", margin=dict(t=44, l=8, r=10, b=24))
        show_chart(fig)

    c, d = st.columns(2)

    with c:
        overtime_df = rate_by(filtered, "OverTime")
        fig = px.bar(
            overtime_df, x="OverTime", y="Attrition Rate",
            text="Attrition Rate", title="Overtime vs Attrition",
            color_discrete_sequence=[PRIMARY]
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(yaxis_title="Attrition Rate (%)", xaxis_title="")
        show_chart(fig)

    with d:
        if "Age Group" in filtered:
            age_df = rate_by(filtered.dropna(subset=["Age Group"]), "Age Group")
            fig = px.line(
                age_df.sort_values("Age Group"), x="Age Group", y="Attrition Rate",
                markers=True, text="Attrition Rate", title="Age-wise Attrition Rate",
                color_discrete_sequence=[PRIMARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="top center")
            fig.update_layout(yaxis_title="Attrition Rate (%)", xaxis_title="")
            show_chart(fig)

    c, d = st.columns(2)

    with c:
        if "Income Range" in filtered:
            income_df = rate_by(filtered.dropna(subset=["Income Range"]), "Income Range")
            income_df["Income Range"] = pd.Categorical(
                income_df["Income Range"],
                categories=["< 3k", "3k–6k", "6k–9k", "9k–12k", "> 12k"],
                ordered=True,
            )
            income_df = income_df.sort_values("Income Range")
            fig = px.bar(
                income_df, x="Income Range", y="Attrition Rate",
                text="Attrition Rate", title="Attrition Rate by Income Range",
                color_discrete_sequence=[SECONDARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(yaxis_title="Attrition Rate (%)", xaxis_title="")
            show_chart(fig)

    with d:
        if "Tenure Group" in filtered:
            tenure_df = rate_by(filtered.dropna(subset=["Tenure Group"]), "Tenure Group")
            tenure_df["Tenure Group"] = pd.Categorical(
                tenure_df["Tenure Group"],
                categories=["< 1 year", "1–3 years", "3–5 years", "5–10 years", "> 10 years"],
                ordered=True,
            )
            tenure_df = tenure_df.sort_values("Tenure Group")
            fig = px.bar(
                tenure_df, x="Tenure Group", y="Attrition Rate",
                text="Attrition Rate", title="Attrition Rate by Years at Company",
                color_discrete_sequence=[SECONDARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(yaxis_title="Attrition Rate (%)", xaxis_title="")
            show_chart(fig)


# -----------------------------
# PAGE 2
# -----------------------------
with tab2:
    st.subheader("Attrition Analysis")
    st.caption("These views show associations in the dataset; they should not be interpreted as causal effects.")

    c1, c2 = st.columns(2)

    with c1:
        if "JobSatisfaction" in filtered:
            js = filtered.groupby(["JobSatisfaction", "AttritionLabel"]).size().reset_index(name="Employees")
            fig = px.bar(
                js, x="JobSatisfaction", y="Employees", color="AttritionLabel",
                barmode="group", title="Job Satisfaction vs Attrition",
                color_discrete_sequence=[SECONDARY, PRIMARY],
                labels={"JobSatisfaction": "Job Satisfaction Level", "AttritionLabel": ""}
            )
            show_chart(fig)

    with c2:
        if "YearsAtCompany" in filtered:
            tenure = filtered.groupby(["YearsAtCompany", "AttritionLabel"]).size().reset_index(name="Employees")
            tenure = tenure[tenure["YearsAtCompany"] <= tenure["YearsAtCompany"].quantile(0.95)]
            fig = px.line(
                tenure, x="YearsAtCompany", y="Employees", color="AttritionLabel",
                markers=True, title="Years at Company vs Attrition",
                color_discrete_sequence=[SECONDARY, PRIMARY],
                labels={"YearsAtCompany": "Years at Company", "AttritionLabel": ""}
            )
            show_chart(fig)

    c1, c2 = st.columns(2)

    with c1:
        if "MonthlyIncome" in filtered:
            plot_df = filtered.dropna(subset=["MonthlyIncome"])
            fig = px.box(
                plot_df, x="AttritionLabel", y="MonthlyIncome",
                title="Monthly Income Distribution by Attrition",
                color_discrete_sequence=[SECONDARY, PRIMARY],
                labels={"AttritionLabel": "", "MonthlyIncome": "Monthly Income"}
            )
            show_chart(fig)

    with c2:
        if "WorkLifeBalance" in filtered:
            wl = rate_by(filtered, "WorkLifeBalance").sort_values("WorkLifeBalance")
            fig = px.bar(
                wl, x="WorkLifeBalance", y="Attrition Rate",
                text="Attrition Rate", title="Work-Life Balance vs Attrition",
                color_discrete_sequence=[PRIMARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(xaxis_title="Work-Life Balance Level", yaxis_title="Attrition Rate (%)")
            show_chart(fig)

    c1, c2 = st.columns(2)

    with c1:
        if "JobLevel" in filtered:
            jl = rate_by(filtered, "JobLevel").sort_values("JobLevel")
            fig = px.bar(
                jl, x="JobLevel", y="Attrition Rate",
                text="Attrition Rate", title="Job Level vs Attrition",
                color_discrete_sequence=[PRIMARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(xaxis_title="Job Level", yaxis_title="Attrition Rate (%)")
            show_chart(fig)

    with c2:
        if "BusinessTravel" in filtered:
            bt = rate_by(filtered, "BusinessTravel").sort_values("Attrition Rate", ascending=False)
            fig = px.bar(
                bt, x="BusinessTravel", y="Attrition Rate",
                text="Attrition Rate", title="Business Travel vs Attrition",
                color_discrete_sequence=[SECONDARY]
            )
            fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig.update_layout(xaxis_title="", yaxis_title="Attrition Rate (%)")
            show_chart(fig)


# -----------------------------
# PAGE 3
# -----------------------------
with tab3:
    st.subheader("Employee Risk")
    st.caption("Risk results are shown only when the project's existing risk-score CSV is available.")

    risk_candidates = [
        BASE_DIR / "attrition_risk_scores.csv",
        BASE_DIR / "data" / "attrition_risk_scores.csv",
    ]
    risk_path = next((p for p in risk_candidates if p.exists()), None)

    if risk_path is None:
        st.info("No attrition_risk_scores.csv found next to the app. The Overview and Analysis pages still work.")
    else:
        risk = pd.read_csv(risk_path)

        # Detect a likely score column without assuming one exact naming convention.
        score_candidates = [c for c in risk.columns if any(k in c.lower() for k in ["risk", "score", "prob"])]
        score_col = score_candidates[0] if score_candidates else None

        if score_col is None:
            st.warning("Risk file found, but no score-like column was detected.")
            st.dataframe(risk.head(20), use_container_width=True)
        else:
            risk[score_col] = pd.to_numeric(risk[score_col], errors="coerce")
            risk = risk.dropna(subset=[score_col]).copy()

            # Use simple display bands; these are presentation bands, not model labels.
            risk["Risk Band"] = pd.cut(
                risk[score_col],
                bins=[-float("inf"), 33, 66, float("inf")],
                labels=["Low", "Medium", "High"],
            )

            counts = risk["Risk Band"].value_counts().reindex(["High", "Medium", "Low"]).fillna(0)
            c1, c2, c3 = st.columns(3)
            c1.metric("High Risk", f"{int(counts['High']):,}")
            c2.metric("Medium Risk", f"{int(counts['Medium']):,}")
            c3.metric("Low Risk", f"{int(counts['Low']):,}")

            c1, c2 = st.columns(2)
            with c1:
                fig = px.histogram(
                    risk, x=score_col, nbins=20,
                    title="Risk Score Distribution",
                    color_discrete_sequence=[PRIMARY],
                    labels={score_col: "Risk Score"}
                )
                show_chart(fig)

            with c2:
                band_df = counts.reset_index()
                band_df.columns = ["Risk Band", "Employees"]
                fig = px.bar(
                    band_df, x="Risk Band", y="Employees",
                    text="Employees", title="Risk Band Distribution",
                    color_discrete_sequence=[SECONDARY]
                )
                fig.update_traces(textposition="outside")
                show_chart(fig)

            st.markdown("### Highest Risk Records")
            id_cols = [c for c in ["Age", "MonthlyIncome", "OverTime_Yes", "YearsAtCompany", "Actual_Attrition"] if c in risk.columns]
            show_cols = id_cols + [score_col]
            st.dataframe(
                risk.sort_values(score_col, ascending=False)[show_cols].head(10),
                use_container_width=True,
                hide_index=True,
            )

st.divider()
st.caption("Portfolio project • Python + Streamlit + Plotly • IBM HR Analytics Employee Attrition dataset")
