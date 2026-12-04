# FastAPI CRUD Application

## Overview

A simple CRUD application built using FastAPI, SQLAlchemy and MySQL as part of my backend development learning journey.

The primary objective of this project is to understand REST API development, database integration, data validation and frontend-backend communication.

## Features

- Create, Read, Update and Delete (CRUD) operations
- RESTful API development using FastAPI
- MySQL database integration
- SQLAlchemy ORM for database operations
- Pydantic for data validation
- Environment variables for database configuration
- Interactive API documentation using Swagger UI
- CORS configuration for frontend integration

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| MySQL | Database |
| SQLAlchemy | ORM |
| Pydantic | Data validation |
| PyMySQL | Database driver |
| Uvicorn | ASGI server |
| Python-dotenv | Environment configuration |

## Project Structure

```text
FastAPI/
├── frontend/
├── database.py
├── database_model.py
├── main.py
├── model.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/products` | Retrieve all records |
| GET | `/pro/{id}` | Retrieve a record by ID |
| POST | `/products` | Create a new record |
| PUT | `/products` | Update an existing record |
| DELETE | `/products` | Delete a record |

PUT and DELETE operations use `product_id` as a query parameter.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

Navigate to the cloned project folder.

### 2. Create a virtual environment

```bash
python -m venv myenv
```

### 3. Activate the virtual environment

```powershell
.\myenv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create the MySQL database

```sql
CREATE DATABASE IF NOT EXISTS product;
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/product
```

Replace the username and password with your MySQL credentials. URL-encode special characters in the password when necessary.

### 7. Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, access the following URLs:

- **Backend:** http://127.0.0.1:8000
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Learning Outcomes

Through this project, I gained practical knowledge of:

- Backend development using FastAPI
- REST APIs and HTTP methods
- CRUD operations
- Database connectivity and session management
- SQLAlchemy ORM
- Pydantic models and data validation
- Dependency injection
- CORS middleware
- Environment variable management
- API testing using Swagger UI
- Backend project organization

## Future Improvements

- User authentication and authorization
- Improved error handling
- Search and filtering
- Pagination
- Automated API testing
- Cloud deployment

## Project Status

Completed — Beginner Learning Project.

This project was developed for educational purposes to strengthen my understanding of FastAPI and backend development.