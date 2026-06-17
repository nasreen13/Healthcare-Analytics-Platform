from load.load_landing import load_to_landing


files = {

    "data/DIM_PATIENT.csv":
        "landing_patient",

    "data/DIM_DOCTOR.csv":
        "landing_doctor",

    "data/DIM_DEPARTMENT.csv":
        "landing_department",

    "data/DIM_DISEASE.csv":
        "landing_disease",

    "data/DIM_INSURANCE.csv":
        "landing_insurance",

    "data/DIM_TIME.csv":
        "landing_time",

    "data/FACT_VISIT.csv":
        "landing_visit",

    "data/FACT_BILLING.csv":
        "landing_billing",

    "data/FACT_LAB_TEST.csv":
        "landing_lab_test",

    "data/FACT_INSURANCE_CLAIM.csv":
        "landing_claim"
}


for file_path, table_name in files.items():

    load_to_landing(
        file_path,
        table_name
    )