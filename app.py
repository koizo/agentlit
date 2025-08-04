"""Simple Streamlit N8N Chat App."""
import logging
from components.chat_ui import ChatInterface

# Simple logging setup
logging.basicConfig(level=logging.INFO)


def main():
    """Run the chat application."""
    chat = ChatInterface()
    chat.render()


if __name__ == "__main__":
    main()
