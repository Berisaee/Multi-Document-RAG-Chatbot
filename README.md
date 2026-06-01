# 🤖 AI Multi-Document Assistant using LangChain + Ollama

## 📌 Project Description

This project is a **Multi-Document RAG (Retrieval-Augmented Generation) AI Chatbot** that allows users to upload multiple document formats and ask intelligent questions based on the uploaded data.

The chatbot processes uploaded files, converts document content into embeddings, stores them inside a FAISS vector database, and retrieves relevant contextual information to generate accurate AI-powered responses.

The system supports multilingual interaction and can answer questions in English, Marathi, Hindi, and other languages based on user input.

---

# 🚀 Features
## 📂 File Upload & Management
- Upload multiple documents simultaneously
- Supports:
  - CSV
  - Excel (XLSX/XLS)
  - JSON
  - TXT
  - PDF
  - DOCX
- Automatic cleanup of previous uploaded data
- Manual **"Clear Uploaded Data"** option
- Prevents data mixing between sessions

---

## ⚙️ Document Processing
- Load documents using LangChain
- Extract structured and unstructured data
- Split documents into manageable chunks
- Context-aware chunking strategy

---

## 🧠 Embeddings & Vector Search
- Uses multilingual Sentence Transformers embeddings
- Embedding Model:
  - `paraphrase-multilingual-MiniLM-L12-v2`
- FAISS vector database for fast semantic retrieval
- Similarity-based context search

---

## 💬 AI Chatbot Functionality
- Ask questions based on uploaded documents
- Context-aware AI responses
- Multilingual response support
- Retrieval-Augmented Generation (RAG)
- Follow-up suggestion prompts
- Intelligent dataset summaries

---

## 🎨 Smart UI Features
- Clean Streamlit interface
- FAQ suggestion buttons
- Auto-filled example questions
- Loading indicators and progress feedback
- Sidebar document management
- ChatGPT-inspired interaction flow

---

## 🛡️ Stability & Performance
- Handles Windows file lock issues
- Automatic vector database reset
- Safe file deletion with retry logic
- Efficient chunk retrieval using MMR search

---

# 🏗️ Project Structure

```text
AI-Multi-Document-Assistant/
│── app.py
│── config.py
│── requirements.txt
│── README.md
│
├── src/
│   ├── loaders.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vectordb.py
│   ├── rag_chain.py
│   ├── utils.py
│
├── uploads/
├── vectorstore/
```

---

# 🛠️ Tech Stack

## Programming Language
- Python

## Frameworks & Libraries
- Streamlit
- LangChain
- LangChain Community
- LangChain Ollama
- Sentence Transformers

## AI Models
- Ollama (Mistral 7B)
- Multilingual MiniLM Embeddings

## Vector Database
- FAISS

## Data Handling
- Pandas
- OpenPyXL

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
cd AI-Multi-Document-Assistant
```

---

## 2️⃣ Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Activate Environment

#### Windows
```bash
venv\Scripts\activate
```

#### Mac/Linux
```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Start Ollama

```bash
ollama serve
```

---

## 5️⃣ Pull Required AI Model

```bash
ollama pull mistral:7b
```

---

## 6️⃣ Run Application

```bash
streamlit run app.py
```

---

# 🧪 How It Works

1. User uploads documents
2. Documents are saved locally
3. Existing data is cleared automatically
4. Files are loaded using LangChain loaders
5. Documents are split into chunks
6. Embeddings are generated
7. FAISS stores vector embeddings
8. User asks questions
9. Relevant chunks are retrieved
10. Mistral LLM generates final response

---

# 🌍 Multilingual Support

The chatbot supports multilingual interactions such as:

- English
- Marathi
- Hindi
- Gujarati
- Other supported languages

```

---

# 📈 Future Scope

- Support for image-based files (JPEG/PNG)
- Resume Analyzer / ATS Score Checker
- Data visualization dashboards
- Chat memory enhancement
- Graph-based analytics
- Cloud deployment support
- User authentication system

---

# 📚 References / Bibliography

1. LangChain Documentation  
   https://docs.langchain.com/

2. Ollama Documentation  
   https://ollama.com/

3. FAISS Documentation  
   https://github.com/facebookresearch/faiss

4. Streamlit Documentation  
   https://docs.streamlit.io/

5. Sentence Transformers  
   https://www.sbert.net/

6. Pandas Documentation  
   https://pandas.pydata.org/docs/

7. Retrieval-Augmented Generation (RAG) Research Paper  
   https://arxiv.org/abs/2005.11401

---

# 👨‍💻 Author

Developed as part of an AI / Data Science Internship Project focusing on:
- Generative AI
- LangChain
- RAG Systems
- Document Intelligence
- Multilingual AI Assistants

---

# 📌 Conclusion

This project demonstrates how modern AI technologies such as:
- Large Language Models (LLMs)
- Vector Databases
- Embeddings
- Retrieval-Augmented Generation (RAG)

Can be combined to build intelligent document-based AI assistants capable of understanding and answering questions from multiple data sources efficiently.
