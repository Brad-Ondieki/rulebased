import sqlite3

def get_connection():

    conn = sqlite3.connect(
        "database_tables_1.db"
    )

    return conn
