"""
Tests for N8N client functionality.
"""
import pytest
import json
from unittest.mock import Mock, patch
from services.n8n_client import N8NClient, N8NClientError


class TestN8NClient:
    """Test cases for N8NClient."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.client = N8NClient(
            base_url="http://localhost:5678",
            api_key="test-api-key"
        )
    
    def test_client_initialization(self):
        """Test client initialization."""
        assert self.client.base_url == "http://localhost:5678"
        assert self.client.api_key == "test-api-key"
        assert "X-N8N-API-KEY" in self.client.session.headers
    
    @patch('requests.Session.post')
    def test_send_chat_message_success(self, mock_post):
        """Test successful message sending."""
        # Mock response
        mock_response = Mock()
        mock_response.json.return_value = {"content": "Hello, how can I help?"}
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response
        
        # Test message sending
        result = self.client.send_chat_message(
            message="Hello",
            session_id="test-session-123",
            metadata={"user": "test"}
        )
        
        assert result["content"] == "Hello, how can I help?"
        mock_post.assert_called_once()
    
    @patch('requests.Session.post')
    def test_send_chat_message_invalid_input(self, mock_post):
        """Test message sending with invalid input."""
        # Test empty message
        with pytest.raises(N8NClientError, match="Invalid message"):
            self.client.send_chat_message("", "test-session-123")
        
        # Test invalid session ID
        with pytest.raises(N8NClientError, match="Invalid session ID"):
            self.client.send_chat_message("Hello", "invalid-session")
    
    @patch('requests.Session.post')
    def test_send_chat_message_network_error(self, mock_post):
        """Test message sending with network error."""
        mock_post.side_effect = Exception("Connection refused")
        
        with pytest.raises(N8NClientError):
            self.client.send_chat_message("Hello", "test-session-123")
    
    @patch('requests.Session.get')
    def test_test_connection_success(self, mock_get):
        """Test successful connection test."""
        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.client.test_connection()
        assert result is True
    
    @patch('requests.Session.get')
    def test_test_connection_failure(self, mock_get):
        """Test failed connection test."""
        mock_get.side_effect = Exception("Connection failed")
        
        result = self.client.test_connection()
        assert result is False
    
    def test_context_manager(self):
        """Test context manager functionality."""
        with N8NClient("http://localhost:5678") as client:
            assert client is not None
        # Session should be closed after context exit
