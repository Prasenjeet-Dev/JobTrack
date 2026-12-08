
# JobTrack — Job Application Tracker

A backend project built with Python, FastAPI, Pydantic and MySQL.

## Features Implemented
- GET endpoint for checking the API
- POST endpoint for submitting job applications
- GET endpoint for viewing applications
- Pydantic request validation
- Python-to-MySQL connectivity using PyMySQL
- SQL queries for retrieving database records

## Technology Stack
- Python
- FastAPI
- MySQL
- PyMySQL
- Pydantic
- Git

## Current Development Status
Work in progress.

The FastAPI endpoints currently use in-memory storage.
MySQL connectivity has been tested separately.

## Running the Project

1. Create a Python virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Start the API:

   python -m uvicorn main:app --reload

4. Open:

   http://127.0.0.1:8000/docs

## Upcoming Features
- MySQL integration with FastAPI endpoints
- Update and delete operations
- Authentication
- Automated testing
- Deployment
