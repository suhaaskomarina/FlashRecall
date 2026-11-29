import sqlite3

DB_FILE = "flashrecall.db"

def get_connection():
    return sqlite3.connect(DB_FILE)

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS decks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            deck_id INTEGER NOT NULL,
            front TEXT NOT NULL,
            back TEXT NOT NULL,
            box INTEGER NOT NULL DEFAULT 1,
            next_review TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_deck(name):
    conn = get_connection()
    conn.execute("INSERT INTO decks (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()

def get_decks():
    conn = get_connection()
    rows = conn.execute("SELECT id, name FROM decks").fetchall()
    conn.close()
    return rows

def delete_deck(deck_id):
    conn = get_connection()
    # Delete the cards first so that the cards don't end up pointing to a nonexistent deck
    conn.execute("DELETE FROM cards WHERE deck_id = ?", (deck_id,))
    conn.execute("DELETE FROM decks WHERE id = ?", (deck_id,))
    conn.commit()
    conn.close()
