import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *

encoded_password = quote_plus(DB_PASSWORD)

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_DATABASE}"
)

with engine.begin() as conn:

    conn.exec_driver_sql("SET FOREIGN_KEY_CHECKS = 0")

    conn.exec_driver_sql("DELETE FROM dim_doctor")
    conn.exec_driver_sql("DELETE FROM dim_patient")
    conn.exec_driver_sql("DELETE FROM dim_time")
    conn.exec_driver_sql("DELETE FROM dim_insurance")
    conn.exec_driver_sql("DELETE FROM dim_disease")
    conn.exec_driver_sql("DELETE FROM dim_department")

# ----------------------------------
# DIM_DEPARTMENT
# ----------------------------------

department_df = pd.read_sql(
    "SELECT * FROM raw_department",
    engine
)

department_df["department_code"] = (
    "DEP" +
    department_df["department_key"]
    .astype(str)
    .str.zfill(3)
)

department_df = department_df[
[
"department_key",
"department_code",
"department_name"
]
]

department_df.to_sql(
    "dim_department",
    engine,
    if_exists="append",
    index=False
)

print("dim_department loaded")

# ----------------------------------
# DIM_DISEASE
# ----------------------------------

disease_df = pd.read_sql(
    "SELECT * FROM raw_disease",
    engine
)

disease_df["disease_code"] = (
    "DIS" +
    disease_df["disease_key"]
    .astype(str)
    .str.zfill(3)
)

disease_df["disease_category"] = "General"

disease_df = disease_df[
[
"disease_key",
"disease_code",
"disease_name",
"disease_category",
"department_key"
]
]

disease_df.to_sql(
    "dim_disease",
    engine,
    if_exists="append",
    index=False
)

print("dim_disease loaded")

# ----------------------------------
# DIM_INSURANCE
# ----------------------------------

insurance_df = pd.read_sql(
    "SELECT * FROM raw_insurance",
    engine
)

insurance_df["insurance_type"] = "Private"

insurance_df = insurance_df.rename(
    columns={
        "insurance_provider":
        "provider_name"
    }
)

insurance_df = insurance_df[
[
"insurance_key",
"provider_name",
"insurance_type"
]
]

insurance_df.to_sql(
    "dim_insurance",
    engine,
    if_exists="append",
    index=False
)

print("dim_insurance loaded")

# ----------------------------------
# DIM_TIME
# ----------------------------------

time_df = pd.read_sql(
    "SELECT * FROM raw_time",
    engine
)

time_df["month_name"] = pd.to_datetime(
    time_df["full_date"]
).dt.month_name()

time_df["is_weekend"] = (
    time_df["weekday"]
    .isin(
        ["Saturday", "Sunday"]
    )
).astype(int)

time_df = time_df[
[
"date_key",
"full_date",
"day",
"month",
"month_name",
"quarter",
"year",
"weekday",
"is_weekend"
]
]

time_df.to_sql(
    "dim_time",
    engine,
    if_exists="append",
    index=False
)

print("dim_time loaded")
# ==========================================
# DIM_PATIENT
# ==========================================

import numpy as np

patient_df = pd.read_sql(
    "SELECT * FROM raw_patient",
    engine
)

blood_groups = [
    "A+",
    "A-",
    "B+",
    "B-",
    "AB+",
    "AB-",
    "O+",
    "O-"
]

patient_df["blood_group"] = np.random.choice(
    blood_groups,
    len(patient_df)
)

patient_df["registration_date"] = pd.to_datetime(
    "2025-01-01"
)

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
# ----------------------------------
# DIM_DOCTOR
# ----------------------------------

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
    engine,
    if_exists="append",
    index=False
)

print("dim_doctor loaded")

with engine.begin() as conn:
    conn.exec_driver_sql("SET FOREIGN_KEY_CHECKS = 1")

print("All dimensions loaded successfully")