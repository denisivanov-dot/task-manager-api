from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from routers.tasks import router as tasks_router

app = FastAPI(
    title="Менеджер задач API",
    description="REST API для управления задачами и интеграции с React-клиентом.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks_router)


@app.get("/", tags=["health"])
def read_root() -> dict[str, str]:
    return {"message": "Task Manager API is running"}
