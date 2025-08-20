import os
import sqlite3 as sql

class Database:
    def __init__(self, db_name: str = "database.db"):
        self._db_name = db_name

    def _connect(self):
        self._conn = sql.connect(self._db_name)
        self._cursor = self._conn.cursor()

    def _disconnect(self):
        self._cursor.close()
        self._conn.close()

    def _read_query(self, query: str) -> str:
        with open("database/queries/" + query + ".sql", "r") as file:
            return file.read()

    def execute(self, query: str, params: tuple = (), fetch_count: int = -1) -> list:
        try:
            self._connect()

            self._cursor.execute(self._read_query(query), params)
            self._conn.commit()

            if fetch_count > 1:
                return self._cursor.fetchmany(fetch_count)
            elif fetch_count < 1:
                return self._cursor.fetchall()
            else:
                return self._cursor.fetchone()
        except Exception as e:
            print(f"Error in query {query}.sql: {e}")
            self._conn.rollback()
        finally:
            self._disconnect()