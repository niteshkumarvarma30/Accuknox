import requests
import sqlite3


API_URL = "https://openlibrary.org/subjects/programming.json"


response = requests.get(API_URL)
response.raise_for_status()
data = response.json()


books = data["works"]


conn = sqlite3.connect("books.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER
)
""")


for book in books[:20]:  
    title = book.get("title")
    author = book.get("authors", [{}])[0].get("name")
    year = book.get("first_publish_year")

    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year)
    )

conn.commit()


cursor.execute("SELECT title, author, year FROM books LIMIT 10")
for row in cursor.fetchall():
    print(row)

conn.close()
