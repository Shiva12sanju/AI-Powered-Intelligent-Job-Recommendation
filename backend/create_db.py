import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS recommendations(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
job_title TEXT,
score REAL
)
""")

conn.commit()
conn.close()

print("Database Created")