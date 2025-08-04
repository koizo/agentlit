"""
Input validation utilities for the Streamlit N8N Chat application.
"""
import re
from typing import Optional, Tuple
from urllib.parse import urlparse


def validate_message_content(content: str, max_length: int = 4000) -> Tuple[bool, Optional[str]]:
    """
    Validate message content.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not content or not content.strip():
        return False, "Message cannot be empty"
    
    if len(content) > max_length:
        return False, f"Message too long. Maximum {max_length} characters allowed"
    
    # Check for potentially harmful content
    suspicious_patterns = [
        r'<script[^>]*>.*?</script>',  # Script tags
        r'javascript:',  # JavaScript URLs
        r'on\w+\s*=',  # Event handlers
    ]
    
    for pattern in suspicious_patterns:
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            return False, "Message contains potentially harmful content"
    
    return True, None


def validate_url(url: str) -> Tuple[bool, Optional[str]]:
    """
    Validate URL format.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not url:
        return False, "URL cannot be empty"
    
    try:
        result = urlparse(url)
        if not all([result.scheme, result.netloc]):
            return False, "Invalid URL format"
        
        if result.scheme not in ['http', 'https']:
            return False, "URL must use HTTP or HTTPS protocol"
        
        return True, None
    except Exception as e:
        return False, f"Invalid URL: {str(e)}"


def validate_session_id(session_id: str) -> Tuple[bool, Optional[str]]:
    """
    Validate session ID format.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not session_id:
        return False, "Session ID cannot be empty"
    
    # Check if it's a valid UUID format
    uuid_pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
    if not re.match(uuid_pattern, session_id, re.IGNORECASE):
        return False, "Invalid session ID format"
    
    return True, None


def validate_api_key(api_key: str) -> Tuple[bool, Optional[str]]:
    """
    Validate API key format.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not api_key:
        return False, "API key cannot be empty"
    
    if len(api_key) < 10:
        return False, "API key too short"
    
    # Check for basic format (alphanumeric and common special characters)
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', api_key):
        return False, "API key contains invalid characters"
    
    return True, None


def validate_metadata(metadata: dict) -> Tuple[bool, Optional[str]]:
    """
    Validate metadata dictionary.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not isinstance(metadata, dict):
        return False, "Metadata must be a dictionary"
    
    # Check for reasonable size
    if len(str(metadata)) > 10000:  # 10KB limit
        return False, "Metadata too large"
    
    # Check for valid keys (no special characters that could cause issues)
    for key in metadata.keys():
        if not isinstance(key, str):
            return False, "Metadata keys must be strings"
        
        if not re.match(r'^[a-zA-Z0-9_\-\.]+$', key):
            return False, f"Invalid metadata key: {key}"
    
    return True, None


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename for safe storage.
    """
    # Remove or replace invalid characters
    sanitized = re.sub(r'[<>:"/\\|?*]', '_', filename)
    
    # Remove leading/trailing dots and spaces
    sanitized = sanitized.strip('. ')
    
    # Ensure it's not empty
    if not sanitized:
        sanitized = "unnamed_file"
    
    # Limit length
    if len(sanitized) > 255:
        name, ext = sanitized.rsplit('.', 1) if '.' in sanitized else (sanitized, '')
        max_name_length = 255 - len(ext) - 1 if ext else 255
        sanitized = name[:max_name_length] + ('.' + ext if ext else '')
    
    return sanitized


def validate_port(port: int) -> Tuple[bool, Optional[str]]:
    """
    Validate port number.
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not isinstance(port, int):
        return False, "Port must be an integer"
    
    if port < 1 or port > 65535:
        return False, "Port must be between 1 and 65535"
    
    # Check for commonly restricted ports
    restricted_ports = [22, 23, 25, 53, 80, 110, 143, 443, 993, 995]
    if port in restricted_ports:
        return False, f"Port {port} is commonly restricted"
    
    return True, None
