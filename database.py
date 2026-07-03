import sqlite3

# Connect to database
conn = sqlite3.connect("queue_system.db")
cursor = conn.cursor()

# -------------------------
# Users Table
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
)
""")

# -------------------------
# Token Table
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS tokens(
    token_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_email TEXT,
    service TEXT,
    token_number INTEGER,
    status TEXT,
    booking_time TEXT
)
""")

# -------------------------
# Queue Table
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS queue(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token_number INTEGER,
    current_status TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")