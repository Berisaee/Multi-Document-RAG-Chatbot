# 🤖 Multi-Document RAG Chatbot using LangChain + Ollama

## Project Description
This project is a **Multi-Document RAG (Retrieval-Augmented Generation) Chatbot** that allows users to upload multiple documents (CSV, Excel, JSON, TXT) and ask questions based on the uploaded data.

The chatbot processes the documents, converts them into embeddings using Ollama, stores them in a FAISS vector database, and retrieves relevant information to generate accurate answers.

---

## Features

### File Handling
- Upload multiple CSV, Excel, JSON, and TXT files
- Supports 10–15+ documents
- Automatic cleanup of old files (no data mixing)
- Manual **"Clear Uploaded Data"** option

### Data Processing
- Loads documents using LangChain
- Splits data into chunks
- Generates embeddings using Ollama

### Vector Storage
- Uses FAISS for fast similarity search
- Automatically resets vector database for new uploads

### Chatbot Functionality
- Ask questions based on uploaded data
- Uses RAG (Retrieval-Augmented Generation)
- Context-aware answers using relevant chunks

### Smart UI Features
- FAQ suggestion buttons (auto-fill input)
- Clean UI (no source document clutter)
- Auto-hide FAQ after interaction
- Loading indicators ("Thinking...")
- Sidebar controls for file management

### Stability Improvements
- Handles Windows file lock issues
- Safe deletion with retry logic
- Prevents data mixing across sessions


### Future Scope 
Enhancing the system to support additional file formats (PDF, JPEG) and integrating advanced features such as resume analysis and ATS compatibility scoring.
---

## Project Structure
project/
│── app.py # Main Streamlit app
│── config.py # Config variables (paths, models)
│── requirements.txt
│── README.md
│
├── src/
│ ├── loaders.py # Load CSV, JSON, Excel files
│ ├── splitter.py # Split documents into chunks
│ ├── embeddings.py # Embedding model (Ollama)
│ ├── vectordb.py # FAISS vector storage
│ ├── rag_chain.py # QA chain logic
│ ├── utils.py # File handling utilities
│
├── uploads/ # Temporary uploaded files
├── vectorstore/ # FAISS index storage

---

## Tech Stack

- **Python**
- **Streamlit** (UI)
- **LangChain**
- **Ollama (llama3.2:3b / nomic-embed-text:latest)**
- **FAISS (Vector DB)**
- **Pandas / OpenPyXL (Data handling)**

---

## Installation & Setup

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt

2️⃣ Start Ollama
ollama serve

3️⃣ Pull Required Models
ollama pull llama3.2:3b
ollama pull nomic-embed-text

4️⃣ Run the Application
streamlit run app.py