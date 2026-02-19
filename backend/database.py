import sqlite3

DB_PATH = "data/interactions.db"

def initialize_database():
    """
    Initializes the SQLite database for storing user interactions.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            emotion TEXT,
            verses TEXT,
            response TEXT
        )
        """
    )
    conn.commit()
    conn.close()

def store_interaction(emotion, verses, response):
    """
    Stores a user interaction in the database.

    Args:
        emotion (str): The detected emotion.
        verses (list): The retrieved verses.
        response (str): The generated response.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO interactions (emotion, verses, response) VALUES (?, ?, ?)",
        (emotion, "\n".join(verses), response)
    )
    conn.commit()
    conn.close()