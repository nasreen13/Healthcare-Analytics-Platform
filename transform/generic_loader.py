import pandas as pd

def load_raw_table(
    df,
    table_name,
    engine
):

    with engine.begin() as conn:

        conn.exec_driver_sql(
            f"TRUNCATE TABLE {table_name}"
        )

    df.to_sql(
        table_name,
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name} loaded")