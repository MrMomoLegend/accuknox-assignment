import sqlite3
from pathlib import Path

import requests


def fetch_books():
    url = "https://openlibrary.org/search.json?q=python&limit=20"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    docs = response.json()["docs"]

    books = []
    for doc in docs:
        title = doc.get("title")
        if title is None:
            continue
        authors = doc.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown"
        year = doc.get("first_publish_year")
        books.append((title, author, year))

    return books


def save_books(rows):
    database_path = Path(__file__).parent / "books.db"
    connection = sqlite3.connect(database_path)
    try:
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
            rows,
        )
        connection.commit()
    finally:
        connection.close()


def show_books():
    database_path = Path(__file__).parent / "books.db"
    connection = sqlite3.connect(database_path)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            SELECT title, author, publication_year
            FROM books
            ORDER BY publication_year
            """
        )
        print(f"{'Title':<45} {'Author':<30} Year")
        print("-" * 85)
        for title, author, year in cursor.fetchall():
            display_author = author if len(author) <= 30 else f"{author[:27]}..."
            print(f"{title[:45]:<45} {display_author:<30} {year}")
    finally:
        connection.close()


if __name__ == "__main__":
    books = fetch_books()
    save_books(books)
    show_books()
