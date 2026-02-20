"""Unit tests for DocumentProcessor"""

import pytest
from pathlib import Path
from src.document_ingestion.document_processor import DocumentProcessor

@pytest.fixture
def processor():
    return DocumentProcessor(chunk_size=100, chunk_overlap=10)

def test_initialization(processor):
    assert processor.chunk_size == 100
    assert processor.chunk_overlap == 10

def test_load_from_url(processor):
    url = "https://lilianweng.github.io/posts/2023-06-23-agent/"
    docs = processor.load_from_url(url)
    assert len(docs) > 0
    assert docs[0].page_content

def test_split_documents(processor):
    from langchain.schema import Document
    docs = [Document(page_content="a" * 1000)]
    chunks = processor.split_documents(docs)
    assert len(chunks) > 1

def test_load_invalid_url(processor):
    docs = processor.load_from_url("https://invalid-url-that-does-not-exist.com")
    assert len(docs) == 0  # Should return empty list on error

def test_load_documents_mixed_sources(processor):
    sources = [
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "data"  # PDF directory if exists
    ]
    docs = processor.load_documents(sources)
    assert isinstance(docs, list)
