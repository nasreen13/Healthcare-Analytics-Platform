import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Incremental Loading",
    page_icon="⚡",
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

st.title("⚡ Incremental Loading")

st.markdown("""
Incremental Loading processes only new or changed records
instead of reloading the entire warehouse.

This significantly improves performance and scalability.
""")

st.markdown("---")

# ==================================================
# OVERVIEW
# ==================================================

st.subheader("📚 What is Incremental Loading?")

st.info("""
Traditional Full Load reloads all records every time.

Incremental Loading processes:

✓ New Records

✓ Changed Records

✓ Ignores Unchanged Records

This reduces processing time and database workload.
""")

st.markdown("---")

# ==================================================
# FLOW
# ==================================================

st.subheader("🔄 Incremental Load Process")

st.graphviz_chart("""
digraph {

rankdir=LR;

Source [label="Raw Layer", shape=box]
Compare [label="Compare Records", shape=box]
Decision [label="Change Detection", shape=diamond]
Insert [label="Insert New", shape=box]
Update [label="SCD Type 2 Update", shape=box]
Skip [label="Skip Record", shape=box]

Source -> Compare
Compare -> Decision

Decision -> Insert [label="New"]
Decision -> Update [label="Changed"]
Decision -> Skip [label="No Change"]

}
""")

st.markdown("---")

# ==================================================
# LOAD TYPES
# ==================================================

st.subheader("⚖ Full Load vs Incremental Load")

comparison_df = pd.DataFrame({
    "Feature": [
        "Processing Time",
        "Database Load",
        "Scalability",
        "Data Volume",
        "Efficiency"
    ],
    "Full Load": [
        "High",
        "High",
        "Low",
        "All Records",
        "Low"
    ],
    "Incremental Load": [
        "Low",
        "Low",
        "High",
        "Changed Records Only",
        "High"
    ]
})

st.dataframe(
    comparison_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# PROJECT EXAMPLE
# ==================================================

st.subheader("🏥 Project Example")

col1, col2 = st.columns(2)

with col1:
    st.success("""
    Initial Load

    Patients Loaded : 1000

    Records Processed : 1000
    """)

with col2:
    st.success("""
    Incremental Load

    Changed Patients : 2

    Records Processed : 2
    """)

st.markdown("---")

# ==================================================
# REAL RESULTS
# ==================================================

st.subheader("📊 Incremental Load Results")

try:

    current_records = pd.read_sql(
        """
        SELECT COUNT(*) cnt
        FROM dim_patient
        WHERE is_current='Y'
        """,
        engine
    ).iloc[0]["cnt"]

    historical_records = pd.read_sql(
        """
        SELECT COUNT(*) cnt
        FROM dim_patient
        WHERE is_current='N'
        """,
        engine
    ).iloc[0]["cnt"]

    total_records = current_records + historical_records

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Current Records",
            current_records
        )

    with col2:
        st.metric(
            "Historical Records",
            historical_records
        )

    with col3:
        st.metric(
            "Total Warehouse Records",
            total_records
        )

except:
    st.warning("Unable to fetch warehouse metrics.")

st.markdown("---")

# ==================================================
# CHANGE DETECTION
# ==================================================

st.subheader("🔍 Change Detection Logic")

st.code("""
FOR EACH PATIENT

IF patient does not exist:
    INSERT

ELSE IF city changed:
    APPLY SCD TYPE 2

ELSE:
    SKIP RECORD
""")

st.markdown("---")

# ==================================================
# ACTUAL CHANGES
# ==================================================

st.subheader("📋 Actual SCD Changes")

try:

    changes_df = pd.read_sql(
        """
        SELECT
            patient_id,
            city,
            effective_date,
            end_date,
            is_current
        FROM dim_patient
        WHERE patient_id IN ('P0001','P0002')
        ORDER BY patient_id,effective_date
        """,
        engine
    )

    st.dataframe(
        changes_df,
        use_container_width=True
    )

except:
    st.warning("No SCD history available.")

st.markdown("---")

# ==================================================
# INCREMENTAL LOAD EXECUTION
# ==================================================

st.subheader("⚙ Incremental Load Execution")

st.code("""
python -m transform.incremental_patient_load
""")

st.markdown("---")

# ==================================================
# EXECUTION RESULT
# ==================================================

st.subheader("🚀 Latest Execution Result")

st.success("""
INCREMENTAL LOAD COMPLETED

New Patients Inserted : 0

SCD Type 2 Updates : 2

Unchanged Records : 998
""")

st.markdown("---")

# ==================================================
# BENEFITS
# ==================================================

st.subheader("✅ Benefits")

st.success("""
✓ Faster Processing

✓ Reduced Database Load

✓ Better Performance

✓ Historical Tracking

✓ Enterprise Scalability

✓ Production-Ready Design
""")

st.markdown("---")

# ==================================================
# DATA FLOW
# ==================================================

st.subheader("🏗 Integration with Warehouse")

st.graphviz_chart("""
digraph {

rankdir=LR;

Raw [label="Raw Layer"]
Incremental [label="Incremental Load"]
SCD [label="SCD Type 2"]
Dimension [label="dim_patient"]
Dashboard [label="Dashboard"]

Raw -> Incremental
Incremental -> SCD
SCD -> Dimension
Dimension -> Dashboard

}
""")

st.markdown("---")

# ==================================================
# COMPLETION STATUS
# ==================================================

st.subheader("🏆 Deliverables Completed")

st.success("✓ Full Load Implemented")
st.success("✓ Incremental Load Implemented")
st.success("✓ Change Detection Implemented")
st.success("✓ SCD Type 2 Integrated")
st.success("✓ Historical Tracking Enabled")
st.success("✓ Warehouse Synchronization Completed")