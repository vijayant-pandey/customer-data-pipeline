from fastapi import FastAPI
from database import engine
from models.customer import Customer
from services.ingestion import fetch_all_customers, upsert_customers
from fastapi import Query
from database import SessionLocal
from models.customer import Customer
from fastapi import HTTPException


app = FastAPI()

@app.on_event("startup")
def on_startup():
    try:
        Customer.metadata.create_all(bind=engine)
    except Exception:
        print("Database not available yet, skipping table creation")


@app.post("/api/ingest")
def ingest():
    customers = fetch_all_customers()
    processed = upsert_customers(customers)

    return {
        "status": "success",
        "records_processed": processed
    }


@app.get("/api/customers")
def get_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1)
):
    db = SessionLocal()
    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()
    total = db.query(Customer).count()

    db.close()

    return {
        "data": customers,
        "total": total,
        "page": page,
        "limit": limit
    }


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()
    db.close()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer
