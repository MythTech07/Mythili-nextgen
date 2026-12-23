import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("scrapmatch.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.executescript("""
    CREATE TABLE IF NOT EXISTS scraps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        seller TEXT NOT NULL,
        material TEXT NOT NULL,
        category TEXT NOT NULL,
        quantity REAL NOT NULL,
        location TEXT NOT NULL,
        notes TEXT,
        estimated_value REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS buyers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        location TEXT NOT NULL,
        contact TEXT
    );
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        scrap_id INTEGER NOT NULL,
        buyer_id INTEGER NOT NULL,
        score INTEGER NOT NULL,
        FOREIGN KEY(scrap_id) REFERENCES scraps(id),
        FOREIGN KEY(buyer_id) REFERENCES buyers(id)
    );
    """)
    count = db.execute("SELECT COUNT(*) FROM buyers").fetchone()[0]
    if count == 0:
        db.executemany(
            "INSERT INTO buyers (name, category, location, contact) VALUES (?, ?, ?, ?)",
            [
                ("GreenLoop Recyclers", "Plastic", "Chennai", "demo@example.com"),
                ("Metro Paper Recovery", "Paper", "Chennai", "demo@example.com"),
                ("MetalWorks Exchange", "Metal", "Vellore", "demo@example.com"),
                ("Textile Renew Hub", "Textile", "Chennai", "demo@example.com"),
                ("Circular Glass Co.", "Glass", "Chennai", "demo@example.com"),
            ]
        )
    db.commit()
    db.close()
