# Billing System

A simple billing system developed using Python, FastAPI, PostgreSQL, SQLAlchemy, HTML, CSS, JavaScript, Docker, and Pytest.

This project was developed as part of a Python/FastAPI mini task. The application provides billing calculation, product and denomination stock management, purchase history, CSV export, and background invoice email processing.

---

## Problem

The objective of this project is to build a billing system that allows users to:

- Manage products and available stock.
- Create bills for customers.
- Add multiple products to a single bill.
- Calculate product taxes and total payable amount.
- Accept the amount paid by the customer.
- Calculate the balance amount.
- Calculate the balance using available shop denominations.
- View previous purchases using the customer's email.
- View the items included in a previous purchase.
- Send the invoice to the customer's email in the background.

---

## Features

### Product Management

- Product ID
- Product name
- Available stock
- Unit price
- Tax percentage
- Product stock validation

### Billing

- Customer email input
- Add multiple products to a bill
- Dynamic product and quantity fields using the `Add New` option
- Quantity validation
- Product availability validation
- Tax calculation
- Total price calculation
- Total payable amount calculation
- Rounded bill amount calculation
- Customer paid amount
- Balance amount calculation

### Denomination Management

The application supports the following denominations:

- 500
- 50
- 20
- 10
- 5
- 2
- 1

The available denomination count is maintained as shop inventory.

The application calculates the balance amount and determines the denomination combination required to return the balance to the customer based on the available denominations.

### Purchase History

- Search previous purchases using customer email
- Display previous purchases
- View details of a selected purchase
- Display purchased products and quantities

### Invoice Email

After generating a bill, the invoice email is processed in the background so that the billing operation does not wait for email processing to complete.

### CSV Export

Purchase information can be exported as a CSV file.

---

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Jinja2
- HTML
- CSS
- JavaScript
- Pytest
- Docker
- Docker Compose
- SMTP
- REST APIs
- Swagger / OpenAPI

---

## Project Structure

```text
billing-system/
│
├── app/
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   ├── templates/
│   ├── tests/
│   ├── config.py
│   ├── database.py
│   └── main.py
│
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md


Prerequisites

Make sure the following are installed:

Python 3.x
Docker
Docker Compose
Git
Installation
1. Clone the repository
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd billing-system
2. Create a virtual environment

For Windows:

python -m venv venv

Activate the virtual environment:

venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt

All Python dependencies required to run and test the project are included in requirements.txt.

Environment Configuration

Create a .env file in the project root.

Example:

APP_NAME=Billing System
DEBUG=true
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/billing_system


SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password
SMTP_FROM_EMAIL=your_email@gmail.com

Replace the SMTP values with valid email configuration if invoice email functionality needs to be tested.

Do not commit the .env file to GitHub because it contains sensitive configuration.

PostgreSQL Setup Using Docker

PostgreSQL is used as the application database and is configured through Docker Compose.

Start PostgreSQL:

docker compose up -d

Check the running container:

docker compose ps

Stop the container:

docker compose down
Running the Application

Activate the virtual environment:

venv\Scripts\activate

Start the FastAPI application:

uvicorn app.main:app --reload

The application runs locally using the FastAPI development server.

Swagger API Documentation

After starting the application, open:

http://127.0.0.1:8000/docs

Swagger UI can be used to view and test the available APIs.

Alternative API documentation:

http://127.0.0.1:8000/redoc
Application Pages

The project includes a billing page and a previous purchases page.

Previous purchases can be accessed at:

http://127.0.0.1:8000/purchases-page

The available API routes can also be viewed through Swagger:

http://127.0.0.1:8000/docs
Billing Flow
Enter the customer's email address.
Add one or more products.
Enter the Product ID and quantity.
Click Add New to add additional products.
Enter the available denomination counts.
Enter the amount paid by the customer.
Click Generate Bill.
The application validates the product and available stock.
The application calculates the purchase price and tax.
The application calculates the total payable amount.
The application calculates the balance amount.
The application calculates the denominations required to return the balance.
Product stock is updated after a successful transaction.
Denomination stock is updated after the balance is calculated.
Purchase information is stored in PostgreSQL.
The invoice is processed in the background for email delivery.
Purchase History Flow

The purchase history functionality allows the user to search for previous purchases using the customer's email address.

The application displays the previous purchases associated with that email.

The user can select a purchase to view the products and quantities included in that purchase.

CSV Export

Purchase information can be exported as a CSV file using:

GET /export/purchases

The endpoint is also available through the Swagger documentation.

Testing

The project uses Pytest for automated testing.

Run all tests:

pytest

For detailed test output:

pytest -v
Docker Commands

Start PostgreSQL:

docker compose up -d

Check services:

docker compose ps

Stop services:

docker compose down
Assumptions
Product and denomination data can be seeded into the database.
The available denominations represent the denominations currently available in the shop.
Product stock is validated before generating a bill.
Product stock is reduced after a successful purchase.
Denomination inventory is considered when calculating the balance.
Denomination stock is reduced when denominations are used to return the customer's balance.
The bill amount is rounded according to the required billing calculation.
Invoice email processing is performed in the background.
Database and email configuration are provided through environment variables.
Sensitive credentials are not stored in the source code or committed to GitHub.
Best Practices Followed
Separation of models, schemas, routers, and services
Pydantic-based request and response validation
SQLAlchemy for database interaction
PostgreSQL for persistent data storage
Environment-based configuration
Database transaction handling
Product stock validation
Denomination stock validation
Background processing for invoice emails
Automated testing using Pytest
Docker-based PostgreSQL setup
REST API implementation
Swagger/OpenAPI documentation
Sensitive configuration excluded from source control