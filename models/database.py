import sqlite3

conn = sqlite3.connect('users.db')
cur = conn.cursor()

# Users Table
cur.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# History Table
cur.execute('''
CREATE TABLE IF NOT EXISTS history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    prediction TEXT,
    bmi REAL
)
''')

conn.commit()
conn.close()

print("Database Created Successfully")
''