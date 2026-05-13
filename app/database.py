import sqlite3
from pathlib import Path

DB_PATH = Path("data/feedscope.db")


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        platform TEXT,
        post_id TEXT UNIQUE,
        created_at TEXT,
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
    conn.close()


def insert_post(post):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO posts (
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
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
    conn.close()