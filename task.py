from pydantic import BaseModel, Field, field_validator


class Category(BaseModel):
    name: str = Field(..., min_length=1, description="Название категории")
    color: str = Field(..., min_length=1, description="Цвет категории")


class Task(BaseModel):
    title: str = Field(..., description="Название задачи, минимум 3 символа")
    description: str = Field(..., description="Описание задачи")
    is_completed: bool = False
    category: Category
    # Служебное поле хранится внутри API, но не попадает в TaskOut.
    internal_note: str | None = None

    @field_validator("title")
    @classmethod
    def title_must_have_at_least_three_characters(cls, value: str) -> str:
        if len(value.strip()) < 3:
            raise ValueError("Название задачи должно содержать не менее 3 символов")
        return value.strip()


class TaskCreate(BaseModel):
    title: str = Field(..., description="Название задачи, минимум 3 символа")
    description: str
    is_completed: bool = False
    category: Category
    internal_note: str | None = None

    @field_validator("title")
    @classmethod
    def title_must_have_at_least_three_characters(cls, value: str) -> str:
        if len(value.strip()) < 3:
            raise ValueError("Название задачи должно содержать не менее 3 символов")
        return value.strip()


class TaskOut(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool
    category: Category
