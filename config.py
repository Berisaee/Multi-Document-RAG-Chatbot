import os

#MODEL SETTINGS
#LLM for answer generation
LLM_MODEL = "mistral:7b"

#Embedding model for vector creation
EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"


#CHUNK SETTINGS
CHUNK_SIZE = 800 
CHUNK_OVERLAP = 100 


#PATHS
UPLOAD_DIR = "uploads"
VECTOR_DB_DIR = "vectorstore/faiss_index"


#SUPPORTED FILE TYPES
SUPPORTED_EXTENSIONS = [
    ".csv",
    ".xlsx",
    ".xls",
    ".json",
    ".txt",
    ".pdf",
    ".docx"
]
