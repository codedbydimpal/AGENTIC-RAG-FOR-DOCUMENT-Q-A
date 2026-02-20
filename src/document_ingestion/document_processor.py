"""Document processing module for loading and splitting documents"""

import logging
from typing import List, Union
from pathlib import Path
from langchain_community.document_loaders import (
    WebBaseLoader,
    PyPDFLoader,
    TextLoader,
    PyPDFDirectoryLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema import Document

logger = logging.getLogger(__name__)

class DocumentProcessor:
    """Handles document loading and processing"""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Initialize document processor
        
        Args:
            chunk_size: Size of text chunks
            chunk_overlap: Overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    def load_from_url(self, url: str) -> List[Document]:
        """Load document(s) from a URL with error handling"""
        try:
            logger.info(f"Loading document from URL: {url}")
            loader = WebBaseLoader(url)
            docs = loader.load()
            logger.info(f"Successfully loaded {len(docs)} documents from {url}")
            return docs
        except Exception as e:
            logger.error(f"Failed to load URL {url}: {str(e)}")
            return []

    def load_from_pdf_dir(self, directory: Union[str, Path]) -> List[Document]:
        """Load documents from all PDFs inside a directory"""
        try:
            logger.info(f"Loading PDFs from directory: {directory}")
            loader = PyPDFDirectoryLoader(str(directory))
            docs = loader.load()
            logger.info(f"Successfully loaded {len(docs)} PDF documents")
            return docs
        except Exception as e:
            logger.error(f"Failed to load PDFs from {directory}: {str(e)}")
            return []

    def load_from_txt(self, file_path: Union[str, Path]) -> List[Document]:
        """Load document(s) from a TXT file"""
        try:
            logger.info(f"Loading TXT file: {file_path}")
            loader = TextLoader(str(file_path), encoding="utf-8")
            docs = loader.load()
            logger.info(f"Successfully loaded TXT file")
            return docs
        except Exception as e:
            logger.error(f"Failed to load TXT file {file_path}: {str(e)}")
            return []

    def load_from_pdf(self, file_path: Union[str, Path]) -> List[Document]:
        """Load document(s) from a PDF file"""
        try:
            logger.info(f"Loading PDF file: {file_path}")
            loader = PyPDFLoader(str(file_path))
            docs = loader.load()
            logger.info(f"Successfully loaded PDF file")
            return docs
        except Exception as e:
            logger.error(f"Failed to load PDF file {file_path}: {str(e)}")
            return []
    
    def load_documents(self, sources: List[str]) -> List[Document]:
        """
        Load documents from URLs, PDF directories, or TXT files with better error handling

        Args:
            sources: List of URLs, PDF folder paths, or TXT file paths

        Returns:
            List of loaded documents
        """
        docs: List[Document] = []
        failed_sources = []
        
        for src in sources:
            try:
                if src.startswith("http://") or src.startswith("https://"):
                    loaded = self.load_from_url(src)
                    if loaded:
                        docs.extend(loaded)
                else:
                    path = Path(src)
                    if path.is_dir():  # PDF directory
                        docs.extend(self.load_from_pdf_dir(path))
                    elif path.suffix.lower() == ".txt":
                        docs.extend(self.load_from_txt(path))
                    elif path.suffix.lower() == ".pdf":
                        docs.extend(self.load_from_pdf(path))
                    else:
                        logger.warning(f"Unsupported file type: {src}")
                        failed_sources.append(src)
            except Exception as e:
                logger.error(f"Error loading {src}: {str(e)}")
                failed_sources.append(src)
        
        if failed_sources:
            logger.warning(f"Failed to load {len(failed_sources)} sources: {failed_sources}")
        
        return docs
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks
        
        Args:
            documents: List of documents to split
            
        Returns:
            List of split documents
        """
        return self.splitter.split_documents(documents)
    
    def process_urls(self, urls: List[str]) -> List[Document]:
        """
        Complete pipeline to load and split documents
        
        Args:
            urls: List of URLs to process
            
        Returns:
            List of processed document chunks
        """
        docs = self.load_documents(urls)
        return self.split_documents(docs)