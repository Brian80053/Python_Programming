import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "silver.db")

def init_db():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS searches (
            keyword TEXT PRIMARY KEY,
            count INTEGER DEFAULT 1
        )
        """)

    except sqlite3.Error as e:
        print("DB 오류:", e)
        raise
 
    finally:
        if conn is not None:
            conn.close()

def save_search(keyword):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO searches (keyword, count)
            VALUES (?, 1)
            ON CONFLICT(keyword)
            DO UPDATE SET count = count + 1
        """, (keyword,))

        conn.commit()
    except sqlite3.Error as e:
        print("DB 오류:", e)
        if conn is not None:
            conn.rollback()
        raise

    finally:
        if conn is not None:
            conn.close()

def autocomplete():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        rows = conn.execute("""
            SELECT keyword
            FROM searches
            WHERE keyword IS NOT NULL
              AND TRIM(keyword) != ''
            ORDER BY count DESC
        """).fetchall()
        return [row[0] for row in rows]
    except sqlite3.Error as e:
        print("DB 오류:", e)
        raise

    finally:
        if conn is not None:
            conn.close()
