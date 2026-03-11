from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models import Task
from app.schemas import TaskCreate, TaskUpdate


async def create_task(db: AsyncSession, task_data: TaskCreate):

    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status
    )

    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)

    return new_task


async def get_task_by_id(db: AsyncSession, task_id: int):

    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )

    return result.scalar_one_or_none()


async def get_tasks(
    db: AsyncSession,
    page: int,
    limit: int,
    status: str | None = None
):

    query = select(Task)

    if status:
        query = query.where(Task.status == status)

    offset = (page - 1) * limit

    result = await db.execute(
        query.offset(offset).limit(limit)
    )

    return result.scalars().all()


async def count_tasks(
    db: AsyncSession,
    status: str | None = None
):

    query = select(func.count()).select_from(Task)

    if status:
        query = query.where(Task.status == status)

    result = await db.execute(query)

    return result.scalar()


async def update_task(
    db: AsyncSession,
    task: Task,
    update_data: TaskUpdate
):

    if update_data.title is not None:
        task.title = update_data.title

    if update_data.description is not None:
        task.description = update_data.description

    if update_data.status is not None:
        task.status = update_data.status

    await db.commit()
    await db.refresh(task)

    return task


async def delete_task(
    db: AsyncSession,
    task: Task
):

    await db.delete(task)
    await db.commit()