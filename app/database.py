import os
import psycopg2
from psycopg2.extras import RealDictCursor


DATABASE_URL = os.getenv("DATABASE_URL")


def get_conn():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL environment variable is not set")
    return psycopg2.connect(DATABASE_URL, sslmode="require")


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id SERIAL PRIMARY KEY,
        platform TEXT,
        post_id TEXT UNIQUE,
        created_at TIMESTAMPTZ,
        author TEXT,
        content TEXT,
        url TEXT,
        keyword TEXT,
        orientation TEXT,
        orientation_score REAL,
        aggression_score REAL,
        extremity_score REAL
    )
    """)

    conn.commit()
    cur.close()
    conn.close()


def insert_post(post):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO posts (
        platform,
        post_id,
        created_at,
        author,
        content,
        url,
        keyword,
        orientation,
        orientation_score,
        aggression_score,
        extremity_score
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (post_id) DO NOTHING
    """, (
        post["platform"],
        post["post_id"],
        post["created_at"],
        post["author"],
        post["content"],
        post["url"],
        post["keyword"],
        post["orientation"],
        post["orientation_score"],
        post["aggression_score"],
        post["extremity_score"],
    ))

    conn.commit()
    cur.close()
    conn.close()