# Streamlit N8N Chat Assistant

## 📋 Prerequisites

- Python 3.11+
- N8N instance (local or cloud)
- N8N workflow with Chat Trigger node configured

## 🛠️ Installation

### Local Development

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


**Happy Chatting! 🤖💬**
