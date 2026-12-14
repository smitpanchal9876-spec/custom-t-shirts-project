import sqlite3
import os

# --------------------------
# Set database path
# --------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "users.db")  # or "database.db" if you prefer

# --------------------------
# Connect to database
# --------------------------
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# --------------------------
# Create Users table
# --------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# --------------------------
# Create Orders table
# --------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    color TEXT,
    text TEXT,
    quantity INTEGER,
    price REAL,
    full_name TEXT,
    email TEXT,
    phone TEXT,
    city TEXT,
    state TEXT,
    pincode TEXT,
    payment_method TEXT,
    order_date TEXT
)
""")

# --------------------------
# Add optional columns if missing
# --------------------------
optional_columns = {
    "image": "TEXT",
    "address": "TEXT",
    "address_type": "TEXT",
    "total": "REAL"
}

for column, col_type in optional_columns.items():
    try:
        cur.execute(f"ALTER TABLE orders ADD COLUMN {column} {col_type}")
    except sqlite3.OperationalError:
        # Column already exists
        pass

# --------------------------
# Commit and close
# --------------------------
conn.commit()
conn.close()

print("✅ Database initialized. All tables and columns are ensured!")