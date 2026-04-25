"""Helper to run SQL against a CSV using DuckDB."""
import duckdb
import pandas as pd
from pathlib import Path

def run_duckdb(sql: str, csv_path: Path) -> pd.DataFrame:
    """Execute *sql* on the CSV located at *csv_path*.
    The CSV is registered as a virtual table named ``loans``.
    Returns a pandas DataFrame.
    """
    con = duckdb.connect(database=":memory:")
    # Register the CSV as a table called loans
    con.execute(f"CREATE OR REPLACE TABLE loans AS SELECT * FROM read_csv_auto('{csv_path}')")
    df = con.execute(sql).df()
    con.close()
    return df
