import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("SELECT id, image FROM orders")
rows = cur.fetchall()

for r in rows:
    print(r)

conn.close()