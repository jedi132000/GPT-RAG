# 🤖 GPT-RAG System

> **Gradio-Powered Retrieval-Augmented Generation with Local Documents + Web Search Fallback**

A sophisticated RAG application built with **LangChain**, **LangGraph**, and **Gradio** that intelligently combines local document search with web search fallback for comprehensive question answering.

## ✨ Key Features

### 🎨 **Gradio Web Interface**
- **Interactive Chat UI** - Beautiful, responsive Gradio interface
- **Real-time Analytics** - Track questions, retrievals, and performance  
- **System Status** - Live monitoring of local vs web search usage
- **Enhanced UX** - Professional design with smooth interactions

### 🔍 **Intelligent RAG System**
- **Local Vector Search** - ChromaDB vector store for document retrieval
- **Smart Fallback** - Automatic web search when local documents insufficient
- **LangGraph Workflow** - Multi-step agentic reasoning
- **Source Attribution** - Clear tracking of information sources

### 📄 **Document Management**
- **Vector Database** - ChromaDB with OpenAI embeddings
- **Document Processing** - Automatic text extraction and chunking
- **Relevance Scoring** - Intelligent document matching
- **Persistent Storage** - Maintains knowledge base across sessions

## 🚀 Quick Start

### 1. Installation

```bash
# Clone repository
git clone https://github.com/jedi132000/GPT-RAG.git
cd GPT-RAG

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Setup

```bash
# Copy environment template
cp .env.example .env

# Edit .env file and add your OpenAI API key:
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
TEMPERATURE=0.0
```

### 3. Launch Application

#### **🌐 Gradio Web Interface (Recommended)**
```bash
python simple_ui.py
```
**Access at:** http://localhost:7860

Features:
- 💬 Interactive chat interface
- 📊 Real-time analytics dashboard  
- 📈 System performance monitoring
- 🎨 Enhanced UX design
- 📜 Chat history tracking

#### **💻 Command Line Interface**
```bash
python app.py
```
Interactive terminal chat with continuous Q&A.

#### **📚 Populate Knowledge Base**
```bash
python populate_db.py
```
Add sample documents to test local retrieval.

## 📋 Dependencies

### Core Framework
- **gradio** - Web interface framework
- **langchain** - AI application framework
- **langchain-openai** - OpenAI integration
- **langchain-chroma** - ChromaDB vector store
- **langgraph** - Agent workflow orchestration
- **chromadb** - Vector database
- **openai** - OpenAI API client

### Utilities
- **python-dotenv** - Environment variable management
- **typing_extensions** - Enhanced type hints

See `requirements.txt` for complete list.

## 🏗️ Architecture

### LangGraph State Machine
```
User Question → Retrieve (Vector Search) → Generate (Local Context)
                              ↓ (if insufficient context)
                        Web Search → Generate (Web Results)
```

### Core Components

1. **`simple_ui.py`** - Gradio web interface with analytics
2. **`app.py`** - Core RAG logic and CLI interface  
3. **`document_manager.py`** - Document processing utilities
4. **`populate_db.py`** - Knowledge base setup
5. **`check_dependencies.py`** - Environment verification

### State Management
```python
class AppState(TypedDict):
    question: str
    context: List[Document] 
    answer: str
```

## 🎯 Usage Examples

### Web Interface
The Gradio interface provides:
- **Chat Interface** - Ask questions and get responses
- **Analytics Panel** - View usage statistics
- **System Status** - Monitor local vs web search performance
- **Settings** - Configure model parameters

### CLI Commands
```bash
# Interactive chat mode
python app.py

# Single question
python app.py single "What is machine learning?"

# Help
python app.py --help
```

### Adding Documents
```python
# Use the populate_db.py script or add manually:
python populate_db.py
```

## ⚙️ Configuration

### Environment Variables (.env)
```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional Configuration  
OPENAI_MODEL=gpt-3.5-turbo
TEMPERATURE=0.0
CHROMA_PERSIST_DIR=./chroma_db
```

### Gradio Settings
The web interface runs on:
- **Port**: 7860 (default)
- **Host**: localhost
- **Share**: Set `share=True` for public links

## 🔧 Development

### Project Structure
```
GPT-RAG/
├── simple_ui.py          # Gradio web interface (main UI)
├── app.py               # Core RAG application logic
├── document_manager.py  # Document processing utilities
├── populate_db.py       # Knowledge base population
├── check_dependencies.py # Environment verification
├── setup_env.py         # Environment setup helper
├── requirements.txt     # Python dependencies
├── .env.example        # Environment template
├── .gitignore          # Git exclusions
└── chroma_db/          # Vector database storage
```

### Key Features in Code
- **LangGraph Workflow** - State-based agent execution
- **ChromaDB Integration** - Persistent vector storage
- **Gradio Analytics** - Real-time usage tracking
- **Error Handling** - Graceful fallbacks and error messages
- **Environment Management** - Secure API key handling

## 🔍 Troubleshooting

### Common Issues

**🔑 Missing OpenAI API Key**
```
Error: "The api_key client option must be set"
Solution: Add OPENAI_API_KEY to your .env file
```

**📚 Empty Knowledge Base**
```
Issue: Only getting web search results
Solution: Run `python populate_db.py` to add sample documents
```

**🌐 Gradio Interface Issues**
```
Issue: Interface not loading
Solution: Check port 7860 is available, restart application
```

**📦 Dependency Errors**
```
Solution: Ensure virtual environment is active
Run: pip install -r requirements.txt
```

### Performance Tips
- Use **gpt-3.5-turbo** for faster, cost-effective responses
- Keep document chunks under 1000 tokens
- Monitor local vs web search balance in analytics

## 🚀 Enhancement Ideas

### Planned Features
- [ ] **Document Upload** - Drag-and-drop file upload in Gradio
- [ ] **Multi-format Support** - PDF, Word, PowerPoint processing
- [ ] **Real Web Search** - Google/Bing API integration
- [ ] **User Authentication** - Session management
- [ ] **Advanced Analytics** - Detailed usage insights
- [ ] **API Endpoints** - REST API for external integration

### Contributing
1. Fork the repository
2. Create feature branch: `git checkout -b feature/enhancement`
3. Test with Gradio interface: `python simple_ui.py`
4. Commit changes: `git commit -m 'Add new feature'`
5. Push and create pull request

## 📄 License

Educational and research use. Please comply with OpenAI's usage policies.

---

**🎨 Built with Gradio • 🤖 Powered by LangChain • ⚡ Enhanced by LangGraph**
