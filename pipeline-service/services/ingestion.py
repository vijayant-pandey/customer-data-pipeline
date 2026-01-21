import requests
from database import SessionLocal
from models.customer import Customer
from datetime import datetime, date

FLASK_API_URL = "http://mock-server:5000/api/customers"

def fetch_all_customers():
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = requests.get(
            FLASK_API_URL,
            params={"page": page, "limit": limit}
        )
        data = response.json()
        all_customers.extend(data["data"])

        if len(data["data"]) < limit:
            break

        page += 1

    return all_customers

def normalize_customer(c):
    if c.get("date_of_birth"):
        c["date_of_birth"] = date.fromisoformat(c["date_of_birth"])

    if c.get("created_at"):
        c["created_at"] = datetime.fromisoformat(c["created_at"])

    return c



def upsert_customers(customers):
    db = SessionLocal()
    count = 0

    for c in customers:
        c = normalize_customer(c)
        existing = db.query(Customer).filter(
            Customer.customer_id == c["customer_id"]
        ).first()

        if existing:
            for key, value in c.items():
                setattr(existing, key, value)
        else:
            db.add(Customer(**c))

        count += 1

    db.commit()
    db.close()
    return count
