"""Simple chat interface."""
import streamlit as st
from typing import List, Dict, Any

from services.n8n_client import N8NClient
from components.session_manager import SessionManager
from utils.helpers import create_message, sanitize_message
from config.settings import settings


class ChatInterface:
    """Simple chat interface."""
    
    def __init__(self):
        self.n8n_client = N8NClient()
        self.session_manager = SessionManager()
        self._init_session_state()
    
    def _init_session_state(self):
        """Initialize session state."""
        if "messages" not in st.session_state:
            st.session_state.messages = []
        if "session_id" not in st.session_state:
            st.session_state.session_id = self.session_manager.create_session()
    
    def render(self):
        """Render the chat interface."""
        st.set_page_config(
            page_title="AI Chat",
            page_icon="🤖",
            layout="centered",
            initial_sidebar_state="collapsed"
        )
        
        self._add_custom_css()
        self._show_connection_status()
        self._show_messages()
        self._handle_input()
    
    def _add_custom_css(self):
        """Add minimal custom styling."""
        st.markdown("""
        <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        .connection-status {
            text-align: center;
            padding: 0.5rem;
            margin-bottom: 1rem;
            background-color: #e8f5e8;
            color: #2e7d32;
            border-radius: 0.5rem;
        }
        </style>
        """, unsafe_allow_html=True)
    
    def _show_connection_status(self):
        """Show connection status if connected."""
        if self.n8n_client.test_connection():
            st.markdown('<div class="connection-status">🟢 Connected to N8N</div>', 
                       unsafe_allow_html=True)
    
    def _show_messages(self):
        """Display all messages."""
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
    
    def _handle_input(self):
        """Handle user input."""
        if prompt := st.chat_input("Type your message..."):
            # Clean the input
            clean_prompt = sanitize_message(prompt, settings.max_message_length)
            if not clean_prompt:
                st.error("Please enter a valid message.")
                return
            
            # Add user message
            user_message = create_message("user", clean_prompt)
            st.session_state.messages.append(user_message)
            self.session_manager.save_message(st.session_state.session_id, user_message)
            
            # Show user message
            with st.chat_message("user"):
                st.write(clean_prompt)
            
            # Get and show AI response
            self._get_ai_response(clean_prompt)
    
    def _get_ai_response(self, message: str):
        """Get response from N8N."""
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response_content = self.n8n_client.send_message(
                        message, st.session_state.session_id
                    )
                    
                    st.write(response_content)
                    
                    # Save assistant message
                    assistant_message = create_message("assistant", response_content)
                    st.session_state.messages.append(assistant_message)
                    self.session_manager.save_message(
                        st.session_state.session_id, assistant_message
                    )
                    
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
