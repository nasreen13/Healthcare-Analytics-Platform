import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Warehouse Model",
    page_icon="🏢",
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

st.title("🏢 Data Warehouse Model")

st.markdown("""
This layer contains the Healthcare Analytics Data Warehouse
implemented using a Star Schema architecture.
""")

st.markdown("---")

# ==================================================
# STAR SCHEMA
# ==================================================

st.subheader("⭐ Star Schema Architecture")

st.graphviz_chart("""
digraph {

rankdir=TB;

node [shape=box style=filled fillcolor=lightblue]

Patient [label="dim_patient"]
Doctor [label="dim_doctor"]
Department [label="dim_department"]
Disease [label="dim_disease"]
Insurance [label="dim_insurance"]
Time [label="dim_time"]

Visit [label="fact_visit" fillcolor=gold]
Billing [label="fact_billing" fillcolor=gold]
Lab [label="fact_lab_test" fillcolor=gold]
Claim [label="fact_insurance_claim" fillcolor=gold]

Patient -> Visit
Doctor -> Visit
Department -> Visit
Disease -> Visit
Time -> Visit

Visit -> Billing
Visit -> Lab
Visit -> Claim

Insurance -> Claim
}
""")

st.markdown("---")

# ==================================================
# DIMENSIONS & FACTS
# ==================================================

st.subheader("📚 Warehouse Components")

tab1, tab2 = st.tabs(
    ["Dimension Tables", "Fact Tables"]
)

with tab1:

    st.info("""
    Dimension tables store descriptive business attributes.
    """)

    dimension_df = pd.DataFrame({
        "Dimension Table": [
            "dim_patient",
            "dim_doctor",
            "dim_department",
            "dim_disease",
            "dim_insurance",
            "dim_time"
        ],
        "Purpose": [
            "Patient Details",
            "Doctor Information",
            "Department Information",
            "Disease Information",
            "Insurance Provider",
            "Calendar & Date Analysis"
        ]
    })

    st.dataframe(
        dimension_df,
        use_container_width=True
    )

with tab2:

    st.info("""
    Fact tables store measurable business transactions.
    """)

    fact_df = pd.DataFrame({
        "Fact Table": [
            "fact_visit",
            "fact_billing",
            "fact_lab_test",
            "fact_insurance_claim"
        ],
        "Purpose": [
            "Patient Visits",
            "Revenue Transactions",
            "Laboratory Tests",
            "Insurance Claims"
        ]
    })

    st.dataframe(
        fact_df,
        use_container_width=True
    )

st.markdown("---")

# ==================================================
# DIMENSION RECORD COUNTS
# ==================================================

st.subheader("📊 Dimension Record Counts")

dimension_tables = [
    "dim_patient",
    "dim_doctor",
    "dim_department",
    "dim_disease",
    "dim_insurance",
    "dim_time"
]

dimension_counts = []

for table in dimension_tables:

    count = pd.read_sql(
        f"SELECT COUNT(*) cnt FROM {table}",
        engine
    )

    dimension_counts.append({
        "Table": table,
        "Records": int(count.iloc[0]["cnt"])
    })

dimension_df = pd.DataFrame(
    dimension_counts
)

st.dataframe(
    dimension_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# FACT RECORD COUNTS
# ==================================================

st.subheader("📈 Fact Record Counts")

fact_tables = [
    "fact_visit",
    "fact_billing",
    "fact_lab_test",
    "fact_insurance_claim"
]

fact_counts = []

for table in fact_tables:

    count = pd.read_sql(
        f"SELECT COUNT(*) cnt FROM {table}",
        engine
    )

    fact_counts.append({
        "Table": table,
        "Records": int(count.iloc[0]["cnt"])
    })

fact_df = pd.DataFrame(
    fact_counts
)

st.dataframe(
    fact_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# SAMPLE DIMENSION DATA
# ==================================================

st.subheader("👤 Sample Dimension Data")

sample_patient = pd.read_sql(
    """
    SELECT *
    FROM dim_patient
    LIMIT 10
    """,
    engine
)

st.dataframe(
    sample_patient,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# SAMPLE FACT DATA
# ==================================================

st.subheader("📋 Sample Fact Data")

sample_visit = pd.read_sql(
    """
    SELECT *
    FROM fact_visit
    LIMIT 10
    """,
    engine
)

st.dataframe(
    sample_visit,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# SCD IMPLEMENTATION
# ==================================================

st.subheader("🔄 Slowly Changing Dimensions")

col1, col2 = st.columns(2)

with col1:

    st.success("""
    SCD Type 1

    • Overwrite existing value

    • No history maintained

    • Used for corrections
    """)

with col2:

    st.success("""
    SCD Type 2

    • Historical tracking

    • effective_date

    • end_date

    • is_current
    """)

st.markdown("---")

# ==================================================
# KEY WAREHOUSE FEATURES
# ==================================================

st.subheader("🚀 Warehouse Features")

feature1, feature2, feature3, feature4 = st.columns(4)

feature1.metric("Dimensions", "6")
feature2.metric("Facts", "4")
feature3.metric("Schema", "Star")
feature4.metric("SCD", "Type 1 & 2")

st.markdown("---")

# ==================================================
# DATA FLOW
# ==================================================

st.subheader("🔄 Warehouse Loading Flow")

st.code("""
Landing Layer
      ↓

Raw Layer
      ↓

Validation & Cleansing
      ↓

Dimension Loading
      ↓

Fact Loading
      ↓

Star Schema Warehouse
""")

st.markdown("---")

# ==================================================
# COMPLETION STATUS
# ==================================================

st.subheader("🏆 Warehouse Deliverables")

st.success("✓ Star Schema Designed")
st.success("✓ Dimension Tables Created")
st.success("✓ Fact Tables Created")
st.success("✓ Primary Keys Defined")
st.success("✓ Foreign Keys Implemented")
st.success("✓ SCD Type 1 Implemented")
st.success("✓ SCD Type 2 Implemented")
st.success("✓ Warehouse Successfully Loaded")