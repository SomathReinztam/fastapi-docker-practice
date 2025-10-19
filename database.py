import sqlite3
import os

DATABASE_URL = "fantasy_data.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row  # Esto permite acceder a las columnas por nombre
    return conn

def get_db_connection_2():
    conn = sqlite3.connect(DATABASE_URL)
    return conn
