import pandas as pd
from datetime import datetime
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

start_time = datetime.now()

try:

    print("\n====================================")
    print("RAW → WAREHOUSE LOADING STARTED")
    print("====================================")

    # ==========================================
    # DISABLE FK CHECKS
    # ==========================================

    with engine.begin() as conn:

        conn.exec_driver_sql(
            "SET FOREIGN_KEY_CHECKS = 0"
        )

        # FACTS FIRST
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

        # DIMENSIONS
        conn.exec_driver_sql(
            "DELETE FROM dim_doctor"
        )

        conn.exec_driver_sql(
            "DELETE FROM dim_patient"
        )

        conn.exec_driver_sql(
            "DELETE FROM dim_time"
        )

        conn.exec_driver_sql(
            "DELETE FROM dim_insurance"
        )

        conn.exec_driver_sql(
            "DELETE FROM dim_disease"
        )

        conn.exec_driver_sql(
            "DELETE FROM dim_department"
        )

    print("Existing warehouse data cleared")

    # ==========================================
    # DIM_DEPARTMENT
    # ==========================================

    department_df = pd.read_sql(
        "SELECT * FROM raw_department",
        engine
    )

    department_df.to_sql(
        "dim_department",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_department loaded")

    # ==========================================
    # DIM_DISEASE
    # ==========================================

    disease_df = pd.read_sql(
        "SELECT * FROM raw_disease",
        engine
    )

    disease_df.to_sql(
        "dim_disease",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_disease loaded")

    # ==========================================
    # DIM_INSURANCE
    # ==========================================

    insurance_df = pd.read_sql(
        "SELECT * FROM raw_insurance",
        engine
    )

    insurance_df.to_sql(
        "dim_insurance",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_insurance loaded")

    # ==========================================
    # DIM_TIME
    # ==========================================

    time_df = pd.read_sql(
        "SELECT * FROM raw_time",
        engine
    )

    time_df.to_sql(
        "dim_time",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_time loaded")

    # ==========================================
    # DIM_PATIENT
    # ==========================================

    patient_df = pd.read_sql(
        "SELECT * FROM raw_patient",
        engine
    )

    patient_df["blood_group"] = "Unknown"

    patient_df["registration_date"] = "2025-01-01"

    patient_df = patient_df[
        [
            "patient_key",
            "patient_id",
            "patient_name",
            "gender",
            "age",
            "city",
            "blood_group",
            "registration_date"
        ]
    ]

    patient_df.to_sql(
        "dim_patient",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_patient loaded")

    # ==========================================
    # DIM_DOCTOR
    # ==========================================

    doctor_df = pd.read_sql(
        "SELECT * FROM raw_doctor",
        engine
    )

    doctor_df["specialization"] = "General Medicine"

    doctor_df = doctor_df[
        [
            "doctor_key",
            "doctor_id",
            "doctor_name",
            "specialization",
            "department_key"
        ]
    ]

    doctor_df.to_sql(
        "dim_doctor",
        con=engine,
        if_exists="append",
        index=False
    )

    print("dim_doctor loaded")

    # ==========================================
    # FACT_VISIT
    # ==========================================

    visit_df = pd.read_sql(
        "SELECT * FROM raw_visit",
        engine
    )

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
    )

    billing_df["treatment_cost"] = (
        billing_df["amount"] * 0.50
    )

    billing_df["lab_cost"] = (
        billing_df["amount"] * 0.30
    )

    billing_df["total_amount"] = (
        billing_df["amount"]
    )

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

    # ==========================================
    # ENABLE FK CHECKS
    # ==========================================

    with engine.begin() as conn:

        conn.exec_driver_sql(
            "SET FOREIGN_KEY_CHECKS = 1"
        )

    end_time = datetime.now()

    # ==========================================
    # ETL LOG
    # ==========================================

    etl_log = pd.DataFrame({

        "job_name":
            ["RAW_TO_WAREHOUSE"],

        "source_table":
            ["RAW_LAYER"],

        "target_table":
            ["WAREHOUSE_LAYER"],

        "records_processed":
            [len(visit_df)],

        "job_status":
            ["SUCCESS"],

        "start_time":
            [start_time],

        "end_time":
            [end_time],

        "error_message":
            [None]

    })

    etl_log.to_sql(
        "ETL_JOB_LOG",
        con=engine,
        if_exists="append",
        index=False
    )

    print("\n====================================")
    print("RAW → WAREHOUSE LOADING COMPLETED")
    print("====================================")

except Exception as e:

    print("\nRAW → WAREHOUSE FAILED")
    print(e)

    end_time = datetime.now()

    error_log = pd.DataFrame({

        "job_name":
            ["RAW_TO_WAREHOUSE"],

        "source_table":
            ["RAW_LAYER"],

        "target_table":
            ["WAREHOUSE_LAYER"],

        "records_processed":
            [0],

        "job_status":
            ["FAILED"],

        "start_time":
            [start_time],

        "end_time":
            [end_time],

        "error_message":
            [str(e)]

    })

    error_log.to_sql(
        "ETL_JOB_LOG",
        con=engine,
        if_exists="append",
        index=False
    )