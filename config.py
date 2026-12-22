import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Настройки приложения, загружаемые из переменных окружения."""

    def __init__(self) -> None:
        self.frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")


settings = Settings()
