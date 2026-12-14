import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect("users.db")
cur = conn.cursor()

# Drop old table (only if you are okay losing old data)
cur.execute("DROP TABLE IF EXISTS orders")

# Recreate the orders table with all necessary columns
cur.execute("""
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    color TEXT,
    text TEXT,
    image TEXT,           -- stores the design filename
    quantity INTEGER,
    price REAL,
    total REAL,           -- stores total price (price * quantity)
    full_name TEXT,
    email TEXT,
    phone TEXT,
    address TEXT,
    city TEXT,
    state TEXT,
    pincode TEXT,
    address_type TEXT,    -- optional: home, office, etc.
    payment_method TEXT,
    order_date TEXT
)
""")

conn.commit()
conn.close()

print("✅ Orders table recreated successfully with 'total' column")