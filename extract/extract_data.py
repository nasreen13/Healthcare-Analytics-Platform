import pandas as pd

def extract_csv(file_path):

    try:

        df = pd.read_csv(file_path)

        print(f"{file_path} loaded successfully")

        return df

    except Exception as e:

        print(f"Error reading {file_path}: {e}")

        return None