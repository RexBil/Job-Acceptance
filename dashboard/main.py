import streamlit as st
import pandas as pd

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="HR Job Acceptance Analytics",
    layout="wide",
    page_icon="📊"
)

# -------------------------------------------------
# CUSTOM CSS (Premium Styling)
# -------------------------------------------------
st.markdown("""
<style>
.big-title {
    font-size:32px;
    font-weight:bold;
    background: linear-gradient(to right, #1f77b4, #00c6ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.kpi-card {
    padding:20px;
    border-radius:15px;
    border:1px solid rgba(0,0,0,0.1);
    text-align:center;
}
.section-title {
    font-size:22px;
    font-weight:600;
    margin-top:30px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown('<div class="big-title">HR Job Acceptance Analytics Dashboard</div>', unsafe_allow_html=True)
st.write(" Candidate Performance | Placement Insights")

st.divider()

# -------------------------------------------------
# LOAD DATA
# -------------------------------------------------
df = pd.read_csv("data/HR_Job_Placement_Dataset.csv")
print(df.columns)
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

if df["status"].dtype == "object":
    df["status"] = df["status"].map({"Placed": 1, "Not Placed": 0})

df["company_tier"] = (
    df["company_tier"]
    .astype(str)
    .str.strip()
    .str.lower()
)

# Normalize format
df["company_tier"] = df["company_tier"].replace({
    "tier1": "Tier 1",
    "tier 1": "Tier 1",
    "tier-1": "Tier 1",

    "tier2": "Tier 2",
    "tier 2": "Tier 2",
    "tier-2": "Tier 2",

    "tier3": "Tier 3",
    "tier 3": "Tier 3",
    "tier-3": "Tier 3",
})

# Capitalize properly
df["company_tier"] = df["company_tier"].str.title()

# -------------------------------------------------
# SIDEBAR FILTERS
# -------------------------------------------------
st.sidebar.header("🔎 Filters")
company_options = ["Tier 1", "Tier 2", "Tier 3"]
company_filter = st.sidebar.multiselect(
    "Select Company Tier",
    options=company_options,
    default=company_options
)

experience_filter = st.sidebar.slider(
    "Years of Experience",
    int(df["years_of_experience"].min()),
    int(df["years_of_experience"].max()),
    (int(df["years_of_experience"].min()),
     int(df["years_of_experience"].max()))
)

df = df[
    (df["company_tier"].isin(company_filter)) &
    (df["years_of_experience"].between(experience_filter[0], experience_filter[1]))
]

# -------------------------------------------------
# EMPTY DATA CHECK
# -------------------------------------------------

if df.empty:
    st.warning("⚠️ No data available for selected filters. Please adjust your filter criteria.")
    st.stop()

# -------------------------------------------------
# DERIVED FEATURES
# -------------------------------------------------
df["interview_score"] = (
    df["technical_score"] +
    df["aptitude_score"] +
    df["communication_score"]
) / 3

df["academic_average"] = (
    df["ssc_percentage"] +
    df["hsc_percentage"] +
    df["degree_percentage"]
) / 3

# -------------------------------------------------
# KPI CALCULATIONS
# -------------------------------------------------
total_candidates = len(df)
placement_rate = df["status"].mean() * 100
avg_interview_score = df["interview_score"].mean()
avg_skills_match = df["skills_match_percentage"].mean()
avg_academic_score = df["academic_average"].mean()
offer_dropout_rate = 100 - placement_rate

high_risk = df[
    (df["interview_score"] < 50) |
    (df["skills_match_percentage"] < 50)
]

high_risk_percentage = (len(high_risk) / total_candidates) * 100

# -------------------------------------------------
# KPI DISPLAY (Premium Cards)
# -------------------------------------------------
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f'<div class="kpi-card"><h3>Total Candidates</h3><h5></h5><h2>{total_candidates}</h2></div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="kpi-card"><h3>Job Acceptance Rate</h3><h5>(%)</h5><h2>{placement_rate:.2f}%</h2></div>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<div class="kpi-card"><h3>Placement Rate</h3><h5>(%)</h5><h2>{placement_rate:.2f}%</h2></div>', unsafe_allow_html=True)

with col4:
    st.markdown(f'<div class="kpi-card"><h3>Offer Dropout Rate</h3><h5>(%)</h5><h2>{offer_dropout_rate:.2f}%</h2></div>', unsafe_allow_html=True)

with col5:
    st.markdown(f'<div class="kpi-card"><h3>High-Risk </h3><h5>(%)</h5><h2>{high_risk_percentage:.2f}%</h2></div>', unsafe_allow_html=True)

st.divider()

col5, col6, col7 = st.columns(3)

with col5:
    st.metric("Average Interview Score", f"{avg_interview_score:.2f}")

with col6:
    st.metric("Average Skills Match (%)", f"{avg_skills_match:.2f}%")

with col7:
    st.metric("Average Academic Score", f"{avg_academic_score:.2f}")

# -------------------------------------------------
# CHARTS SECTION
# -------------------------------------------------
st.markdown('<div class="section-title">📈 Placement Distribution</div>', unsafe_allow_html=True)

placement_display = df["status"].map({1: "Placed", 0: "Not Placed"})
placement_counts = placement_display.value_counts().reindex(["Placed", "Not Placed"])
st.bar_chart(placement_counts)

st.markdown('<div class="section-title">📊 Company Tier vs Placement</div>', unsafe_allow_html=True)
company_placement = df.groupby("company_tier")["status"].mean()
st.bar_chart(company_placement)

st.markdown('<div class="section-title">📊 Experience vs Placement</div>', unsafe_allow_html=True)
experience_placement = df.groupby("years_of_experience")["status"].mean()
st.line_chart(experience_placement)
