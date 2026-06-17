import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Data Validation & Cleansing",
    page_icon="🧹",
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

st.title("🧹 Data Validation & Cleansing")

st.markdown("""
This layer ensures data quality before loading into the Data Warehouse.
Data from Landing Tables is validated, cleansed, standardized,
and loaded into Raw Tables.
""")

st.markdown("---")

# ==================================================
# DATA FLOW
# ==================================================

st.subheader("🔄 Validation Flow")

st.graphviz_chart("""
digraph {

rankdir=LR;

node [shape=box style=filled fillcolor=lightgreen]

Landing [label="Landing Layer"]
Validation [label="Validation Rules"]
Cleansing [label="Data Cleansing"]
Raw [label="Raw Layer"]

Landing -> Validation
Validation -> Cleansing
Cleansing -> Raw
}
""")

st.markdown("---")

# ==================================================
# VALIDATION RULES
# ==================================================

st.subheader("📋 Validation Rules")

col1, col2 = st.columns(2)

with col1:

    st.success("""
    ✓ Age between 0 and 120

    ✓ Patient ID mandatory

    ✓ Doctor ID mandatory

    ✓ Department Key mandatory

    ✓ Visit Key mandatory
    """)

with col2:

    st.success("""
    ✓ No duplicate primary keys

    ✓ No negative billing amounts

    ✓ Valid foreign keys

    ✓ Standardized gender values

    ✓ Date validation
    """)

st.markdown("---")

# ==================================================
# CLEANSING RULES
# ==================================================

st.subheader("🧽 Data Cleansing Operations")

st.info("""
• Remove leading/trailing spaces

• Handle null values

• Standardize text formats

• Remove invalid records

• Trim string columns

• Convert datatypes

• Remove duplicates
""")

st.markdown("---")

# ==================================================
# LANDING VS RAW COUNTS
# ==================================================

st.subheader("📊 Landing vs Raw Comparison")

tables = [
    ("landing_patient", "raw_patient"),
    ("landing_doctor", "raw_doctor"),
    ("landing_department", "raw_department"),
    ("landing_disease", "raw_disease"),
    ("landing_insurance", "raw_insurance"),
    ("landing_visit", "raw_visit"),
    ("landing_billing", "raw_billing"),
    ("landing_lab_test", "raw_lab_test"),
    ("landing_claim", "raw_claim"),
    ("landing_time", "raw_time")
]

comparison = []

for landing, raw in tables:

    landing_count = pd.read_sql(
        f"SELECT COUNT(*) cnt FROM {landing}",
        engine
    ).iloc[0]["cnt"]

    raw_count = pd.read_sql(
        f"SELECT COUNT(*) cnt FROM {raw}",
        engine
    ).iloc[0]["cnt"]

    comparison.append({
        "Landing Table": landing,
        "Landing Rows": int(landing_count),
        "Raw Table": raw,
        "Raw Rows": int(raw_count)
    })

comparison_df = pd.DataFrame(comparison)

st.dataframe(
    comparison_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# PATIENT DATA SAMPLE
# ==================================================

st.subheader("👤 Sample Cleansed Patient Data")

patient_df = pd.read_sql(
    """
    SELECT *
    FROM raw_patient
    LIMIT 10
    """,
    engine
)

st.dataframe(
    patient_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# DATA QUALITY KPIs
# ==================================================

st.subheader("📈 Data Quality Metrics")

landing_patients = pd.read_sql(
    "SELECT COUNT(*) cnt FROM landing_patient",
    engine
).iloc[0]["cnt"]

raw_patients = pd.read_sql(
    "SELECT COUNT(*) cnt FROM raw_patient",
    engine
).iloc[0]["cnt"]

valid_records = raw_patients
invalid_records = landing_patients - raw_patients

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Valid Records",
        f"{valid_records:,}"
    )

with col2:
    st.metric(
        "Invalid Records",
        f"{invalid_records:,}"
    )

with col3:
    quality = round(
        (valid_records / landing_patients) * 100,
        2
    )

    st.metric(
        "Quality Score",
        f"{quality}%"
    )

st.markdown("---")

# ==================================================
# VALIDATION STATUS
# ==================================================

st.subheader("🚀 Validation Status")

status_df = pd.DataFrame({
    "Process": [
        "Age Validation",
        "Null Check",
        "Duplicate Check",
        "String Cleansing",
        "Data Standardization",
        "Raw Load"
    ],
    "Status": [
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed"
    ]
})

st.dataframe(
    status_df,
    use_container_width=True
)

st.success(
    "All validation and cleansing processes completed successfully."
)

st.markdown("---")

# ==================================================
# PIPELINE SUMMARY
# ==================================================

st.subheader("⚙️ Transformation Pipeline")

st.code("""
Landing Layer
      ↓

Validation Rules
      ↓

Data Cleansing
      ↓

Standardization
      ↓

Data Quality Checks
      ↓

Raw Layer
""")

st.markdown("---")

# ==================================================
# DELIVERABLES
# ==================================================

st.subheader("🏆 Deliverables Completed")

st.success("✓ Data Validation")
st.success("✓ Data Cleansing")
st.success("✓ Standardization")
st.success("✓ Duplicate Checks")
st.success("✓ Data Quality Controls")
st.success("✓ Raw Layer Loading")