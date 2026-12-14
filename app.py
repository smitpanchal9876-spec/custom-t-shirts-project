from models import Order
from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import hashlib

app = Flask(__name__)
app.secret_key = "custom_tshirt_secret"

# ---------- DATABASE ----------
def init_db():
    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()

        # Users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT UNIQUE,
                password TEXT
            )
        """)

        # Designs table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS designs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                color TEXT,
                text TEXT,
                image TEXT,
                price REAL,
                quantity INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)

        conn.commit()

init_db()

# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("home.html")


# ---------- REGISTER ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password_raw = request.form.get("password")

        if not name or not email or not password_raw:
            flash("All fields are required!", "danger")
            return redirect(url_for("register"))

        password = hashlib.sha256(password_raw.encode()).hexdigest()

        try:
            with sqlite3.connect("users.db") as conn:
                cur = conn.cursor()
                cur.execute(
                    "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                    (name, email, password)
                )
                conn.commit()

            flash("Registration successful! Please login.", "success")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("Email already exists!", "danger")
            return redirect(url_for("register"))

    return render_template("register.html")









@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'admin' and password == 'admin123':
            session.clear()          # 🔥 clear old sessions
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))

        flash("Invalid Admin Credentials", "danger")
        return redirect(url_for('admin_login'))

    return render_template('admin_login.html')





@app.route('/admin/dashboard')
def admin_dashboard():

    if not session.get('admin'):
        return redirect(url_for('home'))

    with sqlite3.connect("users.db") as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        # Total users
        cur.execute("SELECT COUNT(*) FROM users")
        total_users = cur.fetchone()[0]

        # Total designs
        cur.execute("SELECT COUNT(*) FROM designs")
        total_designs = cur.fetchone()[0]

        # Total orders
        cur.execute("SELECT COUNT(*) FROM orders")
        total_orders = cur.fetchone()[0]

        # Recent orders
        cur.execute("""
            SELECT 
                u.name,
                o.image,
                o.price,
                o.quantity,
                o.address,
                o.city,
                o.state,
                o.pincode
            FROM orders o
            JOIN users u ON o.user_id = u.id
            ORDER BY o.id DESC
            LIMIT 10
        """)

        orders = cur.fetchall()

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_designs=total_designs,
        total_orders=total_orders,
        orders=orders
    )




@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    session.clear()
    return redirect(url_for('home'))  # Redirect to home page



# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password_raw = request.form.get("password")

        if not email or not password_raw:
            flash("Please enter both email and password!", "danger")
            return redirect(url_for("login"))

        password = hashlib.sha256(password_raw.encode()).hexdigest()

        with sqlite3.connect("users.db") as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, name FROM users WHERE email=? AND password=?",
                (email, password)
            )
            user = cur.fetchone()

        if user:
            session["user_id"] = user[0]
            session["user_name"] = user[1]

            print("✅ Login successful")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password!", "danger")
        return redirect(url_for("login"))

    return render_template("login.html")




@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session["user_name"]
    )

@app.route("/products")
def products():

    import mysql.connector

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="custom_tshirts"
    )

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    return render_template("products.html", products=products)


# ---------- DESIGN PAGE ----------
@app.route("/design")
def design():
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    return render_template("design.html")




# ---------- SAVE DESIGN ----------
import os
import base64
from datetime import datetime
from flask import request, redirect, url_for
import sqlite3

UPLOAD_FOLDER = "static/designs"

@app.route("/save_design", methods=["POST"])
def save_design():
    color = request.form.get("color")
    text = request.form.get("text")
    image_data = request.form.get("image")
    price = request.form.get("price")
    quantity = request.form.get("quantity")

    # Convert base64 image to file
    image_data = image_data.split(",")[1]
    image_bytes = base64.b64decode(image_data)

    # Create filename
    filename = f"design_{int(datetime.now().timestamp()*1000)}.png"

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    # Save image
    with open(filepath, "wb") as f:
        f.write(image_bytes)

    # ⭐ Store filename in session
    session["design_image"] = filename

    return redirect(url_for("checkout"))


# ---------- CHECKOUT ----------
@app.route("/checkout")
def checkout():
    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT price, quantity
            FROM designs
            ORDER BY id DESC
            LIMIT 1
        """)
        design = cur.fetchone()

    if not design:
        return redirect(url_for("design"))

    price, quantity = design
    total = float(price) * int(quantity)

    return render_template(
        "checkout.html",
        price=price,
        quantity=quantity,
        total=total
    )



# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))

# ---------- USER ORDERS ----------
@app.route("/orders")
def orders():
    # Check if user is logged in
    if not session.get("user_id"):
        return redirect(url_for("login"))

    user_id = session["user_id"]

    with sqlite3.connect("users.db") as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        cur.execute("""
            SELECT *
            FROM orders
            WHERE user_id = ?
            ORDER BY id DESC
        """, (user_id,))

        orders = cur.fetchall()

    return render_template("orders.html", orders=orders)

@app.route("/track-order/<int:order_id>")
def track_order(order_id):
    conn = sqlite3.connect("users.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders WHERE id = ?", (order_id,))
    order = cursor.fetchone()

    conn.close()

    if not order:
        return "Order not found", 404

    return render_template("track_order.html", order=order)







# ---------- EDIT PROFILE ----------
@app.route("/edit_profile", methods=["GET", "POST"])
def edit_profile():
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    user_id = session["user_id"]

    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()
        
        # GET user info
        if request.method == "GET":
            cur.execute("SELECT name, email FROM users WHERE id=?", (user_id,))
            user = cur.fetchone()
            if user:
                return render_template("edit_profile.html", name=user[0], email=user[1])
            else:
                flash("User not found!", "danger")
                return redirect(url_for("dashboard"))

        # POST updates
        elif request.method == "POST":
            new_name = request.form.get("name")
            new_email = request.form.get("email")
            new_password = request.form.get("password")  # optional

            if not new_name or not new_email:
                flash("Name and Email are required!", "danger")
                return redirect(url_for("edit_profile"))

            # Hash password if provided
            if new_password:
                hashed_password = hashlib.sha256(new_password.encode()).hexdigest()
                cur.execute(
                    "UPDATE users SET name=?, email=?, password=? WHERE id=?",
                    (new_name, new_email, hashed_password, user_id)
                )
            else:
                cur.execute(
                    "UPDATE users SET name=?, email=? WHERE id=?",
                    (new_name, new_email, user_id)
                )
            conn.commit()
            session["user"] = new_name  # update session name
            flash("Profile updated successfully!", "success")
            return redirect(url_for("dashboard"))
        
@app.route("/order-details/<int:order_id>")
def order_details(order_id):
    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()
        cur.execute("""
            SELECT payment_method, price, quantity, total
            FROM orders
            WHERE id=? AND user_id=?
        """, (order_id, session["user_id"]))

        order = cur.fetchone()

    if not order:
        flash("Order not found!", "danger")
        return redirect(url_for("dashboard"))

    payment, price, quantity, total = order

    return render_template(
        "order_details.html",
        order_id=order_id,
        payment=payment,
        price=price,
        quantity=quantity,
        total=total
    )


#------BACKEND--------
@app.route('/place_order', methods=['POST'])
def place_order():

    if "user_id" not in session:
        flash("Please login first!", "warning")
        return redirect(url_for("login"))

    image = session.get("design_image")

    with sqlite3.connect("users.db") as conn:
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO orders (
                user_id, full_name, email, phone, address,
                city, state, pincode, address_type,
                payment_method, price, quantity, total, image
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session["user_id"],
            request.form['full_name'],
            request.form['email'],
            request.form['phone'],
            request.form['address'],
            request.form['city'],
            request.form['state'],
            request.form['pincode'],
            request.form['address_type'],
            request.form['payment_method'],
            request.form['price'],
            request.form['quantity'],
            request.form['total'],
            image
        ))

        order_id = cur.lastrowid
        conn.commit()

    return redirect(url_for('order_details', order_id=order_id))

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        # Your logic here
        pass
    return render_template("forgot_password.html")


if __name__ == "__main__":
    app.run(debug=True)
    



