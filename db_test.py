import mysql.connector
import datetime

# 1️⃣ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="custom_tshirts"
)

cursor = conn.cursor()

# 2️⃣ Create Customers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    address TEXT
)
""")

# 3️⃣ Create Products Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    design_name VARCHAR(100),
    size VARCHAR(10),
    color VARCHAR(30),
    price DECIMAL(10,2)
)
""")

# 4️⃣ Create Orders Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# 5️⃣ Insert Customer
cursor.execute("""
INSERT INTO customers (name, email, phone, address)
VALUES (%s, %s, %s, %s)
""", ("John Doe", "john@example.com", "1234567890", "123 Street, City"))

# Get inserted customer id
customer_id = cursor.lastrowid

# 6️⃣ Insert Product
cursor.execute("""
INSERT INTO products (design_name, size, color, price)
VALUES (%s, %s, %s, %s)
""", ("Cool Logo T-Shirt", "M", "Red", 15.99))

# Get inserted product id
product_id = cursor.lastrowid

# 7️⃣ Insert Order
order_date = datetime.date.today()

cursor.execute("""
INSERT INTO orders (customer_id, product_id, quantity, order_date)
VALUES (%s, %s, %s, %s)
""", (customer_id, product_id, 2, order_date))

# 8️⃣ Commit changes
conn.commit()

# 9️⃣ Show Customers
print("Customers:")
cursor.execute("SELECT * FROM customers")
for row in cursor.fetchall():
    print(row)

# 🔟 Show Products
print("\nProducts:")
cursor.execute("SELECT * FROM products")
for row in cursor.fetchall():
    print(row)

# 1️⃣1️⃣ Show Orders
print("\nOrders:")
cursor.execute("SELECT * FROM orders")
for row in cursor.fetchall():
    print(row)

# 1️⃣2️⃣ Close Connection
cursor.close()
conn.close()