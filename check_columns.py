import sqlite3

db_path = r"C:\sqlite_db\data.db"

conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute("PRAGMA table_info(orders);")
columns = cur.fetchall()
print("Columns in orders table:")
for col in columns:
    print(col)

conn.close()
