from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.utils.crud import (
    create_task,
    get_task_by_id,
    get_tasks,
    count_tasks,
    update_task,
    delete_task
)
from app.schemas import TaskCreate, TaskUpdate, TaskListResponse


async def create_task_service(db: AsyncSession, task_data: TaskCreate):

    new_task = await create_task(db, task_data)


    return new_task


async def get_task_by_id_service(db: AsyncSession, task_id: int):

    tasks = await get_tasks(db, page, limit, status)

    if not tasks:
        raise HTTPException(status_code=404, detail="Task not found")

    return tasks


async def get_tasks_service(
    db: AsyncSession,
    page: int,
    limit: int,
    status: str | None = None
):

    tasks = await get_tasks(db, page, limit, status)


    total = await count_tasks(db, status)


    return TaskListResponse(
        total=total,
        page=page,
        limit=limit,
        tasks=tasks
    )


async def update_task_service(
    db: AsyncSession,
    task_id: int,
    update_data: TaskUpdate
):

    task = await get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task = await get_task_by_id(db, task_id)

    return updated_task


async def delete_task_service(db: AsyncSession, task_id: int):

    task = await crud.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    await delete_task(db, task)

    return {"message": "Task deleted successfully"}