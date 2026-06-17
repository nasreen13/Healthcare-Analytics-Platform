import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==========================================
# DATABASE CONNECTION
# ==========================================

encoded_password = quote_plus(DB_PASSWORD)

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_DATABASE}"
)

# ==========================================
# CLEAR FACT TABLES
# ==========================================

with engine.begin() as conn:

    conn.exec_driver_sql(
        "SET FOREIGN_KEY_CHECKS = 0"
    )

    conn.exec_driver_sql(
        "DELETE FROM fact_insurance_claim"
    )

    conn.exec_driver_sql(
        "DELETE FROM fact_lab_test"
    )

    conn.exec_driver_sql(
        "DELETE FROM fact_billing"
    )

    conn.exec_driver_sql(
        "DELETE FROM fact_visit"
    )

    conn.exec_driver_sql(
        "SET FOREIGN_KEY_CHECKS = 1"
    )

print("Fact tables cleared")

# ==========================================
# FACT_VISIT
# ==========================================

visit_df = pd.read_sql(
    "SELECT * FROM raw_visit",
    engine
)

visit_df = visit_df[
    [
        "visit_key",
        "patient_key",
        "doctor_key",
        "department_key",
        "disease_key",
        "date_key",
        "visit_count"
    ]
]

visit_df.to_sql(
    "fact_visit",
    con=engine,
    if_exists="append",
    index=False
)

print("fact_visit loaded")

# ==========================================
# FACT_BILLING
# ==========================================

billing_df = pd.read_sql(
    "SELECT * FROM raw_billing",
    engine
)

billing_df["consultation_fee"] = (
    billing_df["amount"] * 0.20
).round(2)

billing_df["treatment_cost"] = (
    billing_df["amount"] * 0.50
).round(2)

billing_df["lab_cost"] = (
    billing_df["amount"] * 0.30
).round(2)

billing_df["total_amount"] = (
    billing_df["amount"]
).round(2)

billing_df = billing_df[
    [
        "billing_key",
        "visit_key",
        "consultation_fee",
        "treatment_cost",
        "lab_cost",
        "total_amount"
    ]
]

billing_df.to_sql(
    "fact_billing",
    con=engine,
    if_exists="append",
    index=False
)

print("fact_billing loaded")

# ==========================================
# FACT_LAB_TEST
# ==========================================

lab_df = pd.read_sql(
    "SELECT * FROM raw_lab_test",
    engine
)

lab_df["test_result"] = "Normal"

lab_df = lab_df[
    [
        "lab_test_key",
        "visit_key",
        "test_name",
        "test_cost",
        "test_result"
    ]
]

lab_df.to_sql(
    "fact_lab_test",
    con=engine,
    if_exists="append",
    index=False
)

print("fact_lab_test loaded")

# ==========================================
# FACT_INSURANCE_CLAIM
# ==========================================

claim_df = pd.read_sql(
    "SELECT * FROM raw_claim",
    engine
)

claim_df["claim_status"] = "Approved"

claim_df = claim_df[
    [
        "claim_key",
        "visit_key",
        "insurance_key",
        "claim_amount",
        "claim_status"
    ]
]

claim_df.to_sql(
    "fact_insurance_claim",
    con=engine,
    if_exists="append",
    index=False
)

print("fact_insurance_claim loaded")

print("\nAll Fact Tables Loaded Successfully")