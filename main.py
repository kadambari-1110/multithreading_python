from sqlalchemy import create_engine, Integer, String, Float, Column
from sqlalchemy.orm import sessionmaker, declarative_base
from threading import Thread
import os

users = create_engine('sqlite:///users.db')
orders = create_engine('sqlite:///orders.db')
products = create_engine('sqlite:///products.db')

Base = declarative_base()

class User(Base):
    __tablename__="User"
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(50))

class Product(Base):
    __tablename__ = "Product"
    id = Column(Integer, primary_key = True)
    name = Column(String(50))
    price = Column(Float)

class Order(Base):
    __tablename__ = "Order"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer)

def reset_db():
    for db_file in ["users.db", "products.db", "orders.db"]:
        if os.path.exists(db_file):
            os.remove(db_file)
            
reset_db()

Base.metadata.create_all(users)
Base.metadata.create_all(products)
Base.metadata.create_all(orders)

user_session = sessionmaker(bind = users)
product_session = sessionmaker(bind = products)
order_session = sessionmaker(bind = orders)


users_data = [
    (1,"Alice","alice@example.com"),
    (2, "Bob", "bob@example.com"),
    (3,"charlie", "charlie@example.com"),
    (4, "David", "david@example.com"),
    (5, "Eve", "eve@example.com"),
    (6, "frank", "frank@example.com"),
    (7, "Grace", "grace@example.com"),
    (8, "Alice", "alice@example.com"),
    (9, "Henry", "henry@example.com"),
    (10, "","jane@example.com")
]

product_data = [
    (1,"Laptop",1000.00),
    (2,"Smartphones",700.00),
    (3,"Headphones",150.00),
    (4,"Monitor",300.00),
    (5,"Keyboard",50.00),
    (6,"Mouse",30.00),
    (7,"Laptop",1000.00),
    (8,"Smartwatch",250.00),
    (9,"Gaming Chair",500.00),
    (10,"Earbuds",-50.00)
]

order_data = [
    (1,1,1,2),
    (2,2,2,1),
    (3,3,3,5),
    (4,4,4,1),
    (5,5,5,3),
    (6,6,6,4),
    (7,7,7,2),
    (8,8,8,0),
    (9,9,1,-1),
    (10,10,11,2)
]


def insert_user(data):
    db = user_session()
    id, name, email = data
    if not name or "@" not in email:
        print(f"{list(data)} could not be inserted in User! Invalid name or email!")
        db.close()
        return
    db.add(User(id=id,name=name, email=email))
    db.commit()
    db.close()
    print(f"{list(data)} inserted in User")

def insert_product(data):
    db = product_session()
    id, name, price = data
    if price < 0:
        print(f"{list(data)} could not be inserted in Product! Invalid Price!")
        db.close()
        return
    db.add(Product(id = id, name = name, price = price))
    db.commit()
    db.close()
    print(f"{list(data)} inserted in Product")

def insert_order(data):
    db = order_session()
    id , user_id , product_id, quantity = data
    if quantity < 1 or product_id < 1 or product_id > 10 or user_id < 1 or user_id > 10:
        print(f"{list(data)} could not be inserted in Order! Invalid quantity or User ID or Product ID")
        db.close()
        return
    db.add(Order(id = id, user_id = user_id, product_id = product_id, quantity = quantity))
    db.commit()
    db.close()
    print(f"{list(data)} inserted in Order") 


def insert():
    thread_list = []

    for i in users_data:
        thread_list.append(Thread(target=insert_user,args=(i,))) 
    for i in product_data:
        thread_list.append(Thread(target=insert_product, args=(i,)))
    for i in order_data:
        thread_list.append(Thread(target=insert_order,args=(i,)))

    for i in thread_list:
        i.start()
    for i in thread_list:
        i.join()


insert()