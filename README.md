
# FastAPI Task Manager API

A RESTful Task Management API built using FastAPI, Python, SQLite, SQLAlchemy, and Docker. This project demonstrates backend development, CRUD operations, data validation, automated testing, and containerization.

## Features

- Create, retrieve, update, and delete tasks.
- Retrieve individual tasks using task IDs.
- Filter tasks by completion status and priority.
- Input validation using Pydantic.
- SQLite database integration using SQLAlchemy ORM.
- HTTP exception handling.
- Interactive API documentation using Swagger UI.
- Automated API testing using Pytest.
- Docker containerization and persistent database storage.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| Pydantic | Data validation |
| SQLAlchemy | ORM and database operations |
| SQLite | Database |
| Pytest | Automated testing |
| Docker | Containerization |
| Docker Compose | Container management |

## Project Structure

```text
FastAPI_Task_Manager_API/
│
├── app/
│   ├── database/
│   │   └── database.py
│   ├── models/
│   │   └── task.py
│   ├── routers/
│   │   └── tasks.py
│   ├── schemas/
│   │   └── task.py
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── conftest.py
│   └── test_tasks.py
│
├── data/
├── screenshots/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nausheenali02/FastAPI_Task_Manager_API.git

cd FastAPI_Task_Manager_API
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome endpoint |
| GET | /health | Health check |
| POST | /tasks/ | Create a task |
| GET | /tasks/ | Retrieve all tasks |
| GET | /tasks/{task_id} | Retrieve a task |
| PATCH | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

### Task JSON Example

```json
{
  "title": "Complete FastAPI Project",
  "description": "Build a Task Manager REST API",
  "priority": "High"
}
```

### Filtering Examples

Retrieve completed tasks:

```text
/tasks/?completed=true
```

Retrieve high-priority tasks:

```text
/tasks/?priority=High
```

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

Test coverage includes:

- Task creation
- Retrieving all tasks
- Retrieving a task by ID
- Updating tasks
- Deleting tasks
- Invalid title validation
- Invalid priority validation
- Handling non-existent tasks

**Test Results: 8 Passed**

## Docker Deployment

Build and start the application:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

The SQLite database is stored in a Docker named volume to preserve data across container restarts.

## Database Schema

The Task entity contains:

| Field | Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | String | Task title |
| description | String | Task description |
| priority | String | Low, Medium, High |
| completed | Boolean | Completion status |
| created_at | DateTime | Creation timestamp |

## Screenshots

### Swagger API Documentation
![Swagger UI](screenshots/swagger_ui.png)

### CRUD Operations
![CRUD Operations](screenshots/crud_operation.png)

### Docker Deployment
![Docker](screenshots/docker.png)

## Learning Outcomes

- Developed RESTful APIs using FastAPI.
- Implemented CRUD operations using SQLAlchemy.
- Applied request validation using Pydantic.
- Implemented HTTP error handling.
- Created automated tests using Pytest.
- Containerized the application using Docker.
- Configured persistent SQLite storage using Docker volumes.

## Author

**Nausheen Ali**

GitHub: https://github.com/nausheenali02
