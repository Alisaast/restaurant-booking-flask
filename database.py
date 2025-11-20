import sqlite3
from flask import g

DATABASE = "instance/bookings.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(
            DATABASE,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# Запрос с параметрами
def query_db(query, args=(), one=False):
    db = get_db()
    cur = db.execute(query, args)
    rows = cur.fetchall()
    cur.close()
    return (rows[0] if rows else None) if one else rows


# Добавление новой брони
def add_booking(name, phone, guests, date, time, table_id):
    db = get_db()
    db.execute("""
        INSERT INTO bookings (name, phone, guests, date, time, table_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, phone, guests, date, time, table_id))
    db.commit()


# Проверка занятости столика
def is_table_taken(table_id, date, time):
    result = query_db("""
        SELECT * FROM bookings
        WHERE table_id = ? AND date = ? AND time = ?
    """, (table_id, date, time), one=True)

    return result is not None

def get_booked_tables(date, time):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT table_id FROM bookings
        WHERE date = ? AND time = ? AND status = 'confirmed'
    """, (date, time))

    result = [row[0] for row in cur.fetchall()]
    conn.close()
    return result
