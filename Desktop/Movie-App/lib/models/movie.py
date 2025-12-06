from lib.models.db import get_connection

class Movie:
    def __init__(self, title, year, owner):
        self.title = title
        self.year = year
        self.owner = owner

    @staticmethod
    def create_table():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                year TEXT,
                owner TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def save(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO movies (title, year, owner) VALUES (?, ?, ?)', (self.title, self.year, self.owner))
        conn.commit()
        conn.close()

    @staticmethod
    def list(owner):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT title, year FROM movies WHERE owner = ?', (owner,))
        movies = cursor.fetchall()
        conn.close()
        return movies

    @staticmethod
    def search(title, owner):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT title, year FROM movies WHERE owner = ? AND title LIKE ?', (owner, f"%{title}%"))
        movies = cursor.fetchall()
        conn.close()
        return movies

    @staticmethod
    def delete(title, owner):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM movies WHERE owner = ? AND title = ?', (owner, title))
        conn.commit()
        conn.close()
