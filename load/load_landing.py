import pandas as pd

from sqlalchemy import create_engine
from urllib.parse import quote_plus

from config.db_config import *
from extract.extract_data import extract_csv


# Encode special characters in password
encoded_password = quote_plus(DB_PASSWORD)

# Create MySQL connection
engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_DATABASE}"
)


def load_to_landing(file_path, table_name):

    try:

        df = extract_csv(file_path)

        if df is not None:

            df.to_sql(
                name=table_name,
                con=engine,
                if_exists="append",
                index=False
            )

            print(f"{table_name} loaded successfully")

    except Exception as e:

        print(f"Error loading {table_name}")
        print(e)