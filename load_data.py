from app_model.db import db_connect
from app_model.schema import create_user_tables
from app_model.records import load_csv, read_all_data

if __name__ == "__main__":
    conn = db_connect()
    create_user_tables(conn)
    load_csv(conn)
    df = read_all_data(conn)
    print(df.head())
