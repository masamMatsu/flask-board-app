import sqlite3

conn = sqlite3.connect("sentiment.db")
c = conn.cursor()

# テーブル作成
c.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT,
    text TEXT,
    label TEXT,
    score REAL
)
""")

conn.commit()
conn.close()