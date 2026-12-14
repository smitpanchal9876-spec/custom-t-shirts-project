import sqlite3

conn = sqlite3.connect("users.db")
cur = conn.cursor()

cur.execute("UPDATE orders SET image=?", ("design_1772720824.png",))

conn.commit()
conn.close()

print("Image updated")