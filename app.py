import os
from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch
from src.embedding import EmbeddingPipeline


# Example usage
if __name__ == "__main__":
    persist_dir = "faiss_store"
    store = FaissVectorStore(persist_dir)

    if not os.listdir(persist_dir):
        docs = load_all_documents("data")
        store.build_from_documents(docs)
        store.load()
    else:
        store.load()

    #print(store.query("What is information security, cyber security and privacy protection?", top_k=3))
    rag_search = RAGSearch()
    query = "What is information security, cyber security and privacy protection?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)