
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_NAME = BASE_DIR / "companyintel.db"

def create_database():

    datasets = {
        "leadership": "leadership.csv",
        "verified_leadership": "verified_leadership.csv",
        "financials": "financials.csv",
        "company_network": "company_network.csv",
        "locations": "locations.csv"
    }

    with sqlite3.connect(DB_NAME) as conn:

        for table, filename in datasets.items():

            path = BASE_DIR / filename

            if path.exists():

                df = pd.read_csv(path)
                df = df.drop_duplicates()

                df.to_sql(
                    table,
                    conn,
                    if_exists="replace",
                    index=False
                )

                print(f"{table}: {len(df)} records stored")

            else:
                print(f"Missing dataset: {filename}")

def get_leadership():

    with sqlite3.connect(DB_NAME) as conn:

        return pd.read_sql_query(
            "SELECT * FROM leadership", conn
        )

def database_stats():

    results = []

    with sqlite3.connect(DB_NAME) as conn:

        tables = conn.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table'
        """).fetchall()

        for table in tables:

            name = table[0]

            count = conn.execute(
                f'SELECT COUNT(*) FROM "{name}"'
            ).fetchone()[0]

            results.append({
                "Table": name,
                "Records": count
            })

    return pd.DataFrame(results)

if __name__ == "__main__":

    create_database()

    print("\nDATABASE SUMMARY")
    print(database_stats())