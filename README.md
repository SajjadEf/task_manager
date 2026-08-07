# Task Manager API

A simple and secure RESTful API for managing tasks, built with FastAPI, SQLAlchemy, and JWT authentication.

## Features

- **User Authentication**: Register, login, and JWT-based authentication.
- **Task Management**: Create, read, update, and delete tasks.
- **User Roles**: Differentiate between regular users and admins.
- **Data Persistence**: SQLite database with SQLAlchemy ORM.
- **Interactive API Docs**: Auto-generated Swagger UI at `/docs`.

## Tech Stack

- **Python 3.12+**
- **FastAPI**
- **SQLAlchemy**
- **SQLite** (development) / PostgreSQL (production-ready)
- **JWT** for authentication
- **Uvicorn** as ASGI server

## Project Structure

```plaintext
task_manager/
├── main.py                 # Application entry point
├── database.py             # Database connection and session management
├── models.py               # SQLAlchemy models (User, Task)
├── schemas.py              # Pydantic schemas for data validation
├── auth.py                 # Authentication and authorization logic
├── routers/                # Route handlers
│   ├── tasks.py            # Task management endpoints
│   └── users.py            # User management endpoints (admin only)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/SajjadEf/task_manager.git
cd task_manager
```

### 2. Create and activate a virtual environment (recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables (optional)
Create a `.env` file in the root directory for sensitive data like `SECRET_KEY`.
Example:
```
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```



## Usage

### Running the server
```bash
uvicorn main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

### API Documentation
- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`



## API Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | `/auth/register` | Register a new user | Public |
| POST | `/auth/login` | Login and get JWT token | Public |
| GET | `/tasks/` | Get all tasks for the current user | User |
| POST | `/tasks/` | Create a new task | User |
| GET | `/tasks/{task_id}` | Get a single task | User |
| PUT | `/tasks/{task_id}` | Update a task | User |
| DELETE | `/tasks/{task_id}` | Delete a task | User |
| GET | `/users/` | Get all users | Admin |
| GET | `/users/{user_id}` | Get a specific user | Admin |
| PUT | `/users/{user_id}/toggle-active` | Activate/deactivate a user | Admin |




## Authentication

The API uses JWT (JSON Web Tokens) for authentication.

### How to Authenticate

1. **Register**: Send a `POST` request to `/auth/register` with `username`, `email`, and `password`.
2. **Login**: Send a `POST` request to `/auth/login` with `username` and `password` to receive an `access_token`.
3. **Authorize**: Include the token in the `Authorization` header for protected endpoints:


### Using Swagger UI

You can also use the **"Authorize"** button in the Swagger UI to set the token for testing.



## Sample Request

### Register a user
```json
POST /auth/register
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure_password"
}
```

### Create a task
```json
POST /tasks/
{
  "title": "Learn FastAPI",
  "description": "Complete the task manager project",
  "priority": "high"
}
```

## Roadmap

- [ ] Implement role-based access control (RBAC) for all endpoints
- [ ] Add pagination and filtering for task lists
- [ ] Write unit and integration tests with pytest
- [ ] Use PostgreSQL as the production database
- [ ] Deploy the application on a cloud platform (Render, Railway)

## Author

**Sajjad Eftekharzadeh** – [GitHub Profile](https://github.com/SajjadEf)