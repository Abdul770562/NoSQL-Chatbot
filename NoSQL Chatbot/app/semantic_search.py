from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def semantic_search(query: str, k: int = 5):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectordb = Chroma(
        persist_directory="./mongo_text_vectors",
        embedding_function=embeddings
    )

    return vectordb.similarity_search(query, k=k)

