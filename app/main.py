from fastapi import FastAPI
from app.database.database import engine, Base
from app.models.task import Task
from app.routers.tasks import router as task_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title="Task Manager API",
    description="A REST API for managing tasks using FastAPI and SQLite.",
    version="1.0.0"
)

# Register task routes
app.include_router(task_router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Task Manager API",
        "status": "Running",
        "documentation": "/docs"
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "database": "SQLite"
    }