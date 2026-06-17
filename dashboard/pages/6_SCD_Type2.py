import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="SCD Type 2",
    page_icon="🕒",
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

st.title("🕒 Slowly Changing Dimension (SCD) Type 2")

st.markdown("""
SCD Type 2 preserves historical changes by creating a new
record whenever a tracked attribute changes.

Unlike SCD Type 1, history is never lost.
""")

st.markdown("---")

# ==================================================
# CONCEPT
# ==================================================

st.subheader("📚 What is SCD Type 2?")

st.info("""
When a tracked attribute changes:

1. Old record is expired
2. New record is inserted
3. History is preserved
4. Current version is identified

This is commonly used in Healthcare,
Banking, Insurance, and Retail analytics.
""")

st.markdown("---")

# ==================================================
# VISUAL FLOW
# ==================================================

st.subheader("🔄 SCD Type 2 Process")

st.graphviz_chart("""
digraph {

rankdir=LR;

Old [label="Current Record", shape=box, style=filled, fillcolor=lightblue]
Expire [label="Expire Record", shape=box, style=filled, fillcolor=orange]
New [label="Insert New Version", shape=box, style=filled, fillcolor=lightgreen]

Old -> Expire
Expire -> New
}
""")

st.markdown("---")

# ==================================================
# BEFORE VS AFTER
# ==================================================

st.subheader("🏥 Healthcare Example")

col1, col2 = st.columns(2)

with col1:

    st.markdown("### Before Change")

    before_df = pd.DataFrame({
        "patient_id": ["P0001"],
        "city": ["Chennai"],
        "is_current": ["Y"]
    })

    st.dataframe(
        before_df,
        use_container_width=True
    )

with col2:

    st.markdown("### After Change")

    after_df = pd.DataFrame({
        "patient_id": ["P0001", "P0001"],
        "city": ["Chennai", "Bangalore"],
        "is_current": ["N", "Y"]
    })

    st.dataframe(
        after_df,
        use_container_width=True
    )

st.markdown("---")

# ==================================================
# ACTUAL IMPLEMENTATION
# ==================================================

st.subheader("🚀 Real SCD Type 2 Data")

try:

    scd_df = pd.read_sql(
        """
        SELECT
            patient_id,
            city,
            effective_date,
            end_date,
            is_current
        FROM dim_patient
        WHERE patient_id IN ('P0001','P0002')
        ORDER BY patient_id, effective_date
        """,
        engine
    )

    st.dataframe(
        scd_df,
        use_container_width=True
    )

except:
    st.warning("No SCD records found.")

st.markdown("---")

# ==================================================
# HISTORY TRACKING
# ==================================================

st.subheader("📈 History Tracking Logic")

st.code("""
Current Record

patient_id = P0001
city = Chennai
is_current = Y

↓

City Changed

↓

Old Record Expired

patient_id = P0001
city = Chennai
is_current = N

↓

New Version Inserted

patient_id = P0001
city = Bangalore
is_current = Y
""")

st.markdown("---")

# ==================================================
# DIMENSION DESIGN
# ==================================================

st.subheader("🏗 SCD Type 2 Columns")

design_df = pd.DataFrame({
    "Column": [
        "patient_key",
        "patient_id",
        "effective_date",
        "end_date",
        "is_current"
    ],
    "Purpose": [
        "Surrogate Key",
        "Business Key",
        "Version Start Date",
        "Version End Date",
        "Current Record Indicator"
    ]
})

st.dataframe(
    design_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# CURRENT VS HISTORICAL
# ==================================================

st.subheader("📊 Current vs Historical Records")

try:

    current_count = pd.read_sql(
        """
        SELECT COUNT(*) cnt
        FROM dim_patient
        WHERE is_current='Y'
        """,
        engine
    ).iloc[0]["cnt"]

    historical_count = pd.read_sql(
        """
        SELECT COUNT(*) cnt
        FROM dim_patient
        WHERE is_current='N'
        """,
        engine
    ).iloc[0]["cnt"]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Current Records",
            f"{current_count:,}"
        )

    with col2:
        st.metric(
            "Historical Records",
            f"{historical_count:,}"
        )

except:
    pass

st.markdown("---")

# ==================================================
# SQL IMPLEMENTATION
# ==================================================

st.subheader("💻 SCD Type 2 SQL Logic")

st.code("""
-- Expire Old Record

UPDATE dim_patient
SET
    end_date = CURDATE(),
    is_current = 'N'
WHERE patient_id='P0001'
AND is_current='Y';

-- Insert New Version

INSERT INTO dim_patient
(
    patient_key,
    patient_id,
    city,
    effective_date,
    end_date,
    is_current
)
VALUES
(
    1001,
    'P0001',
    'Bangalore',
    CURDATE(),
    NULL,
    'Y'
);
""", language="sql")

st.markdown("---")

# ==================================================
# INCREMENTAL LOADING
# ==================================================

st.subheader("⚙ Incremental Loading Integration")

st.info("""
Incremental Loading works together with SCD Type 2.

When new data arrives:

✓ New Patient → Insert

✓ No Change → Ignore

✓ City Changed → Create New Version

This minimizes warehouse load time
while preserving historical data.
""")

st.markdown("---")

# ==================================================
# BENEFITS
# ==================================================

st.subheader("✅ Benefits")

st.success("""
✓ Historical Tracking

✓ Auditability

✓ Trend Analysis

✓ Regulatory Compliance

✓ Data Lineage

✓ Enterprise Warehouse Design
""")

st.markdown("---")

# ==================================================
# PROJECT IMPLEMENTATION
# ==================================================

st.subheader("🏆 Project Deliverables")

st.success("✓ SCD Type 2 Columns Added")
st.success("✓ Historical Tracking Enabled")
st.success("✓ Effective Dates Implemented")
st.success("✓ Current Record Flag Implemented")
st.success("✓ Incremental Loading Integrated")
st.success("✓ Real Healthcare Use Case Demonstrated")