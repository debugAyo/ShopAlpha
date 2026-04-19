# CodeAlpha Ecommerce Store

A basic e-commerce backend built with Django REST Framework and JWT authentication. Includes product catalog, shopping cart, orders, and user registration/login. SQLite is used by default for easy local setup.

## Features
- User registration, login, and profile
- JWT authentication (access/refresh tokens)
- Product categories and product listing
- Product details with images
- Shopping cart (add/update/remove/clear)
- Order creation and order history
- Stock checks and auto-decrement on order

## Tech Stack
- Python, Django, Django REST Framework
- JWT auth (SimpleJWT)
- SQLite database
- CORS enabled for local frontend

## Project Structure (Key Parts)
- users/ - custom user model, auth endpoints
- products/ - categories, products, images
- cart/ - cart and cart items
- orders/ - order processing
- frontend/ - basic HTML pages

## Setup Instructions

### 1) Clone and enter project
```bash
git clone <your-repo-url>
cd CodeAlpha_EcommerceStore
```

### 2) Create virtual environment
```bash
python -m venv venv
```

Activate it:
- Windows:
```bash
venv\Scripts\activate
```
- Mac/Linux:
```bash
source venv/bin/activate
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Environment variables
Create a .env file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5) Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6) Create admin user
```bash
python manage.py createsuperuser
```

### 7) Start server
```bash
python manage.py runserver
```

Server runs at:
```
http://127.0.0.1:8000/
```

## API Endpoints

### Auth
- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/token/refresh/
- GET /api/auth/profile/ (auth required)

### Products
- GET /api/products/
- GET /api/products/{id}/
- GET /api/products/featured/
- GET /api/products/categories/
- GET /api/products/categories/{slug}/

Admin-only:
- POST /api/products/
- PATCH /api/products/{id}/
- DELETE /api/products/{id}/
- POST /api/products/{id}/upload_image/

### Cart (auth required)
- GET /api/cart/
- POST /api/cart/items/
- PATCH /api/cart/items/{item_id}/
- DELETE /api/cart/items/{item_id}/
- DELETE /api/cart/clear/

### Orders (auth required)
- GET /api/orders/
- POST /api/orders/
- GET /api/orders/{id}/
- POST /api/orders/{id}/cancel/

## Example Auth Request (Login)

```json
POST /api/auth/login/
{
  "email": "user@example.com",
  "password": "yourpassword"
}
```

Response contains JWT tokens:
```json
{
  "user": { "...": "..." },
  "access": "jwt_access_token",
  "refresh": "jwt_refresh_token"
}
```

## Notes
- CORS is enabled for http://localhost:3000 and http://127.0.0.1:5500 for local frontend testing.
- Media uploads are stored in /media/.
- Admin can manage products and categories via Django admin.

## Submission Checklist
- Setup instructions included
- Features listed
- API documented
- Tech stack listed
