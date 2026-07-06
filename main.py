from fastapi import FastAPI, HTTPException, Depends
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate, TaskPatch
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.task import Task
from datetime import datetime
from app.routers.tasks import router as task_router
from app.routers.auth import router as auth_router
from app.routers.chat import router as chat_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "https://veloratechnology.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router)
app.include_router(auth_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {"message": "Hello Raj, FastAPI is working!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

