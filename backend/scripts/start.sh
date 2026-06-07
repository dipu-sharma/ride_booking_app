#!/bin/bash

# Wait for database to be ready
echo "Waiting for database..."
# Simple sleep for now, could use pg_isready if available in container
sleep 5

# Create tables
echo "Initializing database..."
export PYTHONPATH=$PYTHONPATH:.
python src/scripts/init_db.py

# Start application
echo "Starting FastAPI..."
exec uvicorn main:app --host 0.0.0.0 --port 8000 --reload
