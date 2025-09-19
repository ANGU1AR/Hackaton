from sqlalchemy.orm import Session
from database import SessionLocal  # Убрал точку
import models  # Убрал точку
import schemas  # Убрал точку
import uuid
from datetime import datetime


def create_processing_task(db: Session, task_data: schemas.TaskCreate):
    # Простая заглушка для теста
    db_task = models.ProcessingTask(
        filename=task_data.filename,
        original_filename=task_data.original_filename,
        source_type=task_data.source_type,
        status="completed"  # Просто для теста
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.ProcessingTask).offset(skip).limit(limit).all()


def get_task(db: Session, task_id: int):
    return db.query(models.ProcessingTask).filter(models.ProcessingTask.id == task_id).first()