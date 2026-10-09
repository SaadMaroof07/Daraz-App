# Daraz App Backend

This project is a small e-commerce backend inspired by Daraz-style online shopping. It is built using Django and Django REST Framework and provides APIs for managing users, categories, products, shopping cart, and orders.

## Project Purpose

This application is used to manage a marketplace where:

- Customers can sign up and buy products
- Shopkeepers can add product categories and products
- Admin can manage shopkeeper permissions and oversee system behavior
- Customers can add items to cart, place orders, and track status
- Stock quantity is checked before placing/removing orders

In simple words, this project is a backend system for an online store where products are sold and orders are processed.

## Main Features

### 1. User Management
- Custom user model is used instead of default Django user
- Roles are defined:
  - `SA` = Super Admin
  - `SK` = Shopkeeper
  - `C` = Customer
- Users can be promoted to shopkeeper by admin

### 2. Category Management
- Shopkeepers can create product categories
- Category is linked to the shopkeeper who created it

### 3. Product / Item Management
- Products are stored as items
- Each item belongs to a category
- Fields include:
  - product name
  - quantity
  - price
  - description
- Quantity and price validations are applied

### 4. Cart Management
- Customers can add products to their cart
- Quantity is checked against available stock
- Existing cart items are updated instead of creating duplicates
- Customers can update or delete items from cart

### 5. Order Management
- Customers can place orders from their cart
- Order status and payment state are stored
- Stock is reduced when order is created
- Cart is cleared automatically after successful order
- Admin/shopkeeper can update order status

### 6. Order Item Tracking
- Each order keeps item-wise details
- If an order item is removed, the product stock is restored accordingly

## Technologies Used

- Python
- Django
- Django REST Framework (DRF)
- SQLite database
- Django Filters
- Token Authentication
- Custom permissions for role-based access

## Project Structure

- `DA/` = main Django project config
- `app/models.py` = database models
- `app/views.py` = business logic and API endpoints
- `app/serializers.py` = JSON conversion for models
- `app/urls.py` = route definitions
- `app/permission.py` = custom role-based permissions
- `app/choices.py` = role and status enums

## Role Logic

This project uses role-based access control:

- Admin can manage users and system-level actions
- Shopkeepers can manage categories and products
- Customers can manage their cart and orders

## How It Works

1. A customer signs up.
2. A shopkeeper creates product categories.
3. Shopkeeper adds products with stock and pricing.
4. Customer adds products to cart.
5. System checks stock availability.
6. Customer places an order.
7. Product stock is deducted.
8. Order status can be tracked and updated by admin/shopkeeper.

## Run the Project

From the project directory:

```bash
cd DA
python manage.py migrate
python manage.py runserver
```

Then open the API in browser or Postman at:

```text
http://127.0.0.1:8000/
```

## Summary

This project is a basic online shopping backend that demonstrates how an e-commerce platform can manage users, products, carts, and orders using Django REST API architecture.
