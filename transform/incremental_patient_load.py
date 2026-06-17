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

print("\n====================================")
print("INCREMENTAL LOAD STARTED")
print("====================================\n")

# ==========================================

# READ SOURCE DATA

# ==========================================

raw_patient_df = pd.read_sql(
"SELECT * FROM raw_patient",
engine
)

# ==========================================

# GET NEXT AVAILABLE KEY ONCE

# ==========================================

max_key_df = pd.read_sql(
"""
SELECT
COALESCE(MAX(patient_key),0) AS max_key
FROM dim_patient
""",
engine
)

next_key = int(max_key_df.iloc[0]["max_key"]) + 1

print(f"Starting Patient Key : {next_key}")

# ==========================================

# COUNTERS

# ==========================================

insert_count = 0
update_count = 0
skip_count = 0
# ==========================================
# PROCESS RECORDS
# ==========================================

with engine.begin() as conn:

    for _, row in raw_patient_df.iterrows():

        patient_id = row["patient_id"]

        current_df = pd.read_sql(
            f"""
            SELECT *
            FROM dim_patient
            WHERE patient_id = '{patient_id}'
            AND is_current = 'Y'
            """,
            engine
        )

        # ==================================
        # NEW PATIENT
        # ==================================

        if current_df.empty:

            insert_key = next_key
            next_key += 1

            insert_sql = f"""
            INSERT INTO dim_patient
            (
                patient_key,
                patient_id,
                patient_name,
                gender,
                age,
                city,
                blood_group,
                registration_date,
                effective_date,
                end_date,
                is_current
            )
            VALUES
            (
                {insert_key},
                '{row["patient_id"]}',
                '{row["patient_name"]}',
                '{row["gender"]}',
                {int(row["age"])},
                '{row["city"]}',
                'O+',
                CURDATE(),
                CURDATE(),
                NULL,
                'Y'
            )
            """

            conn.exec_driver_sql(insert_sql)

            insert_count += 1

        # ==================================
        # EXISTING PATIENT
        # ==================================

        else:

            current_city = str(
                current_df.iloc[0]["city"]
            ).strip()

            incoming_city = str(
                row["city"]
            ).strip()

            # ------------------------------
            # NO CHANGE
            # ------------------------------

            if current_city == incoming_city:

                skip_count += 1

            # ------------------------------
            # CITY CHANGED (SCD TYPE 2)
            # ------------------------------

            else:

                # Expire old row

                conn.exec_driver_sql(
                    f"""
                    UPDATE dim_patient
                    SET
                        end_date = CURDATE(),
                        is_current = 'N'
                    WHERE patient_id = '{patient_id}'
                    AND is_current = 'Y'
                    """
                )

                insert_key = next_key
                next_key += 1

                insert_sql = f"""
                INSERT INTO dim_patient
                (
                    patient_key,
                    patient_id,
                    patient_name,
                    gender,
                    age,
                    city,
                    blood_group,
                    registration_date,
                    effective_date,
                    end_date,
                    is_current
                )
                VALUES
                (
                    {insert_key},
                    '{row["patient_id"]}',
                    '{row["patient_name"]}',
                    '{row["gender"]}',
                    {int(row["age"])},
                    '{incoming_city}',
                    'O+',
                    CURDATE(),
                    CURDATE(),
                    NULL,
                    'Y'
                )
                """

                conn.exec_driver_sql(insert_sql)

                update_count += 1
# ==========================================

# SUMMARY

# ==========================================

print("\n====================================")
print("INCREMENTAL LOAD COMPLETED")
print("====================================")

print(f"New Patients Inserted : {insert_count}")
print(f"SCD Type 2 Updates    : {update_count}")
print(f"Unchanged Records     : {skip_count}")
print("====================================")