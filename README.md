# E-commerce API Project

This project is a RESTful E-commerce API built using Flask, Flask-SQLAlchemy, Flask-Marshmallow, and MySQL.

## Features
- User CRUD operations
- Product CRUD operations
- Order creation
- Product and order relationships
- JSON API responses

## Technologies Used
- Python
- Flask
- SQLAlchemy
- Marshmallow
- MySQL

## Endpoints
### Users
- GET /users
- POST /users
- PUT /users/<id>
- DELETE /users/<id>

### Products
- GET /products
- POST /products
- PUT /products/<id>
- DELETE /products/<id>

### Orders
- POST /orders
- GET /orders/user/<user_id>

## Running the Project
Install dependencies:

```bash
pip install Flask Flask-SQLAlchemy Flask-Marshmallow marshmallow-sqlalchemy mysql-connector-python
