from faker import Faker
import random
from datetime import datetime, timedelta
from database import get_engine
from sqlalchemy import text

fake = Faker()
engine = get_engine()

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

def generate_customers(n=200):
    customers = []
    for i in range(1, n + 1):
        customers.append({
            "customer_id": i,
            "name": fake.name(),
            "email": fake.email(),
            "country": fake.country_code(),
            "created_at": random_date(datetime(2023, 1, 1), datetime(2024, 1, 1))
        })
    return customers

def generate_orders(customers, n=2000):
    orders = []
    products = ["Basic Plan", "Pro Plan", "Enterprise Plan"]
    prices = {"Basic Plan": 29, "Pro Plan": 79, "Enterprise Plan": 199}

    for i in range(1, n + 1):
        customer = random.choice(customers)
        product = random.choice(products)
        orders.append({
            "order_id": i,
            "customer_id": customer["customer_id"],
            "product": product,
            "amount": prices[product],
            "status": random.choices(["completed", "refunded", "pending"], weights=[85, 10, 5])[0],
            "created_at": random_date(datetime(2023, 1, 1), datetime(2025, 1, 1))
        })
    return orders

def seed_database():
    customers = generate_customers()
    orders = generate_orders(customers)

    with engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS orders"))
        conn.execute(text("DROP TABLE IF EXISTS customers"))

        conn.execute(text("""
            CREATE TABLE customers (
                customer_id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT,
                country TEXT,
                created_at DATE
            )
        """))

        conn.execute(text("""
            CREATE TABLE orders (
                order_id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product TEXT,
                amount REAL,
                status TEXT,
                created_at DATE,
                FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
            )
        """))

        conn.execute(text("INSERT INTO customers VALUES (:customer_id, :name, :email, :country, :created_at)"), customers)
        conn.execute(text("INSERT INTO orders VALUES (:order_id, :customer_id, :product, :amount, :status, :created_at)"), orders)

    print("Database seeded successfully.")

if __name__ == "__main__":
    seed_database()