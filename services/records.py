import sqlite3
from datetime import datetime, timezone

def _conn(database):
    conn = sqlite3.connect(database)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(database):
    with _conn(database) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, value REAL NOT NULL, created_at TEXT NOT NULL)')

def list_records(database):
    with _conn(database) as conn:
        rows = conn.execute('SELECT id, name, value, created_at FROM records ORDER BY id DESC').fetchall()
    return [dict(row) for row in rows]

def add_record(database, name, value):
    with _conn(database) as conn:
        cur = conn.execute('INSERT INTO records(name,value,created_at) VALUES(?,?,?)', (name, value, datetime.now(timezone.utc).isoformat()))
        row = conn.execute('SELECT id,name,value,created_at FROM records WHERE id=?', (cur.lastrowid,)).fetchone()
    return dict(row)

def get_summary(database):
    with _conn(database) as conn:
        row = conn.execute('SELECT COUNT(*) AS count, COALESCE(SUM(value),0) AS total, COALESCE(AVG(value),0) AS average FROM records').fetchone()
    return dict(row)
