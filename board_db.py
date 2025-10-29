import sqlite3
from datetime import datetime

class BoardDB:
    def __init__(self, db_path="board.db"):
        self.db_path = db_path

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def save(self, text):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            INSERT INTO history (created_at, text)
            VALUES (?, ?)
        """, (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), text))
        conn.commit()
        conn.close()

    def fetch_all(self):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            SELECT id, created_at, text
            FROM history
            ORDER BY id DESC
        """)
        rows = c.fetchall()
        conn.close()
        return rows

    def delete_all(self):
        conn = self._connect()
        c = conn.cursor()
        c.execute("DELETE FROM history")
        conn.commit()
        conn.close()

    def delete_by_id(self, entry_id):
        conn = self._connect()
        c = conn.cursor()
        c.execute("DELETE FROM history WHERE id = ?", (entry_id,))
        conn.commit()
        conn.close()