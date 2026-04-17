from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import FakeEmbeddings


BASE_DIR = Path(__file__).resolve().parents[2]
KB_DIR = BASE_DIR / "knowledge_base"

_vectorstore = None


def build_vectorstore():
    global _vectorstore

    if _vectorstore is not None:
        return _vectorstore

    docs = []
    for file_path in KB_DIR.glob("*.md"):
        loader = TextLoader(str(file_path), encoding="utf-8")
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )
    split_docs = splitter.split_documents(docs)

    embeddings = FakeEmbeddings(size=1536)
    _vectorstore = FAISS.from_documents(split_docs, embeddings)
    return _vectorstore


def search_manuals(query: str) -> str:
    vectorstore = build_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    results = retriever.invoke(query)

    if not results:
        return "No relevant manual content found."

    parts = []
    for i, doc in enumerate(results, start=1):
        source = doc.metadata.get("source", "unknown")
        parts.append(f"Source {i}: {source}\n{doc.page_content}")

    return "\n\n".join(parts)
