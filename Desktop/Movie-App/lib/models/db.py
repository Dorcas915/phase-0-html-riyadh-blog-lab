import sqlite3

DATABASE = "movie.db"

def get_connection():
    return sqlite3.connect(DATABASE)
