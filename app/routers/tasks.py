from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.database import get_db
from app.schemas import TaskCreate, TaskUpdate, TaskResponse, TaskListResponse
from app.services import (
    create_task_service,
    get_tasks_service,
    get_task_by_id_service,
    update_task_service,
    delete_task_service
)

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskResponse)
async def create_task(
    task: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_task_service(db, task)


@router.get("", response_model=TaskListResponse)
async def get_tasks(
    page: int = 1,
    limit: int = 10,
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    return await get_tasks_service(db, page, limit, status)


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await get_task_by_id_service(db, task_id)


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await update_task_service(db, task_id, task_update)


@router.delete("/{task_id}")
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await delete_task_service(db, task_id)