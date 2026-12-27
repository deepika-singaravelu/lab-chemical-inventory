import sqlite3

conn = sqlite3.connect("inventory.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS chemicals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity REAL NOT NULL,
    unit TEXT NOT NULL,
    expiry_date TEXT NOT NULL
)
""")

conn.commit()
conn.close()
print("Database ready")