"""Configuration management for the Telegram bot."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # Telegram Bot Token
    telegram_bot_token: str

    # Webhook settings
    webhook_url: str = ""
    webhook_path: str = "/webhook"

    # Server settings
    host: str = "0.0.0.0"
    port: int = 8000

    # Download settings
    download_path: str = "./downloads"
    max_file_size_mb: int = 50

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
