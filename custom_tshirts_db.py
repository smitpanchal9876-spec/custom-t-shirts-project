from datetime import date
import os
import mysql.connector
from werkzeug.utils import secure_filename

# 1️⃣ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="custom_tshirts"
)
cursor = conn.cursor()

# 2️⃣ Create tables if they don't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    address TEXT
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    design_name VARCHAR(100),
    size VARCHAR(10),
    color VARCHAR(30),
    price DECIMAL(10,2),
    stock INT DEFAULT 50,
    image VARCHAR(255)
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

conn.commit()

# 3️⃣ Insert sample data if empty
cursor.execute("SELECT COUNT(*) FROM customers;")
if cursor.fetchone()[0] == 0:
    cursor.execute(
        "INSERT INTO customers (name, email, phone, address) VALUES (%s, %s, %s, %s)",
        ("John Doe", "john@example.com", "1234567890", "123 Street, City")
    )

cursor.execute("SELECT COUNT(*) FROM products;")
if cursor.fetchone()[0] == 0:
    cursor.execute(
        "INSERT INTO products (design_name, size, color, price, stock, image) VALUES (%s, %s, %s, %s, %s, %s)",
        ("Cool Logo T-Shirt", "M", "Red", 15.99, 50, "design_123.png")
    )

conn.commit()

# 4️⃣ Place an order function
def place_order(customer_id, product_id, order_quantity):
    cursor.execute("SELECT stock, price FROM products WHERE product_id=%s", (product_id,))
    result = cursor.fetchone()
    if result:
        stock, price = result
        if stock >= order_quantity:
            cursor.execute(
                "INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (%s, %s, %s, %s)",
                (customer_id, product_id, order_quantity, date.today())
            )
            cursor.execute(
                "UPDATE products SET stock = stock - %s WHERE product_id=%s",
                (order_quantity, product_id)
            )
            conn.commit()
            print(f"Order placed! Total: ₹{price * order_quantity}, Remaining stock: {stock - order_quantity}")
        else:
            print(f"Not enough stock! Available: {stock}")
    else:
        print("Product not found!")

# Example order
# place_order(customer_id=1, product_id=1, order_quantity=3)

# Close cursor/connection if script ends
# cursor.close()
# conn.close()from datetime import date
import mysql.connector

# ---------------- DATABASE CONNECTION ----------------
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="custom_tshirts"
    )

    cursor = conn.cursor()
    print("Database connected successfully!")

except mysql.connector.Error as err:
    print("Database connection error:", err)
    exit()

# ---------------- CREATE TABLES ----------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    address TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    design_name VARCHAR(100),
    size VARCHAR(10),
    color VARCHAR(30),
    price DECIMAL(10,2),
    stock INT DEFAULT 50,
    image VARCHAR(255)
)
""")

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

conn.commit()

# ---------------- INSERT SAMPLE DATA ----------------

# Insert customer if table empty
cursor.execute("SELECT COUNT(*) FROM customers")
if cursor.fetchone()[0] == 0:

    cursor.execute("""
    INSERT INTO customers (name, email, phone, address)
    VALUES (%s,%s,%s,%s)
    """, ("John Doe", "john@example.com", "1234567890", "123 Street, City"))

# Insert product if table empty
cursor.execute("SELECT COUNT(*) FROM products")
if cursor.fetchone()[0] == 0:

    cursor.execute("""
    INSERT INTO products (design_name,size,color,price,stock,image)
    VALUES (%s,%s,%s,%s,%s,%s)
    """, ("Cool Logo T-Shirt","M","Red",15.99,50,"design_123.png"))

conn.commit()

# ---------------- SHOW PRODUCTS ----------------

def show_products():

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    print("\nAvailable Products:\n")

    for p in products:
        print(p)

# ---------------- PLACE ORDER ----------------

def place_order(customer_id, product_id, quantity):

    # Check customer
    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_id=%s",
        (customer_id,)
    )

    if not cursor.fetchone():
        print("Customer not found!")
        return

    # Check product
    cursor.execute(
        "SELECT stock, price FROM products WHERE product_id=%s",
        (product_id,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Product not found!")
        return

    stock, price = result

    if stock < quantity:
        print(f"Not enough stock! Available: {stock}")
        return

    # Insert order
    cursor.execute("""
    INSERT INTO orders (customer_id, product_id, quantity, order_date)
    VALUES (%s,%s,%s,%s)
    """, (customer_id, product_id, quantity, date.today()))

    # Update stock
    cursor.execute("""
    UPDATE products
    SET stock = stock - %s
    WHERE product_id = %s
    """, (quantity, product_id))

    conn.commit()

    total = price * quantity

    print("\nOrder placed successfully!")
    print("Total Price: ₹", total)

# ---------------- TEST RUN ----------------

if __name__ == "__main__":

    show_products()

    # Example order
    place_order(customer_id=1, product_id=1, quantity=2)

    cursor.close()
    conn.close()