# custom-t-shirts-project
# 👕 CustomTee – Custom T-Shirt Designing & Ordering Website

## 📌 Project Overview

**CustomTee** is a web-based application that allows users to design and customize their own T-shirts online. Users can choose T-shirt colors, add custom text, upload images, adjust font styles, and create personalized designs.

The application also provides an online ordering system where users can place orders, manage their designs, and track their order status.

The main objective of this project is to provide an easy-to-use platform for creating and ordering personalized T-shirts.

## 🚀 Features

- **User Registration & Login:** Secure user authentication.
- **Dashboard:** User-friendly dashboard for managing activities.
- **Custom T-Shirt Designer:** Customize T-shirts with different colors and designs.
- **Text Customization:** Add text with different fonts, sizes, colors, and styles.
- **Image Upload:** Upload personal images for T-shirt designs.
- **Design Preview:** Preview customized T-shirts before ordering.
- **Dynamic Pricing:** Automatically calculate prices according to size and quantity.
- **Checkout System:** Enter delivery details and place orders.
- **Multiple Payment Options:** Card, UPI, and Cash on Delivery.
- **My Orders:** View previously placed orders.
- **Order Tracking:** Track order progress from Ordered to Delivered.
- **Admin Dashboard:** Manage users, designs, and customer orders.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| Bootstrap | Responsive design |
| JavaScript | Interactive functionality |
| SQLite / MySQL | Database |
| html2canvas | Capture customized T-shirt designs |

*Use the database name that matches your final project implementation.*

## 📂 Project Structure

```text
CustomTee/
│
├── app.py
├── models.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── design.html
│   ├── checkout.html
│   ├── orders.html
│   └── admin/
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── designs/
│
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

**Step 1: Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Open the project folder**

```bash
cd CustomTee
```

**Step 3: Install required dependencies**

```bash
python -m pip install -r requirements.txt
```

**Step 4: Run the Flask application**

```bash
python app.py
```

**Step 5: Open in your browser**

```text
http://127.0.0.1:5000
```

## 💰 Pricing System

The website calculates T-shirt prices according to size and quantity.

| T-Shirt Size | Price Multiplier |
|---|---:|
| S | 1.0x |
| M | 1.1x |
| L | 1.2x |
| XL | 1.3x |
| XXL | 1.4x |

**Base Price:** ₹250

**Total Price = Quantity × Base Price × Size Multiplier**

## 📦 Order Tracking

Users can track their orders through the following stages:

1. Ordered
2. Confirmed
3. Shipped
4. Out for Delivery
5. Delivered

## 🎯 Project Objectives

- To provide an online platform for personalized T-shirt designing.
- To make T-shirt customization simple and convenient.
- To provide an easy online ordering process.
- To calculate product prices automatically.
- To provide order management and tracking facilities.

## 🔮 Future Enhancements

- Online payment gateway integration.
- Live 3D T-shirt preview.
- More customization options.
- Email and SMS order notifications.
- Improved admin analytics.

## 👨‍💻 Developer

**Smit Mahesh Panchal**

- Project: CustomTee – Custom T-Shirt Designing & Ordering Website

## 📄 License

This project is developed for educational purposes as part of an academic project.
