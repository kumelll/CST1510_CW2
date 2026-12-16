import pandas as pd 
from pathlib import Path

PATH_CSV = Path(__file__).parent.parent /"DATA"/"raw.csv"

def load_csv(conn, path = PATH_CSV):
    df=pd.read_csv(path)
    df.to_sql("records",conn,if_exists="replace",index=False)
    print(f"Loaded {len(df)} records")

def read_all_data(conn):
    df = pd.read_sql("SELECT * FROM records",conn)
    return df