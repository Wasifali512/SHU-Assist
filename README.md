# 🎓 SHU Assist

**AI-powered student assistant for SHU students**

SHU Assist helps students get information about university policies, courses, campus facilities, and academic resources using natural language conversation.

## ✨ Features

- 🤖 **Groq AI Chatbot** - Powered by Llama 3 for intelligent conversations
- 📚 **RAG Pipeline** - Retrieval-Augmented Generation for accurate university information
- 💬 **React Frontend** - Modern, responsive user interface
- 🔍 **ChromaDB** - Vector database for semantic search
- 🎓 **University Knowledge Base** - Comprehensive SHU information database

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend API |
| React | Frontend UI |
| Groq API | LLM integration (Llama 3) |
| ChromaDB | Vector storage & retrieval |
| RAG | Context-aware responses |

## 📦 Installation

### Prerequisites
- Python 3.8+
- Node.js & npm
- Groq API key

### Backend Setup

```bash
# Install Python dependencies
pip install -r requirements.txt

# Set up environment variables
echo GROQ_API_KEY=your_api_key_here > .env

# Run the backend server
python backend.py
