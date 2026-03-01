import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ======================================================
# CONFIG
# ======================================================
st.set_page_config(
    page_title="Advanced AI & Data Job Trends Intelligence",
    layout="wide"
)

st.title("🚀 Advanced AI & Data Job Trends Intelligence Platform")
st.markdown("### Market Structure • Role Dominance • Salary Intelligence")

# ======================================================
# LOAD DATA
# ======================================================
@st.cache_data
def load_data():
    df = pd.read_csv("ds_salaries.csv")
    df.columns = df.columns.str.strip()
    return df

df = load_data()

# ======================================================
# SIDEBAR FILTERS
# ======================================================
st.sidebar.header("🔎 Filters")

if "experience_level" in df.columns:
    exp_levels = st.sidebar.multiselect(
        "Select Experience Level",
        df["experience_level"].unique(),
        default=df["experience_level"].unique()
    )
    df = df[df["experience_level"].isin(exp_levels)]

if "employment_type" in df.columns:
    emp_type = st.sidebar.multiselect(
        "Select Employment Type",
        df["employment_type"].unique(),
        default=df["employment_type"].unique()
    )
    df = df[df["employment_type"].isin(emp_type)]

# ======================================================
# TABS
# ======================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Trends",
    "💼 Role Intelligence",
    "💰 Salary Intelligence",
    "🌍 Market Structure"
])

# ======================================================
# TAB 1 – EXECUTIVE TRENDS
# ======================================================
with tab1:

    st.subheader("📊 Market Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Roles", len(df))
    col2.metric("Unique Job Titles", df["job_title"].nunique())
    col3.metric("Avg Salary", f"${int(df['salary_in_usd'].mean())}")
    col4.metric("Median Salary", f"${int(df['salary_in_usd'].median())}")

    st.divider()

    # Remote Distribution
    if "remote_ratio" in df.columns:
        remote_dist = df["remote_ratio"].value_counts().reset_index()
        remote_dist.columns = ["Remote Ratio", "Count"]

        fig_remote = px.pie(
            remote_dist,
            names="Remote Ratio",
            values="Count",
            title="Remote Work Distribution"
        )
        st.plotly_chart(fig_remote, width="stretch")

# ======================================================
# TAB 2 – ROLE INTELLIGENCE
# ======================================================
with tab2:

    st.subheader("💼 Trending Job Roles")

    top_roles = df["job_title"].value_counts().head(15).reset_index()
    top_roles.columns = ["Job Title", "Demand"]

    fig_roles = px.bar(
        top_roles,
        x="Job Title",
        y="Demand",
        title="Top 15 Trending Roles"
    )
    st.plotly_chart(fig_roles, width="stretch")

    # Role Dominance Index
    top_roles["Market Share %"] = (top_roles["Demand"] / len(df)) * 100
    st.dataframe(top_roles)

# ======================================================
# TAB 3 – SALARY INTELLIGENCE
# ======================================================
with tab3:

    st.subheader("💰 Salary Structure Analysis")

    # Salary Distribution
    fig_hist = px.histogram(
        df,
        x="salary_in_usd",
        nbins=40,
        title="Salary Distribution"
    )
    st.plotly_chart(fig_hist, width="stretch")

    # Percentiles
    p25 = np.percentile(df["salary_in_usd"], 25)
    p50 = np.percentile(df["salary_in_usd"], 50)
    p75 = np.percentile(df["salary_in_usd"], 75)

    col1, col2, col3 = st.columns(3)
    col1.metric("25th Percentile", f"${int(p25)}")
    col2.metric("Median (50th)", f"${int(p50)}")
    col3.metric("75th Percentile", f"${int(p75)}")

    # Salary by Experience
    if "experience_level" in df.columns:
        fig_box = px.box(
            df,
            x="experience_level",
            y="salary_in_usd",
            color="experience_level",
            title="Salary by Experience Level"
        )
        st.plotly_chart(fig_box, width="stretch")

# ======================================================
# TAB 4 – MARKET STRUCTURE
# ======================================================
with tab4:

    st.subheader("🌍 Market Distribution")

    # Company Size Distribution
    if "company_size" in df.columns:
        size_dist = df["company_size"].value_counts().reset_index()
        size_dist.columns = ["Company Size", "Count"]

        fig_size = px.bar(
            size_dist,
            x="Company Size",
            y="Count",
            title="Company Size Distribution"
        )
        st.plotly_chart(fig_size, width="stretch")

    # Country Distribution
    if "company_location" in df.columns:
        country_dist = df["company_location"].value_counts().head(15).reset_index()
        country_dist.columns = ["Country", "Count"]

        fig_country = px.bar(
            country_dist,
            x="Country",
            y="Count",
            title="Top Hiring Countries"
        )
        st.plotly_chart(fig_country, width="stretch")

# ======================================================
# FOOTER
# ======================================================
st.divider()
st.markdown("Built with ❤️ | Advanced Data Science Job Market Analytics")