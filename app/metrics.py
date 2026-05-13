import sqlite3
import pandas as pd
from database import DB_PATH


def load_posts():
    conn = sqlite3.connect(DB_PATH)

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