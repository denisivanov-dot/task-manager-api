from fastapi import APIRouter, HTTPException, status

from models.task import Task, TaskCreate, TaskOut

router = APIRouter(prefix="/tasks", tags=["tasks"])

_tasks: dict[int, Task] = {
    1: Task(
        title="Подготовить отчёт",
        description="Квартальный отчёт по проекту",
        is_completed=False,
        category={"name": "Работа", "color": "blue"},
        internal_note="Демонстрационная служебная заметка",
    )
}
_next_id = 2


@router.get("", response_model=list[TaskOut], summary="Получить список задач")
def list_tasks() -> list[TaskOut]:
    return [TaskOut(id=task_id, **task.model_dump()) for task_id, task in _tasks.items()]


@router.post(
    "",
    response_model=TaskOut,
    status_code=status.HTTP_201_CREATED,
    summary="Создать задачу",
)
def create_task(task_data: TaskCreate) -> TaskOut:
    global _next_id
    task = Task(**task_data.model_dump())
    task_id = _next_id
    _tasks[task_id] = task
    _next_id += 1
    return TaskOut(id=task_id, **task.model_dump())


@router.get(
    "/{task_id}",
    response_model=TaskOut,
    summary="Получить задачу по ID",
)
def get_task(task_id: int) -> TaskOut:
    task = _tasks.get(task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Задача с ID {task_id} не найдена",
        )
    return TaskOut(id=task_id, **task.model_dump())
