import pandas as pd
from datetime import datetime
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

# ==========================================
# Database Connection
# ==========================================

encoded_password = quote_plus(DB_PASSWORD)

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_DATABASE}"
)

# ==========================================
# Table Mapping
# ==========================================

TABLE_MAPPING = {
    "landing_patient": "raw_patient",
    "landing_doctor": "raw_doctor",
    "landing_department": "raw_department",
    "landing_disease": "raw_disease",
    "landing_insurance": "raw_insurance",
    "landing_time": "raw_time",
    "landing_visit": "raw_visit",
    "landing_billing": "raw_billing",
    "landing_lab_test": "raw_lab_test",
    "landing_claim": "raw_claim"
}


# ==========================================
# Generic Landing → Raw Function
# ==========================================

def process_table(source_table, target_table):

    start_time = datetime.now()

    try:

        print(f"\nProcessing: {source_table}")

        # Read landing table
        df = pd.read_sql(
            f"SELECT * FROM {source_table}",
            engine
        )

        landing_count = len(df)

        print(f"Landing Records : {landing_count}")

        # ======================================
        # Basic Data Cleansing
        # ======================================

        for col in df.columns:

            if df[col].dtype == "object":

                df[col] = (
                    df[col]
                    .astype(str)
                    .str.strip()
                )

        # ======================================
        # Validation Rules
        # ======================================

        valid_df = df.copy()
        invalid_df = pd.DataFrame()

        # Patient-specific validation
        if source_table == "landing_patient":

            valid_df = df[
                (df["age"] >= 0)
                &
                (df["age"] <= 120)
                &
                (df["patient_id"].notnull())
            ]

            invalid_df = df.drop(valid_df.index)

        print(f"Valid Records   : {len(valid_df)}")
        print(f"Invalid Records : {len(invalid_df)}")

        # ======================================
        # Store Invalid Records
        # ======================================

        if len(invalid_df) > 0:

            error_df = pd.DataFrame({

                "source_table":
                    [source_table] * len(invalid_df),

                "record_id":
                    invalid_df.iloc[:, 0].astype(str),

                "error_type":
                    ["VALIDATION_ERROR"] * len(invalid_df),

                "error_description":
                    ["Record Failed Validation"] * len(invalid_df)

            })

            error_df.to_sql(
                "DATA_QUALITY_ERRORS",
                con=engine,
                if_exists="append",
                index=False
            )

        # ======================================
        # Clear Raw Table
        # ======================================

        with engine.begin() as conn:

            conn.exec_driver_sql(
                f"TRUNCATE TABLE {target_table}"
            )

        # ======================================
        # Load Valid Records
        # ======================================

        valid_df.to_sql(
            target_table,
            con=engine,
            if_exists="append",
            index=False
        )

        end_time = datetime.now()

        # ======================================
        # ETL Logging
        # ======================================

        etl_log = pd.DataFrame({

            "job_name":
                [f"{source_table.upper()}_TO_{target_table.upper()}"],

            "source_table":
                [source_table],

            "target_table":
                [target_table],

            "records_processed":
                [len(valid_df)],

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

        print(f"{target_table} loaded successfully")

    except Exception as e:

        print(f"Error processing {source_table}")
        print(e)

        end_time = datetime.now()

        etl_log = pd.DataFrame({

            "job_name":
                [f"{source_table.upper()}_TO_{target_table.upper()}"],

            "source_table":
                [source_table],

            "target_table":
                [target_table],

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

        etl_log.to_sql(
            "ETL_JOB_LOG",
            con=engine,
            if_exists="append",
            index=False
        )


# ==========================================
# Main Execution
# ==========================================

for source_table, target_table in TABLE_MAPPING.items():

    process_table(
        source_table,
        target_table
    )

print("\nLanding → Raw Transformation Completed")