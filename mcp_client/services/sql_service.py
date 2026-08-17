import sqlite3
from pathlib import Path
from config.paths import BASE_DIR

DATABASE = BASE_DIR / "database" / "company.db"


class SQLService:

    @staticmethod
    def execute(query: str):

        conn = sqlite3.connect(DATABASE)

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]