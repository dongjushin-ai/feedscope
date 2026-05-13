import os
import psycopg2
import pandas as pd


DATABASE_URL = os.getenv("DATABASE_URL")


def get_conn():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL environment variable is not set")
    return psycopg2.connect(DATABASE_URL, sslmode="require")


def load_posts():
    conn = get_conn()

    df = pd.read_sql_query(
        "SELECT * FROM posts ORDER BY created_at DESC",
        conn
    )

    conn.close()
    return df


def summarize(df):
    if df.empty:
        return {
            "bias_score": 0,
            "extremity_score": 0,
            "aggression_score": 0,
            "total_posts": 0
        }

    return {
        "bias_score": df["orientation_score"].mean(),
        "extremity_score": df["extremity_score"].mean(),
        "aggression_score": df["aggression_score"].mean(),
        "total_posts": len(df)
    }