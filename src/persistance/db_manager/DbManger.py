import sqlite3
from config import SQLITE_DB_PATH

class DBManager:
    _instance = None

    def __init__(self, db_path=SQLITE_DB_PATH):
        if not hasattr(self, 'connection'):
            self.db_path = db_path
            self.connection = sqlite3.connect(self.db_path)

    @classmethod
    def get_instance(cls, db_path=SQLITE_DB_PATH):
        if cls._instance is None:
            cls._instance = cls(db_path)
        return cls._instance

    def close(self):
        if self.connection:
            self.connection.close()
            DBManager._instance = None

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