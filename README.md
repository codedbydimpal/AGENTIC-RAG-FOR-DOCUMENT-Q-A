# 🤖 Document RAG System

A production-ready Retrieval-Augmented Generation (RAG) system built with LangChain, LangGraph, and Streamlit. This system combines document retrieval with an intelligent ReAct agent to answer questions about your documents.

## ✨ Features

- 📄 **Multi-Source Document Loading**: Support for URLs, PDFs, and text files
- 🔍 **Intelligent Retrieval**: FAISS vector store for fast and accurate document search
- 🤖 **ReAct Agent**: Combines reasoning and acting with Wikipedia integration
- 💾 **Vector Store Persistence**: Cache processed documents for faster startup
- 🎨 **Modern UI**: Beautiful Streamlit interface with history tracking
- ⚙️ **Configurable**: Pydantic-based configuration with validation
- 🧪 **Well-Tested**: Comprehensive test suite with pytest
- 🔒 **Error Handling**: Robust error handling and logging throughout

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- OpenAI API key

### Installation

#### Using uv (Recommended)

```bash
# Install uv if you haven't already
pip install uv

# Clone the repository
git clone https://github.com/codedbydimpal/document-rag.git
cd document-rag

# Install dependencies
uv sync

# Create .env file
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

#### Using pip

```bash
# Clone the repository
git clone https://github.com/codedbydimpal/document-rag.git
cd document-rag

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### Configuration

Create a `.env` file in the project root with your settings:

```bash
# OpenAI API Key (required)
OPENAI_API_KEY=sk-...

# Model Configuration (optional)
LLM_MODEL=openai:gpt-4o
TEMPERATURE=0.0

# Document Processing (optional)
CHUNK_SIZE=500
CHUNK_OVERLAP=50

# Retrieval (optional)
TOP_K_DOCS=4
```

## 📖 Usage

### Streamlit Web UI

The easiest way to use the system:

```bash
streamlit run streamlit_app.py
```

Then open your browser to http://localhost:8501

Features:
- 🎯 Ask questions in natural language
- 📊 View system metrics and status
- 📜 Browse search history
- 📄 Inspect source documents
- 💾 Use cached vector store for faster startup

### Command Line Interface

For programmatic access or scripting:

```bash
python main.py
```

This will:
1. Initialize the RAG system
2. Run example questions
3. Optionally enter interactive mode

### Python API

Use the system in your own code:

```python
from src.config.config import config
from src.document_ingestion.document_processor import DocumentProcessor
from src.vectorstore.vectorstore import VectorStore
from src.graph_builder.graph_builder import GraphBuilder

# Initialize components
doc_processor = DocumentProcessor(
    chunk_size=config.CHUNK_SIZE,
    chunk_overlap=config.CHUNK_OVERLAP
)

# Load and process documents
documents = doc_processor.process_urls([
    "https://example.com/article",
    "path/to/document.pdf"
])

# Create vector store
vector_store = VectorStore()
vector_store.create_vectorstore(documents)
vector_store.save("my_docs")  # Persist for later use

# Build RAG system
llm = config.get_llm()
graph_builder = GraphBuilder(
    retriever=vector_store.get_retriever(k=4),
    llm=llm
)
graph_builder.build()

# Ask questions
result = graph_builder.run("What is the main topic?")
print(result['answer'])
```

## 📁 Project Structure

```
document-rag/
├── src/
│   ├── config/
│   │   ├── __init__.py
│   │   └── config.py              # Configuration with Pydantic validation
│   ├── document_ingestion/
│   │   ├── __init__.py
│   │   └── document_processor.py  # Document loading and chunking
│   ├── vectorstore/
│   │   ├── __init__.py
│   │   └── vectorstore.py         # FAISS vector store with persistence
│   ├── graph_builder/
│   │   ├── __init__.py
│   │   └── graph_builder.py       # LangGraph workflow builder
│   ├── node/
│   │   ├── __init__.py
│   │   ├── nodes.py               # Graph nodes
│   │   └── reactnode.py           # ReAct agent node
│   └── state/
│       ├── __init__.py
│       └── rag_state.py           # State management
├── tests/
│   ├── __init__.py
│   ├── test_config.py
│   ├── test_document_processor.py
│   └── test_vectorstore.py
├── data/                          # Document storage
├── .env.example                   # Example environment variables
├── .gitignore
├── main.py                        # CLI entry point
├── streamlit_app.py              # Web UI entry point
├── pyproject.toml                # Project configuration
├── pytest.ini                    # Test configuration
└── README.md
```

## 🧪 Development

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src/ --cov-report=term

# Run specific test file
pytest tests/test_config.py -v
```

### Code Quality

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint code
ruff check src/ tests/

# Type checking
mypy src/ --ignore-missing-imports
```

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## 🔧 Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | - | **Required**. Your OpenAI API key |
| `LLM_MODEL` | `openai:gpt-4o` | LLM model to use |
| `TEMPERATURE` | `0.0` | Model temperature (0.0-2.0) |
| `CHUNK_SIZE` | `500` | Document chunk size (100-2000) |
| `CHUNK_OVERLAP` | `50` | Chunk overlap size (0-500) |
| `TOP_K_DOCS` | `4` | Number of documents to retrieve (1-20) |

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

Built with:
- [LangChain](https://github.com/langchain-ai/langchain) - LLM framework
- [LangGraph](https://github.com/langchain-ai/langgraph) - Agent workflow orchestration
- [Streamlit](https://streamlit.io/) - Web UI framework
- [FAISS](https://github.com/facebookresearch/faiss) - Vector similarity search
- [OpenAI](https://openai.com/) - Language models

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

Made with ❤️ by [codedbydimpal](https://github.com/codedbydimpal)
