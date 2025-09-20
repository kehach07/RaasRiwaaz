from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Admin(db.Model):
    __tablename__ = 'admins'

    admin_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100))
    surname = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    location = db.Column(db.String(150))
    total_budget = db.Column(db.Numeric(10, 2), default=0)

    sessions = db.relationship('Session', backref='admin', lazy=True)

    def __repr__(self):
        return f"<Admin id={self.admin_id}, name={self.name}, email={self.email}>"
class Dress(db.Model):
    __tablename__ = 'dresses'

    dress_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(150), nullable=False)
    photo_url = db.Column(db.String(255))
    price = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    purchases = db.relationship('Purchase', backref='dress', lazy=True)

    def to_dict(self):
        return {
            "id": self.dress_id,   # ✅ use dress_id instead of id
            "name": self.name,
            "photo_url": self.photo_url.replace("\\", "/") if self.photo_url else "",
            "price": str(self.price),  # ✅ Numeric → string for JSON
            "stock": self.stock,
            "created_at": self.created_at.isoformat()
        }

class Purchase(db.Model):
    __tablename__ = 'purchases'

    purchase_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    dress_id = db.Column(db.Integer, db.ForeignKey('dresses.dress_id'), nullable=False)

    buyer_name = db.Column(db.String(150))
    buyer_location = db.Column(db.String(150))
    buyer_number = db.Column(db.String(20))
    purchase_date = db.Column(db.Date, default=datetime.utcnow)

    money_paid = db.Column(db.Numeric(10, 2), nullable=False, default=0.00)
    payment_medium = db.Column(db.String(20), nullable=False, default="cash")  # "cash" / "online"

    def to_dict(self):
        return {
            "purchase_id": self.purchase_id,
            "dress_id": self.dress_id,
            "buyer_name": self.buyer_name,
            "buyer_location": self.buyer_location,
            "buyer_number": self.buyer_number,
            "purchase_date": self.purchase_date.isoformat(),
            "money_paid": str(self.money_paid),
            "payment_medium": self.payment_medium,
        }


class Expense(db.Model):
    __tablename__ = 'expenses'

    expense_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    category = db.Column(db.String(100))
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    expense_date = db.Column(db.Date, default=datetime.utcnow)


class Session(db.Model):
    __tablename__ = 'sessions'

    session_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    admin_id = db.Column(db.Integer, db.ForeignKey('admins.admin_id'), nullable=False)
    token = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
