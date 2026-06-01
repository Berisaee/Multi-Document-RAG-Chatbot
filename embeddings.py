from sentence_transformers import SentenceTransformer
from langchain.embeddings.base import Embeddings
from config import EMBEDDING_MODEL

class CustomEmbeddings(Embeddings):
    def __init__(self, model_name):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts):
        return self.model.encode(texts).tolist()

    def embed_query(self, text):
        return self.model.encode(text).tolist()


def get_embedding_model():
    return CustomEmbeddings(EMBEDDING_MODEL)
