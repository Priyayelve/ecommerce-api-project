from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
ma = Marshmallow(app)

# Association Table
order_product = db.Table(
    'order_product',
    db.Column('order_id', db.Integer, db.ForeignKey('orders.id')),
    db.Column('product_id', db.Integer, db.ForeignKey('products.id'))
)

# User Model
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    address = db.Column(db.String(200))
    email = db.Column(db.String(100), unique=True)

    orders = db.relationship('Order', backref='user', lazy=True)

# Product Model
class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100))
    price = db.Column(db.Float)
    # Order Model
class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True)
    order_date = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))

    products = db.relationship(
        'Product',
        secondary=order_product,
        backref='orders'
    )

# Schemas
class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        include_fk = True

class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product

class OrderSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Order
        include_fk = True

user_schema = UserSchema()
users_schema = UserSchema(many=True)

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)

order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)
# Home Route
@app.route('/')
def home():
    return {"message": "Ecommerce API is Running"}

# CREATE USER
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json

    new_user = User(
        name=data['name'],
        address=data['address'],
        email=data['email']
    )

    db.session.add(new_user)
    db.session.commit()

    return user_schema.jsonify(new_user)

# GET ALL USERS
@app.route('/users', methods=['GET'])
def get_users():
    all_users = User.query.all()
    return users_schema.jsonify(all_users)

# CREATE PRODUCT
@app.route('/products', methods=['POST'])
def create_product():
    data = request.json

    new_product = Product(
        product_name=data['product_name'],
        price=data['price']
    )

    db.session.add(new_product)
    db.session.commit()
    return product_schema.jsonify(new_product)

# GET PRODUCTS
@app.route('/products', methods=['GET'])
def get_products():
    all_products = Product.query.all()
    return products_schema.jsonify(all_products)

# CREATE ORDER
@app.route('/orders', methods=['POST'])
def create_order():
    data = request.json

    new_order = Order(
        user_id=data['user_id']
    )

    db.session.add(new_order)
    db.session.commit()

    return order_schema.jsonify(new_order)

# RUN APP
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)