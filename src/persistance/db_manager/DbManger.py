import sqlite3
from config import SQLITE_DB_PATH

class DBManager:
    def __init__(
            self,
            db_path = SQLITE_DB_PATH
    ):
        self.db_path = db_path
        self.connection = sqlite3.connect(self.db_path)

    def close(self):
        if self.connection:
            self.connection.close()

    def get_connection(self):
        return self.connection

    def execute(self, query, params=None):
        cursor = self.connection.cursor()
        cursor.execute(query, params or [])
        self.connection.commit()
        cursor.close()

    def fetch(self, query, params=None):
        cursor = self.connection.cursor()
        cursor.execute(query, params or [])
        results = cursor.fetchall()
        cursor.close()
        return results

    def get_instance(self):
        return self