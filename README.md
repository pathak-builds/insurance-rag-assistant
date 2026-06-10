# 📄 RAG-Based Insurance Document Assistant

An AI-powered Retrieval-Augmented Generation (RAG) system designed to help users analyze and query insurance documents using local Large Language Models (LLMs).

The application enables users to upload insurance PDF documents, extract and process textual information, generate semantic embeddings, perform intelligent similarity search using FAISS, and receive context-aware answers through Ollama-powered local LLMs such as Mistral or Llama3.

Built using Streamlit, SentenceTransformers, FAISS, and Ollama, the system works completely offline after the initial model download, making it cost-effective, privacy-focused, and suitable for local deployment.

---

# 🚀 Features

* Local RAG-Based Question Answering
* Insurance PDF Upload & Processing
* PyMuPDF Text Extraction
* Intelligent Text Cleaning & Chunking
* Semantic Embedding Generation
* FAISS Vector Similarity Search
* Local LLM Integration with Ollama
* Context-Aware Answer Generation
* Streamlit Web Interface
* Retrieved Context Viewer
* Offline AI Processing
* Persistent Local Vector Storage
* Robust Error Handling
* Beginner-Friendly Modular Architecture

---

# 🧠 How It Works

1. User uploads an insurance PDF document

2. PDF Loader extracts text using PyMuPDF

3. Text Cleaning module removes unnecessary spaces and blank lines

4. Text Splitter divides content into overlapping chunks

5. Embedding Generator converts chunks into semantic vectors using:

   * all-MiniLM-L6-v2

6. FAISS stores embeddings locally for fast similarity retrieval

7. User submits a natural language question

8. Query embeddings are generated and matched against stored vectors

9. Top relevant chunks are retrieved

10. Retrieved context is passed to Ollama local LLM

11. The model generates an answer strictly from the provided context

---

# 🛠️ Tech Stack

## Frontend

* Streamlit

## Backend & Processing

* Python 3.11
* NumPy
* Pandas

## PDF Processing

* PyMuPDF

## Embeddings & NLP

* SentenceTransformers
* all-MiniLM-L6-v2

## Vector Database

* FAISS

## Local LLM Runtime

* Ollama

## Local Models

* Mistral
* Llama3

---

# 📂 Project Structure

```text
insurance_rag_assistant/
│
├── app.py
│
├── data/
│   └── uploaded_pdfs/
│
├── vectorstore/
│   └── faiss_index/
│
├── utils/
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/pathak-builds/insurance_rag_assistant.git

cd insurance_rag_assistant
```

---

# Create Virtual Environment

```bash
py -3.11 -m venv venv
```

Activate the environment:

## Windows

```bash
venv\Scripts\activate
```

## Linux / Mac

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download and install Ollama from:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

---

# Pull Local LLM Model

```bash
ollama pull mistral
```

OR

```bash
ollama pull llama3
```

---

# Start Ollama

```bash
ollama serve
```

---

# ▶️ Run the Application

Launch the Streamlit application:

```bash
streamlit run app.py
```

---

# 💬 Example Questions

* What is covered under this insurance policy?
* What exclusions are mentioned?
* What is the waiting period?
* Does this policy include hospitalization coverage?
* What are the claim settlement conditions?
* What is the sum insured amount?
* Are pre-existing diseases covered?
* What documents are required for claims?

---

# 📥 Input

The system accepts:

* Insurance Policy PDFs
* Health Insurance Documents
* Claim Policy Documents
* Coverage Guidelines PDFs

---

# 📤 Output

Generated outputs include:

* Retrieved document context
* Context-aware AI-generated answers
* Local FAISS vector index
* Embedded semantic search pipeline

---

# 📸 Example Use Cases

* Analyze health insurance policies
* Search policy coverage instantly
* Extract claim-related information
* Understand exclusions and limitations
* Compare insurance terms
* Query lengthy policy documents using natural language
* Build local enterprise document assistants

---

# ⚠️ Error Handling

The application handles:

* No PDF uploaded
* Invalid PDF files
* Empty PDFs
* Missing FAISS index
* Ollama not running
* Missing local LLM model
* No relevant retrieval results
* Vector store loading failures

---

# 🚀 Future Improvements

* Multi-PDF Query Support
* OCR Support for Scanned PDFs
* Chat History & Conversation Memory
* Citation-Based Responses
* Hybrid Search (BM25 + Vector Search)
* Metadata & Source Tracking
* GPU Acceleration
* Docker Deployment
* Authentication System
* Multi-User Support
* Voice-Based Querying
* RAG Evaluation Metrics
* LangChain RetrievalQA Integration
* Local Database Integration
* Advanced Prompt Engineering

---

# 🧪 Example Architecture

```text
                +----------------------+
                | Insurance PDF Upload |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | PyMuPDF Text Loader  |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Text Cleaning        |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Text Chunking        |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Sentence Embeddings  |
                | all-MiniLM-L6-v2     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | FAISS Vector Store   |
                +----------+-----------+
                           |
                    User Question
                           |
                           v
                +----------------------+
                | Similarity Search    |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Ollama Local LLM     |
                | Mistral / Llama3     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                | Generated Answer     |
                +----------------------+
```

---

# 👨‍💻 Author

Nimish Pathak
