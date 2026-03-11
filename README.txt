Task Management API
===================

Overview
--------
This project implements a Task Management REST API using FastAPI.
The API supports full CRUD operations, pagination, filtering, and rate limiting.

The application follows a modular architecture separating routers,
services, database logic, and utilities for better maintainability.


Tech Stack
----------
- Python
- FastAPI
- SQLAlchemy (Async)
- SQLite
- Uvicorn


Project Structure
-----------------

app/
 ├── main.py                -> FastAPI application entry point
 ├── database.py            -> Database connection and session
 ├── models.py              -> SQLAlchemy models
 ├── schemas.py             -> Pydantic schemas
 ├── services.py            -> Business logic layer
 ├── crud.py                -> Database query layer
 ├── routers/
 │    └── tasks.py          -> API endpoints
 ├── middleware/
 │    └── rate_limit.py     -> Rate limiting middleware
 └── utils/
      └── logger.py         -> Logging utility


Features
--------
1. Create Task
2. Get Task by ID
3. Get All Tasks
4. Update Task
5. Delete Task
6. Pagination support
7. Status-based filtering
8. Rate limiting (5 requests per minute)
9. Async database operations
10. Swagger API documentation


API Endpoints
-------------

POST /tasks
Create a new task.

GET /tasks
Retrieve all tasks with pagination and optional status filtering.

GET /tasks/{task_id}
Retrieve a task by ID.

PUT /tasks/{task_id}
Update an existing task.

DELETE /tasks/{task_id}
Delete a task.


Pagination
----------

GET /tasks?page=1&limit=10


Filtering
---------

GET /tasks?status=pending


Rate Limiting
-------------

GET endpoints are limited to 5 requests per minute per IP address.


Run the Application
-------------------

Install dependencies:

pip install -r requirements.txt


Start the server:

uvicorn app.main:app --reload


Open API documentation:

http://127.0.0.1:8000/docs


Testing
-------

API endpoints can be tested using:

- Swagger UI
- Postman
- Curl


Author
------

Swaraj Purarkar