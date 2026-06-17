import streamlit as st
import plotly as pt

st.set_page_config(
    page_title="Healthcare Analytics Platform",
    layout="wide"
)

st.title("🏥 Healthcare Analytics Platform")

st.markdown("""
### End-to-End Healthcare Data Warehouse

This project includes:

- ELT Pipeline
- Landing Layer
- Raw Layer
- Data Validation
- Data Cleansing
- Star Schema
- SCD Type 1
- SCD Type 2
- Incremental Loading
- Analytics Dashboard
""")