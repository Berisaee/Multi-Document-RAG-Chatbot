import os
import shutil
import time
from config import VECTOR_DB_DIR
from langchain_community.vectorstores import FAISS

def create_vectorstore(chunks, embeddings):

    if os.path.exists(VECTOR_DB_DIR):
        try:
            shutil.rmtree(VECTOR_DB_DIR)
        except PermissionError:
            time.sleep(1)
            shutil.rmtree(VECTOR_DB_DIR, ignore_errors=True)

    #CREATE NEW VECTORSTORE
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTOR_DB_DIR)

    return vectorstore