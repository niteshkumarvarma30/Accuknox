import csv
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

with open("users.csv", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

conn.commit()
conn.close()
