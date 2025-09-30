# GPT-RAG Application

This is an Agentic RAG (Retrieval-Augmented Generation) applica# 🤖 GPT-RAG Enhanced Intelligence Platform

An advanced Retrieval-Augmented Generation (RAG) application built with LangChain, LangGraph, and Gradio, featuring multiple UI interfaces, document management, analytics, and intelligent fallback mechanisms.

## 🌟 Enhanced Features

### 🎨 **Multiple UI Interfaces**
- **Simple UI**: Clean, minimal interface for quick interactions
- **Beautiful UI**: Modern, professional design with enhanced styling
- **Advanced UI**: Full-featured platform with analytics, document upload, and settings
- **Web UI**: Comprehensive interface with detailed system monitoring

### 🚀 **Advanced Capabilities**
- **📊 Real-time Analytics**: Track usage, response times, and user satisfaction
- **📄 Document Upload**: Support for TXT, PDF, and CSV files with automatic processing
- **🔍 Smart Search**: Local knowledge base with intelligent web search fallback
- **📈 Performance Monitoring**: System health, uptime tracking, and error reporting
- **⚙️ Customizable Settings**: Adjustable model parameters and system configurations
- **🔒 Source Attribution**: Detailed source information and confidence scoring
- **📁 Data Export**: Export chat sessions and analytics data

### 💡 **Intelligence Features**
- **Explainable AI**: Shows sources, confidence levels, and context coverage
- **Fallback Strategy**: Graceful degradation from local to web search
- **Context Awareness**: Dynamic context expansion and clarification prompts
- **Error Handling**: Comprehensive error management with helpful feedback
- **User Feedback**: Rating system for continuous improvement

## 📋 Requirements

### Dependencies

The enhanced platform includes the following packages:

#### **Core AI/ML Stack**
- **typing_extensions**: Enhanced type hints support
- **langchain**: Core LangChain framework with advanced features
- **langchain-core**: Core LangChain components
- **langchain-community**: Community integrations and extensions
- **langchain-openai**: OpenAI integration for LangChain
- **langchain-chroma**: Chroma vector store integration
- **langgraph**: Graph-based agent framework for complex workflows
- **chromadb**: High-performance vector database
- **openai**: OpenAI API client with latest features

#### **Web UI Framework**
- **gradio**: Advanced web interface framework with real-time features

#### **Document Processing**
- **pypdf2**: PDF document processing and text extraction
- **pandas**: Data analysis and CSV processing
- **openpyxl**: Excel file processing capabilities
- **beautifulsoup4**: HTML parsing and web content processing
- **markdown**: Markdown processing and rendering

#### **System & Analytics**
- **python-dotenv**: Environment variable management
- **psutil**: System monitoring and performance metrics
- **pydantic**: Data validation and serialization
- **requests**: HTTP client for web integrations
- **ujson**: High-performance JSON processing
- **python-dateutil**: Advanced date/time utilities
- **numpy**: Numerical computing support

## 🚀 Quick Start

### 1. Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd GPT-RAG

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install all dependencies
pip install -r requirements.txt
```

### 2. Configuration
```bash
# Create environment file
cp .env.example .env

# Add your OpenAI API key
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

### 3. Launch Interface

#### **🌟 Advanced UI (Recommended)**
```bash
python app.py advanced
```
**Features:**
- 🚀 **Full Feature Set**: Complete analytics, document management, and settings
- 📊 **Advanced Analytics**: Detailed performance metrics and user insights
- 📄 **Document Upload**: Drag-and-drop support for multiple file formats
- ⚙️ **System Settings**: Customizable model parameters and configurations
- 📁 **Data Export**: Export chat sessions and analytics
- 🎨 **Professional Design**: Modern gradient UI with responsive layout

**Access at:** http://localhost:7863

### 🎨 Web Interface Options

#### **🌟 Beautiful Modern UI (Recommended)**
```bash
python app.py beautiful
# or
python launch_beautiful.py
```
**Features:**
- 🎨 **Professional Design**: Clean, modern interface with your custom styling
- 🔵 **Blue Theme**: Beautiful blue gradient header with professional colors
- 💬 **Enhanced Chat**: Smooth chat interface with copy/share buttons
- 📊 **Status Dashboard**: Real-time system monitoring
- 💡 **Smart Examples**: Pre-loaded questions to get started
- 📱 **Responsive**: Works perfectly on mobile and desktop
- ✨ **Animations**: Smooth fade-in effects and hover animations

**Access at:** http://localhost:7862

#### **🌐 Advanced Web UI**
```bash
python app.py web
# or
python launch_ui.py
```
**Features:**
- 💬 Interactive chat with gradient design
- 📊 Real-time system status monitoring
- 📈 Processing statistics and metrics
- 📜 Complete chat history tracking
- 🚀 Public sharing links

**Access at:** http://localhost:7860

#### **🎯 Simple Web UI**
```bash
python app.py simple
# or
python simple_ui.py
```
**Features:**
- 💫 Clean and minimal design
- 🤖 ChatInterface with example questions
- 📊 Basic system status panel

**Access at:** http://localhost:7861th LangChain and LangGraph that combines local vector search with web search fallback.

## Features

- **Vector Store Retrieval**: Uses Chroma vector database to search local documents
- **Fallback Web Search**: Automatically falls back to web search when local documents don't contain relevant information
- **Agentic Workflow**: Built with LangGraph for complex multi-step reasoning
- **OpenAI Integration**: Uses OpenAI's GPT models for generation

## Setup

### 1. Clone and Navigate to Project
```bash
cd /Users/oladimejioladipo/accelarator/GPT-RAG
```

### 2. Create Virtual Environment (if not exists)
```bash
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Environment Variables

#### Option 1: Using the setup script (Easiest)
```bash
python setup_env.py
```
This interactive script will:
- Create a `.env` file from the template
- Prompt you for your OpenAI API key
- Set up the configuration automatically

#### Option 2: Manual .env file setup
1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit the `.env` file and add your OpenAI API key:
```bash
# OpenAI API Configuration
OPENAI_API_KEY=your-actual-openai-api-key-here

# Optional: OpenAI Model Configuration
OPENAI_MODEL=gpt-3.5-turbo
TEMPERATURE=0.0

# Optional: Chroma Database Configuration
CHROMA_PERSIST_DIR=./chroma_db
```

#### Option 3: Using environment variables
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
export OPENAI_MODEL="gpt-3.5-turbo"
export TEMPERATURE="0.0"
```

### 5. Populate Vector Store (Optional)
To use the local retrieval feature, you need to add documents to the Chroma vector store:

```python
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

# Initialize embeddings and vector store
embeddings = OpenAIEmbeddings()
vector_store = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

# Add your documents
docs = [
    Document(page_content="Your document content here", metadata={"source": "document1.txt"}),
    # Add more documents...
]
vector_store.add_documents(docs)
```

## Dependencies

The following packages are installed via `requirements.txt`:

- **typing_extensions**: Enhanced type hints support
- **langchain**: Core LangChain framework
- **langchain-core**: Core LangChain components
- **langchain-community**: Community integrations
- **langchain-openai**: OpenAI integration for LangChain
- **langchain-chroma**: Chroma vector store integration
- **langgraph**: Graph-based agent framework
- **chromadb**: Vector database
- **openai**: OpenAI API client

## Usage

### � Web UI Mode (Recommended)
```bash
python app.py web
# or
python launch_ui.py
```
Launch a beautiful web interface with:
- 💬 Interactive chat interface
- 📊 Real-time system status
- 📈 Processing statistics
- 💡 Example questions
- 📜 Chat history
- 🎨 Beautiful gradient design

### �🎮 Interactive Chat Mode (Terminal)
```bash
python app.py
```
Start an interactive conversation where you can ask multiple questions. Features:
- 🔄 Continuous conversation until you type 'quit', 'exit', or 'bye'
- 🆘 Type 'help' or '?' for available commands
- 🧹 Type 'clear' to clear the screen
- 🔍 Real-time feedback on retrieval and generation process

### 🎯 Single Question Mode  
```bash
python app.py single "Your question here"
```
Ask a single question and get an immediate response.

### 🚀 Demo Mode
```bash
python app.py demo
```
Run a series of predefined questions to showcase the system's capabilities.

### 📚 Populate Knowledge Base
```bash
python populate_db.py
```
Add sample documents to the vector store to test local retrieval capabilities.

### 📋 Help
```bash
python app.py help
```
Display usage information and available commands.

### How it Works

1. **Question Input**: User provides a question
2. **Vector Retrieval**: System searches local Chroma database for relevant documents
3. **Local Generation**: If relevant documents are found, generates answer using local context
4. **Fallback**: If no relevant local documents, falls back to web search
5. **Web Generation**: Uses web search results to generate final answer

## Architecture

The application uses a state graph with the following nodes:

- `retrieve`: Searches vector store for relevant documents
- `generate`: Generates answer from local context
- `web_search`: Performs web search when local retrieval fails
- `answer_on_web`: Generates answer from web search results

## Troubleshooting

### Common Issues

1. **Missing OpenAI API Key**
   - Error: "The api_key client option must be set"
   - Solution: Set the `OPENAI_API_KEY` environment variable

2. **Empty Vector Store**
   - The app will automatically fall back to web search
   - To fix: Add documents to the Chroma vector store

3. **Import Errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Activate virtual environment: `source .venv/bin/activate`

### Development Notes

- The web search functionality is currently using a placeholder implementation
- To integrate real web search, replace the `web_search` function with actual API calls (e.g., Google Search API, Bing API)
- The vector store will be empty initially - you need to populate it with your documents

## Next Steps

1. **Add Real Web Search**: Integrate with actual search APIs
2. **Document Ingestion**: Create scripts to automatically populate the vector store
3. **Configuration**: Add configuration files for different settings
4. **Error Handling**: Enhance error handling and logging
5. **API Interface**: Create a REST API or web interface

## License

This project is for educational purposes. Please ensure you comply with OpenAI's usage policies and any other relevant terms of service.