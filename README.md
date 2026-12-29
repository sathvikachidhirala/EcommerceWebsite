# E-Commerce Website

A full-stack e-commerce web application developed using **Python, Django, MySQL, HTML, CSS, Bootstrap, and JavaScript**. The application is organised into three Django apps — `admins`, `employee`, and `customer` — with separate functionality for managing the store, handling products and categories, and shopping.

## Features

### Admin Module
- Admin login and logout.
- Admin dashboard.
- Add, view, edit, and delete employee records.
- Add, view, edit, and delete product categories.
- Add, view, edit, and delete products.
- View customer orders.

### Employee Module
- Employee login and logout.
- Employee dashboard.
- View products and categories.
- View customer orders.
- Update order status.

### Customer Module
- Customer registration, login, and logout.
- Browse available products.
- Add products to the shopping cart.
- Increase or decrease cart item quantities.
- Remove items from the cart.
- View cart details and total.
- Proceed through checkout and place an order.
- View order history.

## Technology Stack

- **Backend:** Python, Django
- **Database:** MySQL (configured for a local XAMPP/MariaDB setup)
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Additional packages:** Django REST Framework, Pillow
- **Development tools:** Visual Studio Code, XAMPP

> Django REST Framework is included in the project settings. The current source code does not contain implemented API endpoints, serializers, or API views.

## Django App Structure

The project uses three main Django applications:

| App | Responsibility |
|---|---|
| `admins` | Admin authentication, employee management, category management, product management, and viewing orders |
| `employee` | Employee authentication, viewing products/categories/orders, and updating order status |
| `customer` | Customer registration and login, product browsing, cart operations, checkout, and order history |

## Main Database Models

| Model | App | Purpose |
|---|---|---|
| `Users` | `admins` | Stores user account details and roles |
| `Employee` | `employee` | Stores employee-specific information |
| `Category` | `employee` | Stores product category information |
| `Product` | `employee` | Stores product details |
| `Customer` | `customer` | Stores customer-specific information |
| `Cart` | `customer` | Represents a customer's shopping cart |
| `CartItem` | `customer` | Stores products and quantities in a cart |
| `Order` | `customer` | Stores customer order information |
| `OrderItem` | `customer` | Stores the products included in an order |

## Project Structure

```text
EcommerceWebsite/
├── EcommerceWebsite/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── admins/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── employee/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── customer/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12 (recommended for this dependency set)
- XAMPP with MySQL/MariaDB
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sathvikachidhirala/EcommerceWebsite.git
cd EcommerceWebsite
```

### 2. Create and activate a virtual environment

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

On macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

1. Start MySQL from the XAMPP Control Panel.
2. Open phpMyAdmin.
3. Create a database named `ecommerce`.

The current Django settings use the following local database configuration:

- Database: `ecommerce`
- Username: `root`
- Password: empty (the default local XAMPP configuration)
- Host: `localhost`
- Port: `3306`

If your MySQL username, password, or port is different, update the `DATABASES` setting in `EcommerceWebsite/settings.py` before running the project.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

The application routes are configured under:

- Admin: `http://127.0.0.1:8000/admins/`
- Employee: `http://127.0.0.1:8000/employee/`
- Customer: `http://127.0.0.1:8000/customer/`

## Notes

- The project uses a local MySQL/MariaDB database. Create the `ecommerce` database before running migrations.
- Uploaded images are stored under the project's `media/` directory during development.
- The database credentials and Django secret key in the development settings should not be used as-is in a production deployment. Configure secrets through environment variables and set `DEBUG = False` before deploying.
- This is a learning project and has not been presented as a production-ready e-commerce system.
- A payment gateway integration is not included in the current source code.

## Learning Outcomes

Through this project, I gained practical experience with:

- Developing a multi-app web application using Django.
- Organising application functionality into separate modules.
- Designing relational database models and relationships.
- Implementing login, logout, and session-based workflows.
- Building product, category, cart, and order management features.
- Connecting a Django application to MySQL.
- Building frontend pages using HTML, CSS, Bootstrap, and JavaScript.

## Author

**Ch. Sathvika**  
B.Tech Civil Engineering with a CSE Minor  
National Institute of Technology, Warangal

GitHub: [sathvikachidhirala](https://github.com/sathvikachidhirala)
