import sqlite3
import os

# ✅ Use a folder outside OneDrive
db_folder = r"C:\sqlite_db"
if not os.path.exists(db_folder):
    os.makedirs(db_folder)

# Use a standard .db extension
db_path = os.path.join(db_folder, "data.db")

# Connect to the database (creates new file if it doesn't exist)
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create a table with the correct 'color' column
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    color TEXT NOT NULL,
    quantity INTEGER NOT NULL
)
""")

conn.commit()
conn.close()

print(f"Database created successfully at: {db_path}")
