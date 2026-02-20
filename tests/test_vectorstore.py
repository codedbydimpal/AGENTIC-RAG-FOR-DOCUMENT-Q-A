"""Unit tests for VectorStore"""

import pytest
from langchain.schema import Document
from src.vectorstore.vectorstore import VectorStore

@pytest.fixture
def sample_docs():
    return [
        Document(page_content="Machine learning is a subset of AI"),
        Document(page_content="Deep learning uses neural networks"),
    ]

def test_create_vectorstore(sample_docs):
    vs = VectorStore()
    vs.create_vectorstore(sample_docs)
    assert vs.vectorstore is not None

def test_retriever(sample_docs):
    vs = VectorStore()
    vs.create_vectorstore(sample_docs)
    retriever = vs.get_retriever()
    results = retriever.invoke("What is machine learning?")
    assert len(results) > 0

def test_save_and_load(sample_docs, tmp_path):
    vs = VectorStore(persist_dir=str(tmp_path))
    vs.create_vectorstore(sample_docs)
    vs.save("test")
    
    vs2 = VectorStore(persist_dir=str(tmp_path))
    loaded = vs2.load("test")
    assert loaded is True
    assert vs2.vectorstore is not None
