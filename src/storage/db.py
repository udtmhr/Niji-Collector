import sqlite3
import json
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_path="data.db"):
        self.conn = sqlite3.connect(db_path)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT,
                title TEXT,
                url TEXT UNIQUE,
                date TEXT,
                content TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()

    def add_news(self, item):
        cursor = self.conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO news (source, title, url, date, content)
                VALUES (?, ?, ?, ?, ?)
            ''', (item['source'], item['title'], item['url'], item['date'], item.get('content', '')))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False # Duplicate

    def get_recent_news(self, limit=10):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM news ORDER BY created_at DESC LIMIT ?', (limit,))
        return cursor.fetchall()

    def close(self):
        self.conn.close()
