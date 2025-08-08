# SQLite Database Insertion by using SQLAlchemy and Multi-Threading in Python

    This project demostrates how multiple database insertions are executed **simultaneously** using **Python multi-threading**. **SQLAlchemy** is used here to integrate **SQLite** databases through **Object Relational Mapping(ORM)**.

## Features

    - Three separate databases - users, products, orders
    - SQLAlchemy based model creation and insertion
    - Multi-threading execution for parallel inserts
    - Data validation in application logic

## Technologies Used

    - Python 3.13.0
    - SQLAlchemy ORM
    - SQLite Database
    - Python Threading

## Project Structure 

    ├── venv              # Python Virtual Environment
    ├── main.py           # Main script: models, validations, threading
    ├── users.db          # SQLite DB for users (auto-created)
    ├── products.db       # SQLite DB for products (auto-created)
    ├── orders.db         # SQLite DB for orders (auto-created)
    ├── requirements.txt  # Project Dependencies
    └── README.md         # Project documentation

## Validation Rules

### Users
    
    - 'name' must not be empty
    - 'email' should contain '@'

### Products
 
    - 'price' should not be negative

### Orders
 
    - 'user_id' and 'product_id' should be between 1 to 10
    - 'quantity' should not be negative

## Run the Project

### Activate Virtual Environment

    ```bash
    venv/Scripts/activate

### Install Dependencies

   ```bash
   pip install -r requirement.txt


### Execute Command

    ```bash
    python main.py 


