"""Simple session manager."""
import json
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

from config.settings import settings
from utils.helpers import generate_session_id


class SessionManager:
    """Simple session manager."""
    
    def __init__(self):
        self.storage_path = Path(settings.session_storage_path)
        self.storage_path.mkdir(exist_ok=True)
    
    def create_session(self) -> str:
        """Create new session and return ID."""
        return generate_session_id()
    
    def save_message(self, session_id: str, message: Dict[str, Any]) -> None:
        """Save message to session."""
        session_file = self.storage_path / f"{session_id}.json"
        
        # Load existing messages or create new list
        messages = []
        if session_file.exists():
            try:
                with open(session_file, 'r') as f:
                    data = json.load(f)
                    messages = data.get('messages', [])
            except Exception:
                pass  # Start fresh if file is corrupted
        
        # Add new message
        messages.append(message)
        
        # Save back to file
        session_data = {
            'session_id': session_id,
            'messages': messages,
            'updated_at': datetime.now().isoformat()
        }
        
        try:
            with open(session_file, 'w') as f:
                json.dump(session_data, f, indent=2)
        except Exception as e:
            print(f"Failed to save session: {e}")  # Simple error handling
