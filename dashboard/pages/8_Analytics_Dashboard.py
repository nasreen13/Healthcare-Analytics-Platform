import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ==================================================
# DATABASE CONNECTION
# ==================================================

encoded_password = quote_plus(DB_PASSWORD)

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_DATABASE}"
)

# ==================================================
# HEADER
# ==================================================

st.title("📊 Healthcare Analytics Dashboard")

st.markdown("""
Executive dashboard powered by the Healthcare Analytics Data Warehouse.
""")

st.markdown("---")

# ==================================================
# LOAD DATA
# ==================================================

department_df = pd.read_sql(
    "SELECT * FROM agg_department_revenue",
    engine
)

doctor_df = pd.read_sql(
    "SELECT * FROM agg_doctor_performance",
    engine
)

disease_df = pd.read_sql(
    "SELECT * FROM agg_disease_analysis",
    engine
)

monthly_df = pd.read_sql(
    "SELECT * FROM agg_monthly_revenue",
    engine
)

insurance_df = pd.read_sql(
    "SELECT * FROM agg_insurance_claims",
    engine
)

# ==================================================
# KPI SECTION
# ==================================================

st.subheader("📈 Executive KPIs")

total_revenue = department_df["total_revenue"].sum()
total_visits = department_df["total_visits"].sum()
total_claims = insurance_df["total_claims"].sum()
total_patients = 1000

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Revenue",
        f"₹{total_revenue:,.0f}"
    )

with col2:
    st.metric(
        "Total Visits",
        f"{total_visits:,}"
    )

with col3:
    st.metric(
        "Insurance Claims",
        f"{total_claims:,}"
    )

with col4:
    st.metric(
        "Patients",
        f"{total_patients:,}"
    )

st.markdown("---")

# ==================================================
# DEPARTMENT REVENUE
# ==================================================

st.subheader("🏥 Department Revenue Analysis")

fig_department = px.bar(
    department_df,
    x="department_name",
    y="total_revenue",
    color="total_revenue",
    title="Revenue by Department"
)

st.plotly_chart(
    fig_department,
    use_container_width=True
)

# ==================================================
# MONTHLY TREND
# ==================================================

st.subheader("📅 Monthly Revenue Trend")

fig_monthly = px.line(
    monthly_df,
    x="month_name",
    y="revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

# ==================================================
# INSURANCE CLAIMS
# ==================================================

st.subheader("🛡 Insurance Claims Distribution")

fig_insurance = px.pie(
    insurance_df,
    names="provider_name",
    values="claim_amount",
    hole=0.45,
    title="Insurance Claim Amount Distribution"
)

st.plotly_chart(
    fig_insurance,
    use_container_width=True
)

# ==================================================
# DISEASE ANALYSIS
# ==================================================

st.subheader("🦠 Disease Analysis")

top_diseases = disease_df.sort_values(
    "total_cases",
    ascending=False
).head(10)

fig_disease = px.bar(
    top_diseases,
    x="disease_name",
    y="total_cases",
    color="total_cases",
    title="Top Diseases"
)

st.plotly_chart(
    fig_disease,
    use_container_width=True
)

# ==================================================
# DOCTOR PERFORMANCE
# ==================================================

st.subheader("👨‍⚕️ Doctor Performance")

top_doctors = doctor_df.sort_values(
    "patients_handled",
    ascending=False
).head(15)

fig_doctor = px.bar(
    top_doctors,
    x="doctor_name",
    y="patients_handled",
    color="patients_handled",
    title="Top Doctors by Patients Handled"
)

st.plotly_chart(
    fig_doctor,
    use_container_width=True
)

# ==================================================
# REVENUE VS VISITS
# ==================================================

st.subheader("💰 Revenue vs Visits")

fig_scatter = px.scatter(
    department_df,
    x="total_visits",
    y="total_revenue",
    size="total_visits",
    color="department_name",
    hover_name="department_name",
    title="Department Revenue vs Visits"
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)

# ==================================================
# TOP PERFORMERS
# ==================================================

st.subheader("🏆 Top Performers")

col1, col2 = st.columns(2)

with col1:

    best_department = department_df.loc[
        department_df["total_revenue"].idxmax()
    ]

    st.success(f"""
    Highest Revenue Department

    {best_department['department_name']}

    Revenue: ₹{best_department['total_revenue']:,.0f}
    """)

with col2:

    best_doctor = doctor_df.loc[
        doctor_df["patients_handled"].idxmax()
    ]

    st.success(f"""
    Top Performing Doctor

    {best_doctor['doctor_name']}

    Patients Handled: {best_doctor['patients_handled']}
    """)

st.markdown("---")

# ==================================================
# DETAILED TABLES
# ==================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Department Revenue",
    "Doctor Performance",
    "Disease Analysis",
    "Monthly Revenue",
    "Insurance Claims"
])

with tab1:
    st.dataframe(
        department_df,
        use_container_width=True
    )

with tab2:
    st.dataframe(
        doctor_df,
        use_container_width=True
    )

with tab3:
    st.dataframe(
        disease_df,
        use_container_width=True
    )

with tab4:
    st.dataframe(
        monthly_df,
        use_container_width=True
    )

with tab5:
    st.dataframe(
        insurance_df,
        use_container_width=True
    )

# ==================================================
# BUSINESS INSIGHTS
# ==================================================

st.subheader("🧠 Business Insights")

st.info(f"""
1. Total Revenue Generated: ₹{total_revenue:,.0f}

2. Total Patient Visits: {total_visits:,}

3. Total Insurance Claims: {total_claims:,}

4. Highest Revenue Department:
   {best_department['department_name']}

5. Top Performing Doctor:
   {best_doctor['doctor_name']}
""")

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.success("""
Healthcare Analytics Platform

✓ Data Warehouse
✓ SCD Type 1
✓ SCD Type 2
✓ Incremental Loading
✓ Aggregations
✓ Business Intelligence Dashboard
""")