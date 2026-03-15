import pandas as pd
from db_config import get_connection

# Loading dataset
df = pd.read_csv("initial_queries.csv")

df = df.drop_duplicates()

df["status"] = df["status"].str.strip().str.capitalize()

df["date_raised"] = pd.to_datetime(df["date_raised"], errors="coerce")
df["date_closed"] = pd.to_datetime(df["date_closed"], errors="coerce")


conn = get_connection()
cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO queries
        (query_id, client_email, client_mobile, query_heading,
         query_description, status, date_raised, date_closed)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row["query_id"],
        row["client_email"],
        str(row["client_mobile"]),
        row["query_heading"],
        row["query_description"],
        row["status"],
        row["date_raised"],
        row["date_closed"]
    ))

conn.commit()
conn.close()

print("Data Imported Successfully!")