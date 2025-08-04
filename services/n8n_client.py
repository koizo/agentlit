"""Simple N8N client."""
import requests
import logging
from typing import Dict, Any
from datetime import datetime

from config.settings import settings


logger = logging.getLogger(__name__)


class N8NClient:
    """Simple N8N client."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'Streamlit-N8N-Chat'
        })
        
        if settings.n8n_api_key:
            self.session.headers['X-N8N-API-KEY'] = settings.n8n_api_key
    
    def test_connection(self) -> bool:
        """Test if N8N is reachable."""
        try:
            response = self.session.get(settings.n8n_base_url, timeout=5)
            return response.status_code in [200, 401, 403]
        except Exception as e:
            logger.error(f"Connection test failed: {e}")
            return False
    
    def send_message(self, message: str, session_id: str) -> str:
        """Send message to N8N and return response."""
        payload = {
            "chatInput": message,
            "sessionId": session_id,
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            response = self.session.post(settings.n8n_webhook_url, json=payload)
            response.raise_for_status()
            
            # Try to extract content from response
            if response.headers.get('content-type', '').startswith('application/json'):
                data = response.json()
                return self._extract_content(data)
            else:
                return response.text or "No response received"
                
        except Exception as e:
            logger.error(f"Failed to send message: {e}")
            raise Exception(f"Failed to communicate with N8N: {e}")
    
    def _extract_content(self, data: Dict[str, Any]) -> str:
        """Extract content from N8N response."""
        # Handle different response formats
        for key in ['output', 'content', 'message', 'text', 'response']:
            if key in data and data[key]:
                content = str(data[key]).strip()
                # Remove any extra quotes if present
                if content.startswith('"') and content.endswith('"'):
                    content = content[1:-1]
                return content
        
        # If it's a simple string response
        if isinstance(data, str):
            return data.strip()
            
        return "No response received"
