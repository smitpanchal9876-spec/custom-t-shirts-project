from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()   # ✅ ONLY CREATE HERE

class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    address = db.Column(db.String(200))
    color = db.Column(db.String(50))
    text = db.Column(db.String(200))
    quantity = db.Column(db.Integer)
    price = db.Column(db.Float)
    image = db.Column(db.String(200))
