"""Optional standalone ChromaDB helper; not wired as LightRAG's vector backend."""
import os
import chromadb

class ChromaAdapter:
    def __init__(self):
        host = os.getenv("CHROMA_HOST", "localhost")
        port = int(os.getenv("CHROMA_PORT", "8000"))
        collection = os.getenv("CHROMA_COLLECTION", "lightrag_documents")
        self.client = chromadb.HttpClient(host=host, port=port)
        self.collection = self.client.get_or_create_collection(collection)

    def add_text(self, document_id: str, text: str, embedding: list[float]):
        self.collection.upsert(
            ids=[document_id],
            documents=[text],
            embeddings=[embedding],
        )

    def search(self, embedding: list[float], top_k: int = 5):
        return self.collection.query(query_embeddings=[embedding], n_results=top_k)
