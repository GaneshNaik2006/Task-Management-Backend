# Task Management Backend

A RESTful backend application for managing users and tasks, built using FastAPI, SQLAlchemy, PostgreSQL, and Alembic.

The application supports user registration, JWT authentication, task management, password hashing, and background email notifications.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- JWT Authentication
- Pydantic
- FastAPI Mail

## Features

- User registration and login
- JWT-based authentication
- Secure password hashing
- Create, read, update, and delete tasks
- User-specific task storage
- Registration email notifications
- Database migrations using Alembic
- Interactive Swagger API documentation

## Project Structure

```text
Task-Management-Backend/
│
├── main.py
├── alembic.ini
├── requirements.txt
├── .gitignore
├── .env
│
├── migrations/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│
└── src/
    ├── task/
    │   ├── controller.py
    │   ├── dtos.py
    │   ├── models.py
    │   └── router.py
    │
    ├── users/
    │   ├── controller.py
    │   ├── dtos.py
    │   ├── models.py
    │   └── router.py
    │
    └── utils/
        ├── db.py
        ├── settings.py
        ├── helper.py
        ├── constant.py
        └── mail.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Task-Management-Backend.git
cd Task-Management-Backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

For Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root directory.

```env
DB_CONNECTION=postgresql://username:password@host:5432/database
SECRET_KEY=your_secret_key
ALGORITHM=HS256
EXP_TIME=30
```

Replace the database credentials with your PostgreSQL or Supabase credentials.

### 6. Apply database migrations

```bash
alembic upgrade head
```

### 7. Run the application

```bash
fastapi dev main.py
```

The server will start at:

http://127.0.0.1:8000

## API Documentation

FastAPI provides interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

### User APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/user/register` | Register a new user |
| POST | `/user/login` | Login and generate JWT token |
| GET | `/user/is_auth` | Verify authentication |

### Task APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/task/create_task` | Create a task |
| GET | `/task/get_tasks` | Get all user tasks |
| GET | `/task/one_task/{task_id}` | Get a single task |
| PUT | `/task/update_task/{task_id}` | Update a task |
| DELETE | `/task/delete_task/{task_id}` | Delete a task |

## Authentication

The application uses JWT tokens for authentication.

1. Register a new user.
2. Login using username and password.
3. Receive the JWT token.
4. Include the token in the Authorization header.

```http
Authorization: Bearer <your_token>
```

## Example Request Bodies

### User Registration

```json
{
    "name": "Ganesh",
    "username": "ganesh",
    "password": "your_password",
    "email": "ganesh@example.com"
}
```

### User Login

```json
{
    "username": "ganesh",
    "password": "your_password"
}
```

### Create Task

```json
{
    "title": "Complete Assignment",
    "description": "Complete the database assignment",
    "is_completed": false
}
```

## Database Models

### User Table

| Column | Data Type |
|--------|-----------|
| id | Integer |
| name | String |
| username | String |
| hashed_password | String |
| email | String |

### Task Table

| Column | Data Type |
|--------|-----------|
| id | Integer |
| title | String |
| description | String |
| is_completed | Boolean |
| user_id | Integer (Foreign Key) |

### Database Relationship

One user can have multiple tasks.

```text
User (1) ────────── (Many) Tasks
```

## Alembic Migration Commands

### Create a new migration

```bash
alembic revision --autogenerate -m "Your migration message"
```

### Apply migrations

```bash
alembic upgrade head
```

### Check current migration

```bash
alembic current
```

### View migration history

```bash
alembic history
```

### Rollback the last migration

```bash
alembic downgrade -1
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| DB_CONNECTION | PostgreSQL connection URL |
| SECRET_KEY | Secret key for JWT |
| ALGORITHM | JWT signing algorithm |
| EXP_TIME | Token expiration time in minutes |

Never commit your `.env` file or private credentials to GitHub.

## Future Improvements

- Task priority and deadlines
- Task categories
- Pagination and filtering
- Email verification
- Password reset
- Automated testing
- Docker support

