"""Simple configuration settings."""
from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    """Application settings."""
    
    # N8N Configuration
    n8n_base_url: str = "http://localhost:5678"
    n8n_api_key: str = ""
    n8n_webhook_url: str = "http://localhost:5678/webhook/chat-agent"
    
    # Chat Configuration
    max_message_length: int = 4000
    session_storage_path: str = "./sessions"
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
        "extra": "ignore"  # Ignore extra fields from .env
    }
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Ensure session storage exists
        Path(self.session_storage_path).mkdir(exist_ok=True)


settings = Settings()
