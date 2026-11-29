import sqlite3
from datetime import date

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

def add_card(deck_id, front, back):
    # New cards show up in study mode immediately.
    today = date.today().isoformat()
    conn = get_connection()
    conn.execute("INSERT INTO cards (deck_id, front, back, next_review) VALUES (?, ?, ?, ?)", (deck_id, front, back, today))
    conn.commit()
    conn.close()

def get_cards(deck_id):
    conn = get_connection()
    rows = conn.execute("SELECT id, front, back, box, next_review FROM cards WHERE deck_id = ?", (deck_id,)).fetchall()
    conn.close()
    return rows

def update_card(card_id, front, back):
    conn = get_connection()
    conn.execute("UPDATE cards SET front = ?, back = ? WHERE id = ?", (front, back, card_id))
    conn.commit()
    conn.close()

def delete_card(card_id):
    conn = get_connection()
    conn.execute("DELETE FROM cards WHERE id = ?", (card_id,))
    conn.commit()
    conn.close()

def get_due_cards(deck_id, today):
    conn = get_connection()
    # Dates are stored in YMD which allows <= to find the cards that are due today or earlier
    rows = conn.execute("SELECT id, front, back, box FROM cards WHERE deck_id = ? AND next_review <= ?", (deck_id, today)).fetchall()
    conn.close()
    return rows

def update_card_schedule(card_id, box, next_review):
    conn = get_connection()
    conn.execute("UPDATE cards SET box = ?, next_review = ? WHERE id = ?", (box, next_review, card_id))
    conn.commit()
    conn.close()


