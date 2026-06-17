import streamlit as st
import pandas as pd

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="SCD Type 1",
    page_icon="🔄",
    layout="wide"
)

# ==================================================
# HEADER
# ==================================================

st.title("🔄 Slowly Changing Dimension (SCD) Type 1")

st.markdown("""
SCD Type 1 overwrites existing data when changes occur.
No historical information is maintained.

It is commonly used for correcting mistakes,
standardizing values, and updating non-historical attributes.
""")

st.markdown("---")

# ==================================================
# CONCEPT
# ==================================================

st.subheader("📚 What is SCD Type 1?")

st.info("""
When a value changes, the old value is replaced with the new value.

History is not preserved.

Only the latest version of the record exists.
""")

st.markdown("---")

# ==================================================
# VISUAL FLOW
# ==================================================

st.subheader("🔄 SCD Type 1 Process")

st.graphviz_chart("""
digraph {

rankdir=LR;

node [shape=box style=filled fillcolor=lightblue]

Old [label="Old Record"]
Update [label="Update Value"]
New [label="Overwrite Record"]

Old -> Update
Update -> New
}
""")

st.markdown("---")

# ==================================================
# BEFORE AFTER EXAMPLE
# ==================================================

st.subheader("🩺 Healthcare Example")

col1, col2 = st.columns(2)

with col1:

    st.markdown("### Before Update")

    before_df = pd.DataFrame({
        "doctor_id": ["D001"],
        "doctor_name": ["Dr Jhon"]
    })

    st.dataframe(
        before_df,
        use_container_width=True
    )

with col2:

    st.markdown("### After Update")

    after_df = pd.DataFrame({
        "doctor_id": ["D001"],
        "doctor_name": ["Dr John"]
    })

    st.dataframe(
        after_df,
        use_container_width=True
    )

st.success("Old value is overwritten. No history is maintained.")

st.markdown("---")

# ==================================================
# SQL IMPLEMENTATION
# ==================================================

st.subheader("💻 SQL Implementation")

st.code("""
UPDATE dim_doctor
SET doctor_name = 'Dr John'
WHERE doctor_id = 'D001';
""", language="sql")

st.markdown("---")

# ==================================================
# BEFORE VS AFTER TABLE
# ==================================================

st.subheader("📊 Data Comparison")

comparison_df = pd.DataFrame({
    "Attribute": ["doctor_name"],
    "Before": ["Dr Jhon"],
    "After": ["Dr John"]
})

st.dataframe(
    comparison_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# ADVANTAGES
# ==================================================

st.subheader("✅ Advantages")

st.success("""
• Easy to implement

• Fast updates

• Requires less storage

• Suitable for correcting errors

• Maintains latest data only
""")

st.markdown("---")

# ==================================================
# LIMITATIONS
# ==================================================

st.subheader("⚠️ Limitations")

st.warning("""
• Historical values are lost

• Cannot track changes over time

• Not suitable for auditing

• No record versioning
""")

st.markdown("---")

# ==================================================
# HEALTHCARE USE CASES
# ==================================================

st.subheader("🏥 Healthcare Use Cases")

use_case_df = pd.DataFrame({
    "Scenario": [
        "Doctor Name Correction",
        "Department Name Correction",
        "Typographical Errors",
        "Standardized Naming"
    ],
    "Use SCD Type 1": [
        "Yes",
        "Yes",
        "Yes",
        "Yes"
    ]
})

st.dataframe(
    use_case_df,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# TYPE 1 VS TYPE 2
# ==================================================

st.subheader("⚖️ SCD Type 1 vs SCD Type 2")

comparison = pd.DataFrame({
    "Feature": [
        "History",
        "Storage",
        "Performance",
        "Complexity"
    ],
    "SCD Type 1": [
        "No",
        "Low",
        "Fast",
        "Simple"
    ],
    "SCD Type 2": [
        "Yes",
        "Higher",
        "Moderate",
        "Advanced"
    ]
})

st.dataframe(
    comparison,
    use_container_width=True
)

st.markdown("---")

# ==================================================
# PROJECT IMPLEMENTATION
# ==================================================

st.subheader("🚀 Project Implementation")

st.success("""
Implemented in Healthcare Analytics Platform

Examples:

✓ Doctor Name Corrections

✓ Department Name Corrections

✓ Data Standardization

✓ Typographical Fixes
""")

st.markdown("---")

# ==================================================
# COMPLETION STATUS
# ==================================================

st.subheader("🏆 Deliverables")

st.success("✓ SCD Type 1 Concept Implemented")
st.success("✓ Update Logic Implemented")
st.success("✓ Healthcare Examples Documented")
st.success("✓ Warehouse Integration Completed")