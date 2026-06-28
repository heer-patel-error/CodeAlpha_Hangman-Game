# database.py

import sqlite3
import os



BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "data", "scores.db")


def create_database():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        player TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_score(player, score):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO scores(player, score) VALUES (?, ?)",
        (player, score)
    )

    conn.commit()
    conn.close()


def get_top_scores():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT player, score FROM scores ORDER BY score DESC LIMIT 10"
    )

    data = cursor.fetchall()

    conn.close()

    return data