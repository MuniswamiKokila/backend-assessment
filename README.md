# Backend Developer Assessment

## Overview
This project demonstrates a simple end-to-end data pipeline using:

- Flask → Mock customer data provider
- FastAPI → Data ingestion and API service
- PostgreSQL → Database for storing customer data
- Docker Compose → Container orchestration

### Data Flow
Flask (Mock API) → FastAPI (Ingestion) → PostgreSQL (Storage)

---

## Prerequisites

Make sure the following are installed:

- Docker Desktop (with Docker Compose)
- Git (optional)

---

## Project Structure


backend-assessment/
├── docker-compose.yml
├── README.md
├── mock-server/
│ ├── app.py
│ ├── Dockerfile
│ ├── requirements.txt
│ └── data/
│ └── customers.json
│
└── pipeline-service/
├── main.py
├── database.py
├── Dockerfile
├── requirements.txt
├── models/
│ └── customer.py
└── services/
└── ingestion.py


---

## How to Run the Project

### Start all services

Open terminal in project root and run:

docker-compose up --build

This will start:

Flask → http://localhost:5000
FastAPI → http://localhost:8000
PostgreSQL → running internally


### For Stopping the services
Press:
CTRL + C
Then run:
docker-compose down


### API Testing Guide:

1. Test Flask APIs
Get customers (pagination)
http://localhost:5000/api/customers?page=1&limit=5
Get single customer
http://localhost:5000/api/customers/C001
Health check
http://localhost:5000/api/health
2. FastAPI Swagger UI
Open:
http://localhost:8000/docs
This provides an interactive UI to test APIs.
3. Ingest Data into Database
Option 1: Swagger UI
Open /docs
Select POST /api/ingest
Click Try it out → Execute

Expected Response:
{
  "status": "success",
  "records_processed": 20
}
4. Fetch Data from Database
Get customers
http://localhost:8000/api/customers?page=1&limit=5
Get single customer
http://localhost:8000/api/customers/C001