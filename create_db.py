import sqlite3

conn = sqlite3.connect("instance/bookings.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    guests INTEGER NOT NULL,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    table_id INTEGER NOT NULL
)
""")

conn.commit()
conn.close()

print("База данных создана!")
