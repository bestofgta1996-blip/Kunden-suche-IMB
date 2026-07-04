import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "kunden.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS kunden (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vorname TEXT NOT NULL,
            nachname TEXT NOT NULL,
            email TEXT,
            telefon TEXT,
            adresse TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def search_kunden(query):
    conn = get_connection()
    like = f"%{query}%"
    rows = conn.execute(
        """
        SELECT * FROM kunden
        WHERE vorname LIKE ? OR nachname LIKE ? OR email LIKE ?
        ORDER BY nachname, vorname
        """,
        (like, like, like),
    ).fetchall()
    conn.close()
    return rows


def add_kunde(vorname, nachname, email, telefon, adresse):
    conn = get_connection()
    conn.execute(
        "INSERT INTO kunden (vorname, nachname, email, telefon, adresse) VALUES (?, ?, ?, ?, ?)",
        (vorname, nachname, email, telefon, adresse),
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print(f"Datenbank initialisiert unter {DB_PATH}")
