# db_helpers.py
import sqlite3
from datetime import date

def connect():
    conn = sqlite3.connect("tips.db")
    return conn

def create_table():
    conn = connect()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS bills (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            restaurant  TEXT,
            bill        REAL,
            tip_pct     REAL,
            total       REAL,
            date        TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_bill(restaurant, bill, tip_pct, total):
    conn = connect()
    conn.execute("""
        INSERT INTO bills (restaurant, bill, tip_pct, total, date)
        VALUES (?, ?, ?, ?, ?)
    """, (restaurant, bill, tip_pct, total, str(date.today())))
    conn.commit()
    conn.close()

def get_history():
    conn = connect()
    cursor = conn.execute("""
        SELECT restaurant, bill, tip_pct, total, date
        FROM bills
        ORDER BY id DESC
        LIMIT 10
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_total_spent():
    conn = connect()
    cursor = conn.execute("""
        SELECT SUM(total)
        FROM bills
    """)
    result = cursor.fetchone()[0]
    conn.close()
    if result is None:
        return 0
    return result

def get_favourite_restaurant():
    conn = connect()
    cursor = conn.execute("""
        SELECT restaurant, COUNT(*) as visits
        FROM bills
        GROUP BY restaurant
        ORDER BY visits DESC
        LIMIT 1
    """)
    result = cursor.fetchone()
    conn.close()
    if result is None:
        return "No restaurants yet"
    return result[0]

def delete_history():
    conn = connect()
    conn.execute("DELETE FROM bills")
    conn.commit()
    conn.close()
    