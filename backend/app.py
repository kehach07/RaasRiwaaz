import os
from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import func
# App setup
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

# Config
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5MB max

db = SQLAlchemy(app)

# -----------------------
# Models
# -----------------------
class Admin(db.Model):
    __tablename__ = "admins"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(150), nullable=False)
    surname = db.Column(db.String(150))
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    location = db.Column(db.String(150))
    total_budget = db.Column(db.Numeric(10,2), default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "location": self.location,
            "total_budget": str(self.total_budget),
            "created_at": self.created_at.isoformat()
        }

class Dress(db.Model):
    __tablename__ = "dresses"

    dress_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(150), nullable=False)
    photo_url = db.Column(db.String(255))
    price = db.Column(db.Numeric(10, 2), nullable=False)
    costprice = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.dress_id,
            "name": self.name,
            "photo_url": self.photo_url,
            "price": str(self.price),
            "costprice": str(self.costprice),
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
    payment_medium = db.Column(db.String(20), nullable=False, default="cash")  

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
    category = db.Column(db.String(100), nullable=False)
    material_name = db.Column(db.String(150), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    photo_url = db.Column(db.String(255), nullable=True)
    expense_date = db.Column(db.Date, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.expense_id,
            "category": self.category,
            "material_name": self.material_name,
            "amount": str(self.amount),
            "photo_url": self.photo_url,
            "expense_date": self.expense_date.isoformat(),
        }
    
@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)
# -----------------------
# Admin APIs
# -----------------------
@app.route("/api/admin/register", methods=["POST"])
def register_admin():
    data = request.json
    if not data.get("name") or not data.get("password"):
        return jsonify({"error": "Name and password required"}), 400

    if Admin.query.filter_by(name=data["name"]).first():
        return jsonify({"error": "name already registered"}), 409

    hashed_password = generate_password_hash(data["password"])

    new_admin = Admin(
        name=data.get("name"),
        surname=data.get("surname"),
        email=data["email"],
        password_hash=hashed_password,
        location=data.get("location"),
        total_budget=data.get("total_budget", 0)
    )
    db.session.add(new_admin)
    db.session.commit()
    return jsonify({"message": "Admin registered successfully", "admin": new_admin.to_dict()}), 201

@app.route("/api/admin/login", methods=["POST"])
def login_admin():
    data = request.json
    name = data.get("name")
    password = data.get("password")

    if not name or not password:
        return jsonify({"error": "Name and password required"}), 400

    admin = Admin.query.filter_by(name=name).first()
    if not admin or not check_password_hash(admin.password_hash, password):
        return jsonify({"error": "Invalid email or password"}), 401

    return jsonify({"message": "Login successful", "admin": admin.to_dict()}), 200

@app.route("/api/dresses", methods=["GET"])
def get_dresses():
    dresses = Dress.query.order_by(Dress.created_at.desc()).all()
    return jsonify([d.to_dict() for d in dresses])

@app.route("/api/dresses/add", methods=["POST"])
def add_dress():
    name = request.form.get("name")
    price = request.form.get("price")
    costprice = request.form.get("costprice")
    stock = request.form.get("stock")
    image = request.files.get("image")
    if not (name and price and stock and image):
        return jsonify({"error": "Missing fields"}), 400
    filename = secure_filename(image.filename)
    image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
    new_dress = Dress(
        name=name,
        price=price,
        stock=stock,
        costprice=costprice,
        photo_url=f"uploads/{filename}"
    )
    db.session.add(new_dress)
    db.session.commit()
    return jsonify(new_dress.to_dict()), 201

@app.route("/api/dresses/<int:dress_id>", methods=["GET"])
def get_dress(dress_id):
    dress = Dress.query.get(dress_id)
    if not dress:
        return jsonify({"error": "Dress not found"}), 404
    return jsonify(dress.to_dict()), 200

@app.route("/api/dresses/<int:dress_id>", methods=["PUT"])
def update_dress(dress_id):
    dress = Dress.query.get(dress_id)
    if not dress:
        return jsonify({"error": "Dress not found"}), 404
    name = request.form.get("name")
    price = request.form.get("price")
    costprice = request.form.get("costprice")
    stock = request.form.get("stock")
    image = request.files.get("image")
    if name:
        dress.name = name
    if price:
        dress.price = price
    if costprice:
        dress.price = costprice
    if stock:
        dress.stock = stock
    if image:
        filename = secure_filename(image.filename)
        image.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        dress.photo_url = f"uploads/{filename}"
    db.session.commit()
    return jsonify(dress.to_dict()), 200

@app.route("/api/dresses/<int:dress_id>", methods=["DELETE"])
def delete_dress(dress_id):
    dress = Dress.query.get(dress_id)
    if not dress:
        return jsonify({"error": "Dress not found"}), 404

    # Delete image file if exists
    if dress.photo_url:
        image_path = os.path.join(app.config["UPLOAD_FOLDER"], os.path.basename(dress.photo_url))
        if os.path.exists(image_path):
            os.remove(image_path)

    db.session.delete(dress)
    db.session.commit()
    return jsonify({"message": "Dress deleted successfully", "id": dress_id}), 200
# -----------------------
# Purchase APIs
# -----------------------
@app.route("/api/purchases/add", methods=["POST"])
def add_purchase():
    data = request.json
    dress_id = data.get("dress_id")
    buyer_name = data.get("buyer_name")
    buyer_location = data.get("buyer_location")
    buyer_number = data.get("buyer_number")
    money_paid = data.get("money_paid")
    payment_medium = data.get("payment_medium")
    if not (dress_id and buyer_name and buyer_number and money_paid and payment_medium):
        return jsonify({"error": "Missing required fields"}), 400
    purchase = Purchase(
        dress_id=dress_id,
        buyer_name=buyer_name,
        buyer_location=buyer_location,
        buyer_number=buyer_number,
        money_paid=money_paid,
        payment_medium=payment_medium,
    )
    db.session.add(purchase)
    db.session.commit()
    return jsonify(purchase.to_dict()), 201

@app.route("/api/purchases", methods=["GET"])
def get_purchases():
    name_filter = request.args.get("name", "").strip()
    dress_filter = request.args.get("dress", "").strip()

    # Join Purchase with Dress using correct key: Purchase.dress_id -> Dress.dress_id
    query = db.session.query(
        Purchase.purchase_id,
        Purchase.buyer_name,
        Purchase.buyer_number,
        Purchase.buyer_location,
        Purchase.purchase_date,
        Purchase.payment_medium,
        Purchase.money_paid,
        Dress.name.label("dress_name")
    ).join(Dress, Purchase.dress_id == Dress.dress_id)

    if name_filter:
        query = query.filter(Purchase.buyer_name.ilike(f"%{name_filter}%"))
    if dress_filter:
        query = query.filter(Dress.name.ilike(f"%{dress_filter}%"))

    purchases = query.all()

    result = []
    for p in purchases:
        result.append({
            "purchase_id": p.purchase_id,
            "buyer_name": p.buyer_name,
            "buyer_number": p.buyer_number,
            "buyer_location": p.buyer_location,
            "purchase_date": p.purchase_date.strftime("%Y-%m-%d %H:%M:%S"),
            "payment_medium": p.payment_medium,
            "money_paid": str(p.money_paid),
            "dress_name": p.dress_name,
        })

    return jsonify(result), 200

# -----------------------
# Expense APIs
# -----------------------
@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    expenses = Expense.query.order_by(Expense.expense_date.desc()).all()
    total = sum([float(exp.amount) for exp in expenses])
    return jsonify({"expenses": [exp.to_dict() for exp in expenses], "total": total})

@app.route("/api/expenses", methods=["POST"])
def add_expense():
    category = request.form.get("category")
    material_name = request.form.get("material_name")
    amount = request.form.get("amount")
    photo = request.files.get("photo")
    if not (category and material_name and amount):
        return jsonify({"error": "Missing required fields"}), 400
    photo_url = None
    if photo:
        filename = secure_filename(photo.filename)
        photo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        photo_url = f"uploads/{filename}"
    expense = Expense(
        category=category,
        material_name=material_name,
        amount=amount,
        photo_url=photo_url
    )
    db.session.add(expense)
    db.session.commit()
    return jsonify(expense.to_dict()), 201

@app.route("/api/expenses/<int:expense_id>", methods=["PUT"])
def update_expense(expense_id):
    expense = Expense.query.get(expense_id)
    if not expense:
        return jsonify({"error": "Expense not found"}), 404
    category = request.form.get("category")
    material_name = request.form.get("material_name")
    amount = request.form.get("amount")
    photo = request.files.get("photo")
    if category:
        expense.category = category
    if material_name:
        expense.material_name = material_name
    if amount:
        expense.amount = amount
    if photo:
        filename = secure_filename(photo.filename)
        photo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        expense.photo_url = f"uploads/{filename}"
    db.session.commit()
    return jsonify(expense.to_dict()), 200

@app.route("/api/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    expense = Expense.query.get(expense_id)
    if not expense:
        return jsonify({"error": "Expense not found"}), 404
    db.session.delete(expense)
    db.session.commit()
    return jsonify({"message": "Expense deleted"}), 200


@app.route("/api/summary", methods=["GET"])
def get_summary():
    # --- Revenue from Purchases ---
    revenue = db.session.query(func.sum(Purchase.money_paid)).scalar() or 0

    # --- Cost from Expenses ---
    cost = db.session.query(func.sum(Expense.amount)).scalar() or 0

    # --- Revenue by Payment Medium (Pie Chart) ---
    revenue_by_medium = db.session.query(
        Purchase.payment_medium,
        func.sum(Purchase.money_paid)
    ).group_by(Purchase.payment_medium).all()

    revenue_medium_data = [
        {"payment_medium": r[0], "total": float(r[1])} for r in revenue_by_medium
    ]

    # --- Monthly Revenue (Bar Graph) ---
    monthly_revenue = db.session.query(
        func.strftime("%Y-%m", Purchase.purchase_date),  # YYYY-MM format
        func.sum(Purchase.money_paid)
    ).group_by(func.strftime("%Y-%m", Purchase.purchase_date)).all()

    monthly_revenue_data = [
        {"month": m[0], "total": float(m[1])} for m in monthly_revenue
    ]

    # --- Profit/Loss ---
    profit_loss = float(revenue) - float(cost)

    return jsonify({
        "total_revenue": float(revenue),
        "total_cost": float(cost),
        "profit_loss": profit_loss,
        "revenue_by_medium": revenue_medium_data,
        "monthly_revenue": monthly_revenue_data
    }), 200

# -----------------------
# Home
# -----------------------
@app.route("/")
def home():
    return "Raas Riwaaz Flask App is running!"

# -----------------------
# Run
# -----------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)