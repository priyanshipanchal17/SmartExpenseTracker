import sqlite3

conn = sqlite3.connect("database.db")

conn.execute('''
CREATE TABLE IF NOT EXISTS expenses(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
amount REAL,
category TEXT,
date TEXT
)
''')

conn.commit()
conn.close()

print("Database Created")