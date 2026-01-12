import os
import shutil
import sqlite3

import pandas as pd
import requests

DB_URL = "https://storage.googleapis.com/benchmarks-artifacts/travel-db/travel2.sqlite"
LOCAL_FILE = "travel2.sqlite"
BACKUP_FILE = "travel2.backup.sqlite"


def download_db(overwrite: bool = False) -> str:
    """Download the travel database if it doesn't exist."""
    if overwrite or not os.path.exists(LOCAL_FILE):
        response = requests.get(DB_URL)
        response.raise_for_status()
        with open(LOCAL_FILE, "wb") as f:
            f.write(response.content)
        shutil.copy(LOCAL_FILE, BACKUP_FILE)
    return LOCAL_FILE


def update_dates(file: str) -> str:
    """Convert the flights to present time for the tutorial."""
    shutil.copy(BACKUP_FILE, file)
    conn = sqlite3.connect(file)
    cursor = conn.cursor()

    tables = pd.read_sql(
        "SELECT name FROM sqlite_master WHERE type='table';", conn
    ).name.tolist()
    tdf = {}
    for t in tables:
        tdf[t] = pd.read_sql(f"SELECT * from {t}", conn)

    example_time = pd.to_datetime(
        tdf["flights"]["actual_departure"].replace("\\N", pd.NaT)
    ).max()
    current_time = pd.to_datetime("now").tz_localize(example_time.tz)
    time_diff = current_time - example_time

    tdf["bookings"]["book_date"] = (
        pd.to_datetime(tdf["bookings"]["book_date"].replace("\\N", pd.NaT), utc=True)
        + time_diff
    )

    datetime_columns = [
        "scheduled_departure",
        "scheduled_arrival",
        "actual_departure",
        "actual_arrival",
    ]
    for column in datetime_columns:
        tdf["flights"][column] = (
            pd.to_datetime(tdf["flights"][column].replace("\\N", pd.NaT)) + time_diff
        )

    for table_name, df in tdf.items():
        df.to_sql(table_name, conn, if_exists="replace", index=False)
    del df
    del tdf
    conn.commit()
    conn.close()

    return file


def get_db() -> str:
    """Initialize and return the database path."""
    db_path = download_db()
    return update_dates(db_path)
