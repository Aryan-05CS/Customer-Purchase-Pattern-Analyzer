from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = ROOT / "data" / "processed" / "customer_transactions_clean.csv"
DB_FILE = ROOT / "data" / "customer_analysis.db"

def load_database():
    df = pd.read_csv(CSV_FILE)
    with sqlite3.connect(DB_FILE) as conn:
        df.to_sql("sales", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into SQLite database: {DB_FILE}")

if __name__ == "__main__":
    load_database()
