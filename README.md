# Enterprise Knowledge Bot with Context Engineering & RAG

A sophisticated document Q&A system that combines **Context Engineering** with **Retrieval Augmented Generation (RAG)** to provide intelligent answers from your company documents.

## 🚀 Project Overview

This project demonstrates advanced AI techniques for enterprise document management and intelligent question-answering. Instead of basic chatbots that use all document content, our system intelligently selects the most relevant information using semantic search and context engineering.

## 🏗️ Architecture

### Core Components

1. **Context Engineering Framework** (`context_engineering/`)
   - Smart context selection and management
   - Memory systems for storing document facts
   - Modular design for extensibility

2. **RAG Pipeline**
   - Document chunking with overlap
   - Semantic embeddings using sentence transformers
   - Vector similarity search with FAISS
   - Context-aware answer generation

3. **Streamlit Web Interface**
   - User-friendly document upload
   - Real-time Q&A interaction
   - Debug views for transparency

## 🛠️ Technologies & Models

### AI Models
- **Flan-T5 Base** (Google): Text-to-text generation for answers
- **all-MiniLM-L6-v2**: Sentence embeddings for semantic search
- **FAISS**: Fast approximate nearest neighbor search

### Tech Stack
- **Python 3.13+**
- **Streamlit**: Web interface
- **Transformers**: Hugging Face model integration
- **Sentence Transformers**: Semantic embeddings
- **PyPDF2**: PDF text extraction
- **NumPy**: Numerical operations

## 📋 Features

### ✅ Current Features
- **Multi-format Support**: PDF, TXT, DOCX uploads
- **Intelligent Chunking**: Documents split into overlapping segments
- **Semantic Search**: Find relevant content using AI embeddings
- **Context Engineering**: Smart selection of relevant information
- **Free LLM**: No paid API required (uses Hugging Face)
- **Debug Mode**: View retrieved chunks for transparency

### 🔮 Future Enhancements
- Vector database integration (ChromaDB/Pinecone)
- Multi-document conversation memory
- Advanced chunking strategies
- Custom fine-tuned models

## 🚀 Getting Started

### Prerequisites
- Python 3.13+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sneha11naidu/ContextEngineering_EnterpriseKnowledgeBot.git
   cd ContextEngineering_EnterpriseKnowledgeBot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit transformers sentence-transformers faiss-cpu PyPDF2 torch numpy
   ```

### Running the Application

```bash
source .venv/bin/activate
streamlit run enterprise_knowledge_bot_app.py
```

The app will be available at: `http://localhost:8501`

## 📖 Usage

1. **Upload Documents**: Drag and drop PDF, TXT, or DOCX files
2. **Wait for Processing**: Documents are chunked and indexed automatically
3. **Ask Questions**: Type questions about your documents
4. **Get Smart Answers**: The system finds relevant chunks and generates focused answers
5. **Debug View**: Expand to see which chunks were used for each answer

### Example Questions
- "What are Sneha's internship experiences?"
- "What skills does the candidate have?"
- "What is the candidate's educational background?"

## 🏛️ Project Structure

```
ContextEngineering_EnterpriseKnowledgeBot/
├── enterprise_knowledge_bot_app.py    # Main Streamlit application
├── context_engineering/               # Core framework
│   ├── api.py                         # Framework API
│   ├── chunking.py                    # Text chunking utilities
│   ├── semantic_search.py             # RAG search implementation
│   ├── memory/                        # Memory management
│   └── core/                          # Core utilities
├── .venv/                             # Virtual environment
└── README.md                          # This file
```

## 🧠 How It Works

### 1. Document Processing
- Extract text from uploaded files (PDF, TXT, DOCX)
- Split into overlapping chunks (500 chars with 100 char overlap)
- Generate embeddings using sentence transformers

### 2. Semantic Search
- Convert user questions to embeddings
- Find top-5 most similar document chunks using FAISS
- Expand queries with related terms for better matching

### 3. Answer Generation
- Pass relevant chunks as context to Flan-T5
- Generate focused, context-aware answers
- Display results with transparency options

## 🔬 Technical Deep Dive

### Context Engineering
Our framework implements sophisticated context management:
- **Selective Retrieval**: Only relevant chunks are used
- **Overlap Strategy**: Maintains context continuity
- **Memory Systems**: Efficient storage and retrieval

### RAG Implementation
- **Chunking Strategy**: 500-character chunks with 100-character overlap
- **Embedding Model**: all-MiniLM-L6-v2 (384-dimensional vectors)
- **Similarity Search**: FAISS L2 distance with top-k retrieval
- **Query Expansion**: Enhanced matching with related terms

## 🔧 Configuration

### Chunk Settings
```python
chunk_size = 500        # Characters per chunk
overlap = 100          # Overlapping characters
top_k = 5             # Number of chunks to retrieve
```

### Model Settings
```python
llm_model = "google/flan-t5-base"           # Answer generation
embedding_model = "all-MiniLM-L6-v2"       # Semantic search
max_length = 128                            # Max answer length
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📊 Performance

- **Free to Use**: No paid API keys required
- **Fast Retrieval**: FAISS enables millisecond similarity search
- **Scalable**: Handles multiple large documents efficiently
- **Accurate**: RAG provides more relevant answers than naive approaches

## 🎯 Use Cases

- **HR Document Analysis**: Resume screening and candidate evaluation
- **Company Knowledge Base**: Internal document Q&A
- **Research Assistant**: Academic paper analysis
- **Legal Document Review**: Contract and policy analysis
- **Training Materials**: Interactive learning from documentation

## 🛡️ Limitations

- Context limited to retrieved chunks (not full document memory)
- Answer quality depends on chunk relevance
- Local model performance vs cloud APIs
- Single-session memory (no persistence)

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Sneha Naidu**
- GitHub: [@sneha11naidu](https://github.com/sneha11naidu)
- Email: sneha.11.naidu@gmail.com

## 🙏 Acknowledgments

- Hugging Face for free model access
- Sentence Transformers community
- Streamlit for the amazing web framework
- FAISS team for efficient similarity search

---

*Built with ❤️ for enterprise AI applications*