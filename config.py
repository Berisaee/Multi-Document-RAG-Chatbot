import os

#MODEL SETTINGS
#LLM for answer generation
LLM_MODEL = "llama3.2:3b"

#Embedding model for vector creation
EMBEDDING_MODEL = "nomic-embed-text:latest"


#CHUNK SETTINGS
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100


#PATHS
UPLOAD_DIR = "uploads"
VECTOR_DB_DIR = "vectorstore/faiss_index"


#SUPPORTED FILE TYPES
SUPPORTED_EXTENSIONS = [".csv", ".xlsx", ".xls", ".json", ".txt"]