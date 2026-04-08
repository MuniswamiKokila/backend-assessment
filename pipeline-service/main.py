from fastapi import FastAPI
from database import SessionLocal, Base, engine
from models.customer import Customer
from services.ingestion import fetch_all
import time

app = FastAPI()

# Wait for PostgreSQL to be ready
time.sleep(10)

# Create DB tables
Base.metadata.create_all(bind=engine)

# Ingest API - fetch from Flask and store in DB
@app.post("/api/ingest")
def ingest():
    db = SessionLocal()

    # Fetch data from mock server
    data = fetch_all()

    # Insert or update (upsert)
    for c in data:
        db.merge(Customer(**c))

    db.commit()
    db.close()

    return {"status": "success", "records_processed": len(data)}

# Get customers with pagination
@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    offset = (page - 1) * limit
    return db.query(Customer).offset(offset).limit(limit).all()

# Get single customer
@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()
    customer = db.query(Customer).filter_by(customer_id=customer_id).first()
    if not customer:
        return {"error": "Not found"}
    return customer