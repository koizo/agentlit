# Streamlit N8N Chat Assistant

A modern chat interface built with Streamlit that connects to N8N AI Agent workflows, enabling seamless interaction with your automation workflows through a conversational interface.

## 🚀 Features

- **Real-time Chat Interface**: Clean, responsive chat UI built with Streamlit
- **N8N Integration**: Direct communication with N8N Chat Trigger nodes
- **Session Management**: Persistent chat sessions with history
- **Export Functionality**: Export chat conversations to JSON
- **Error Handling**: Robust error handling with user-friendly messages
- **Debug Mode**: Detailed debugging information for troubleshooting
- **Docker Support**: Easy deployment with Docker and Docker Compose

## 📋 Prerequisites

- Python 3.11+
- N8N instance (local or cloud)
- N8N workflow with Chat Trigger node configured

## 🛠️ Installation

### Option 1: Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd streamlit-n8n-chat
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your N8N configuration
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

### Option 2: Docker Deployment

1. **Using Docker Compose (Recommended)**
   ```bash
   # Clone and configure
   git clone <repository-url>
   cd streamlit-n8n-chat
   cp .env.example .env
   # Edit .env with your configuration
   
   # Start services
   docker-compose up -d
   ```

2. **Using Docker only**
   ```bash
   # Build image
   docker build -t streamlit-n8n-chat .
   
   # Run container
   docker run -p 8501:8501 \
     -e N8N_BASE_URL=http://your-n8n-instance:5678 \
     -e N8N_API_KEY=your-api-key \
     -v ./sessions:/app/sessions \
     streamlit-n8n-chat
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# N8N Configuration
N8N_BASE_URL=http://localhost:5678
N8N_API_KEY=your-api-key-here
N8N_WEBHOOK_URL=http://localhost:5678/webhook/chat-agent

# Streamlit Configuration
STREAMLIT_PORT=8501
STREAMLIT_HOST=0.0.0.0

# Chat Configuration
SESSION_TIMEOUT=3600
MAX_MESSAGE_LENGTH=4000
ENABLE_STREAMING=true
ENABLE_DEBUG=false

# Storage Configuration
SESSION_STORAGE_PATH=./sessions
CHAT_HISTORY_LIMIT=100
```

### N8N Workflow Setup

1. **Create a new workflow in N8N**

2. **Add a Chat Trigger node**
   - Set the webhook path (e.g., `/webhook/chat-agent`)
   - Configure allowed origins to include your Streamlit app URL
   - Enable streaming responses if desired

3. **Add AI Agent nodes**
   - Add your preferred AI agent nodes (OpenAI, Anthropic, etc.)
   - Configure memory nodes for conversation context
   - Set up response formatting

4. **Configure response handling**
   - Ensure the workflow returns properly formatted responses
   - Test the webhook endpoint

5. **Activate the workflow**

### Example N8N Workflow Structure

```
Chat Trigger → AI Agent → Memory Node → Response Formatter
```

## 🎯 Usage

1. **Start the application**
   - Access the web interface at `http://localhost:8501`
   - The app will automatically test the N8N connection

2. **Chat Interface**
   - Type messages in the chat input
   - View conversation history
   - Messages are automatically saved to sessions

3. **Session Management**
   - Create new sessions
   - Load previous conversations
   - Export chat history
   - Clear current chat

4. **Settings**
   - Toggle debug mode
   - View connection status
   - Access configuration information

## 🔧 Troubleshooting

### Common Issues

1. **Connection Failed**
   - Verify N8N is running and accessible
   - Check the `N8N_BASE_URL` configuration
   - Ensure firewall/network settings allow connections

2. **Webhook Not Found (404)**
   - Verify the webhook path in your N8N workflow
   - Check that the workflow is activated
   - Ensure the `N8N_WEBHOOK_URL` is correct

3. **Authentication Errors (401/403)**
   - Verify your N8N API key
   - Check N8N authentication settings
   - Ensure proper permissions are set

4. **No Response from AI**
   - Check N8N workflow execution logs
   - Verify AI agent node configuration
   - Test the workflow manually in N8N

### Debug Mode

Enable debug mode by setting `ENABLE_DEBUG=true` in your `.env` file or through the UI toggle. This provides:

- Detailed error messages
- Request/response logging
- Session state information
- Configuration details

### Logs

Application logs are written to:
- Console output (stdout)
- `chat_app.log` file
- Docker logs (when using containers)

## 🏗️ Architecture

```
┌─────────────────┐    HTTP/REST     ┌──────────────────┐
│   Streamlit     │ ◄─────────────► │   N8N Instance   │
│   Chat App      │                 │                  │
│                 │                 │ ┌──────────────┐ │
│ ┌─────────────┐ │                 │ │Chat Trigger  │ │
│ │ Chat UI     │ │                 │ │Node          │ │
│ │ Components  │ │                 │ └──────────────┘ │
│ └─────────────┘ │                 │ ┌──────────────┐ │
│ ┌─────────────┐ │                 │ │AI Agent      │ │
│ │ Session     │ │                 │ │Nodes         │ │
│ │ Manager     │ │                 │ └──────────────┘ │
│ └─────────────┘ │                 │ ┌──────────────┐ │
│ ┌─────────────┐ │                 │ │Memory &      │ │
│ │ N8N Client  │ │                 │ │Response      │ │
│ └─────────────┘ │                 │ └──────────────┘ │
└─────────────────┘                 └──────────────────┘
```

## 📁 Project Structure

```
streamlit-n8n-chat/
├── app.py                 # Main Streamlit application
├── components/
│   ├── chat_ui.py        # Chat interface components
│   └── session_manager.py # Session management
├── services/
│   └── n8n_client.py     # N8N API client
├── config/
│   └── settings.py       # Configuration management
├── utils/
│   ├── helpers.py        # Utility functions
│   └── validators.py     # Input validation
├── sessions/             # Session storage directory
├── logs/                 # Application logs
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose setup
└── README.md           # This file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

1. Check the troubleshooting section
2. Review the logs for error details
3. Enable debug mode for detailed information
4. Open an issue on GitHub

## 🔮 Future Enhancements

- [ ] WebSocket support for real-time streaming
- [ ] Multiple AI agent support
- [ ] Advanced session filtering and search
- [ ] Custom themes and UI customization
- [ ] Integration with more N8N node types
- [ ] Voice input/output support
- [ ] Multi-language support

---

**Happy Chatting! 🤖💬**
