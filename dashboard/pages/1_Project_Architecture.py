import streamlit as st

st.set_page_config(
    page_title="Project Architecture",
    page_icon="🏗️",
    layout="wide"
)

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<h1 style='text-align:center;color:#1f77b4;'>
🏥 Healthcare Analytics Platform Architecture
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# ==================================================
# PROJECT OVERVIEW
# ==================================================

st.subheader("📌 Project Overview")

st.info("""
This Healthcare Analytics Platform implements a complete
Enterprise Data Warehouse using ELT Architecture,
Data Validation, Data Cleansing, SCD Type 1, SCD Type 2,
Incremental Loading, Aggregations and Interactive Reporting.
""")

# ==================================================
# TECHNOLOGY STACK
# ==================================================

st.subheader("🛠 Technology Stack")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Database", "MySQL")

with col2:
    st.metric("Language", "Python")

with col3:
    st.metric("Visualization", "Streamlit")

with col4:
    st.metric("Processing", "Pandas")

st.markdown("---")

# ==================================================
# ARCHITECTURE IMAGE
# ==================================================

st.subheader("🏗 Overall Architecture")

st.image(
    "dashboard/images/architecture.png",
    use_container_width=True
)

st.markdown("---")

# ==================================================
# ARCHITECTURE FLOW
# ==================================================

st.subheader("🔄 End-to-End Data Flow")

st.graphviz_chart("""
digraph {

rankdir=LR;

node [shape=box style=filled fillcolor=lightblue]

CSV [label="CSV Sources"]
Landing [label="Landing Layer"]
Raw [label="Raw Layer"]
DQ [label="Validation & Cleansing"]
Warehouse [label="Data Warehouse"]
Agg [label="Aggregation Layer"]
Dashboard [label="Streamlit Dashboard"]

CSV -> Landing
Landing -> Raw
Raw -> DQ
DQ -> Warehouse
Warehouse -> Agg
Agg -> Dashboard
}
""")

st.markdown("---")

# ==================================================
# LAYERS
# ==================================================

st.subheader("📂 Layer-by-Layer Architecture")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Landing",
        "Raw",
        "Warehouse",
        "Aggregations",
        "Dashboard"
    ]
)

with tab1:

    st.success("Landing Layer")

    st.write("""
    Purpose:
    Store source CSV files exactly as received.

    Tables:
    - landing_patient
    - landing_doctor
    - landing_visit
    - landing_billing
    - landing_claim
    """)

with tab2:

    st.warning("Raw Layer")

    st.write("""
    Purpose:
    Data Validation and Cleansing

    Activities:
    - Remove nulls
    - Trim spaces
    - Standardize formats
    - Validate age ranges
    """)

with tab3:

    st.info("Warehouse Layer")

    st.write("""
    Star Schema Implementation

    Dimensions:
    - dim_patient
    - dim_doctor
    - dim_department
    - dim_disease
    - dim_insurance
    - dim_time

    Facts:
    - fact_visit
    - fact_billing
    - fact_lab_test
    - fact_insurance_claim
    """)

with tab4:

    st.success("Aggregation Layer")

    st.write("""
    Pre-computed Metrics

    Tables:
    - agg_department_revenue
    - agg_doctor_performance
    - agg_disease_analysis
    - agg_monthly_revenue
    - agg_insurance_claims
    """)

with tab5:

    st.info("Reporting Layer")

    st.write("""
    Streamlit Interactive Dashboard

    Features:
    - KPI Cards
    - Revenue Analysis
    - Insurance Analysis
    - Disease Trends
    - Department Performance
    """)

st.markdown("---")

# ==================================================
# ELT PIPELINE
# ==================================================

st.subheader("⚙ ELT Pipeline")

st.code("""
Extract
   ↓
Landing Layer
   ↓
Load
   ↓
Raw Layer
   ↓
Transform
   ↓
Warehouse Layer
   ↓
Aggregation Layer
   ↓
Reporting Dashboard
""")

st.markdown("---")

# ==================================================
# ADVANCED FEATURES
# ==================================================

st.subheader("🚀 Advanced Data Warehouse Features")

c1, c2, c3 = st.columns(3)

with c1:
    st.success("""
    SCD Type 1

    • Overwrite old values
    • No history maintained
    """)

with c2:
    st.success("""
    SCD Type 2

    • Historical tracking
    • effective_date
    • end_date
    • is_current
    """)

with c3:
    st.success("""
    Incremental Loading

    • Detect changes
    • Load only new records
    • Improve performance
    """)

st.markdown("---")

# ==================================================
# PROJECT STATISTICS
# ==================================================

st.subheader("📊 Project Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Dimension Tables", "6")
col2.metric("Fact Tables", "4")
col3.metric("Aggregation Tables", "5")
col4.metric("Patients", "1000+")

st.markdown("---")

# ==================================================
# FINAL SUMMARY
# ==================================================

st.success("""
✅ Data Ingestion Completed

✅ Data Validation Completed

✅ Data Cleansing Completed

✅ Data Warehouse Completed

✅ SCD Type 1 Implemented

✅ SCD Type 2 Implemented

✅ Incremental Loading Implemented

✅ Analytics Dashboard Completed
""")