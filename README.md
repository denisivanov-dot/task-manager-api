# Менеджер задач API

Практическая работа по теме «Структура API-проекта, ориентированного на React-клиент».

## Запуск

Требуется Python 3.10 или новее.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

API будет доступно по адресу `http://127.0.0.1:8000`, Swagger UI — `http://127.0.0.1:8000/docs`.

В `.env` задаётся адрес React-клиента:

```env
FRONTEND_URL=http://localhost:3000
```

## Маршруты

| Метод | Путь | Назначение |
| --- | --- | --- |
| GET | `/tasks` | Список задач |
| POST | `/tasks` | Создание задачи |
| GET | `/tasks/{task_id}` | Получение задачи по ID |

Тело запроса для `POST /tasks`:

```json
{
  "title": "Новая задача",
  "description": "Описание задачи",
  "is_completed": false,
  "category": {"name": "Работа", "color": "blue"},
  "internal_note": "Служебное поле"
}
```

Ответы используют `TaskOut`; поле `internal_note` клиенту не возвращается. Данные хранятся в памяти и сбрасываются при перезапуске приложения.
