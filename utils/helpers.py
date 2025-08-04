"""Simple utility functions."""
import uuid
from datetime import datetime
from typing import Dict, Any


def generate_session_id() -> str:
    """Generate a unique session ID."""
    return str(uuid.uuid4())


def create_message(role: str, content: str, **kwargs) -> Dict[str, Any]:
    """Create a message dictionary."""
    return {
        "role": role,
        "content": content,
        "timestamp": datetime.now().isoformat(),
        **kwargs
    }


def sanitize_message(message: str, max_length: int = 4000) -> str:
    """Clean and truncate message."""
    cleaned = message.strip()
    return cleaned[:max_length] if len(cleaned) > max_length else cleaned
