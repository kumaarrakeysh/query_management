import hashlib
import pandas as pd
from datetime import datetime
from db_config import get_connection


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def generate_query_id():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MAX(CAST(SUBSTRING(query_id,2) AS UNSIGNED))
        FROM queries
    """)
    last_number = cursor.fetchone()[0]

    conn.close()

    if last_number:
        new_number = last_number + 1
    else:
        new_number = 1

    return f"Q{new_number:03d}"


def fetch_queries():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM queries", conn)
    conn.close()

    df["date_raised"] = pd.to_datetime(df["date_raised"], errors="coerce")
    df["date_closed"] = pd.to_datetime(df["date_closed"], errors="coerce")

    df["resolution_days"] = (
        df["date_closed"] - df["date_raised"]
    ).dt.days

    return df