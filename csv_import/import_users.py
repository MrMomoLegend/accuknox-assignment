import csv
import sqlite3
from pathlib import Path


def import_users():
    csv_path = Path(__file__).parent / "users.csv"
    database_path = Path(__file__).parent / "users.db"
    rows_read = 0
    rows_inserted = 0
    rows_skipped = 0

    connection = sqlite3.connect(database_path)
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
            """
        )

        with csv_path.open(newline="", encoding="utf-8") as csv_file:
            for row in csv.DictReader(csv_file):
                rows_read += 1
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip().lower()

                if not name or "@" not in email:
                    rows_skipped += 1
                    continue

                cursor.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )
                if cursor.rowcount:
                    rows_inserted += 1
                else:
                    rows_skipped += 1

        connection.commit()

        print(f"Rows read: {rows_read}")
        print(f"Rows inserted: {rows_inserted}")
        print(f"Rows skipped: {rows_skipped}")
        print("\nUsers in database:")
        cursor.execute("SELECT id, name, email FROM users ORDER BY id")
        for user in cursor.fetchall():
            print(user)
    finally:
        connection.close()


if __name__ == "__main__":
    import_users()
