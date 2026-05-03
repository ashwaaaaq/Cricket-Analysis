import sqlite3

def get_connection():
    conn = sqlite3.connect("cricket.db", check_same_thread=False)
    create_tables(conn)
    return conn

def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        team TEXT,
        role TEXT,
        runs INTEGER,
        wickets INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        team1 TEXT,
        team2 TEXT,
        score TEXT,
        status TEXT
    )
    """)

    conn.commit()