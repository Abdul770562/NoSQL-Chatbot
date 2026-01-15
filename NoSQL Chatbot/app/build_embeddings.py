from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from mongodb_client import get_collection

def build_embeddings():
    collection = get_collection()
    docs = list(collection.find({}, {"title": 1, "content": 1}))

    texts = [
        f"{doc.get('title', '')}\n{doc.get('content', '')}"
        for doc in docs
    ]

    metadatas = [{"mongo_id": str(doc["_id"])} for doc in docs]

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectordb = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        persist_directory="./mongo_text_vectors"
    )

    vectordb.persist()
    print("✅ Embeddings created from MongoDB text")

if __name__ == "__main__":
    build_embeddings()
