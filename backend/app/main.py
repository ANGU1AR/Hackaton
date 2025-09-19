import os
from pathlib import Path
from typing import List
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

# Создаем необходимые папки для Windows
Path("uploads").mkdir(exist_ok=True)
Path("processed").mkdir(exist_ok=True)

# АБСОЛЮТНЫЕ ИМПОРТЫ (убрал точки в начале)
from database import SessionLocal, engine, Base
import models
import schemas
import services

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Building Detection API",
    description="API для обнаружения зданий и определения координат",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
async def root():
    return {"message": "Building Detection API"}

@app.post("/upload/", response_model=schemas.TaskResponse)
async def upload_image(
    task_data: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    """Загрузка изображения для обработки"""
    try:
        task = services.create_processing_task(db, task_data)
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks/", response_model=List[schemas.TaskResponse])
async def get_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получение списка задач"""
    return services.get_tasks(db, skip=skip, limit=limit)

@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
async def get_task(task_id: int, db: Session = Depends(get_db)):
    """Получение задачи по ID"""
    task = services.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)