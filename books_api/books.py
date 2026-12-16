import json
import sqlite3
from pathlib import Path

import requests


url = "https://openlibrary.org/search.json?q=python&limit=20"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()
docs = data["docs"]

books = []
for doc in docs:
    title = doc.get("title")
    authors = doc.get("author_name", [])
    author = ", ".join(authors) if authors else "Unknown"
    year = doc.get("first_publish_year")
    books.append((title, author, year))

database_path = Path(__file__).with_name("books.db")
connection = sqlite3.connect(database_path)
cursor = connection.cursor()
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT,
        publication_year INTEGER,
        UNIQUE(title, author)
    )
    """
)
cursor.executemany(
    "INSERT OR IGNORE INTO books (title, author, publication_year) "
    "VALUES (?, ?, ?)",
    books,
)
connection.commit()
cursor.execute("SELECT COUNT(*) FROM books")
print("Rows in books table:", cursor.fetchone()[0])
connection.close()
