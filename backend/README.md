# Backend - Ride Booking API

## Overview
FastAPI powered asynchronous backend for the Ride Booking application.

## Setup & Running
1. **With Docker (Recommended):**
   ```bash
   docker-compose up backend
   ```

2. **Manual Setup:**
   - Create a virtual environment: `python -m venv venv`
   - Activate: `source venv/bin/activate`
   - Install dependencies: `pip install -r requirements.txt`
   - Set environment variables in `.env`
   - Run: `uvicorn app.main:app --reload`

## Features
- **Asynchronous SQLAlchemy:** Using `asyncpg` for high-performance DB operations.
- **Kafka Integration:** `aiokafka` for real-time event streaming (ride requests, location updates).
- **JWT Auth:** Secure user authentication.
- **Pydantic V2:** Fast data validation and serialization.

## API Documentation
Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
