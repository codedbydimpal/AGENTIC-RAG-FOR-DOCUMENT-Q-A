"""Enhanced VectorStore with persistence"""

from pathlib import Path
from typing import List, Optional
import logging
from langchain.schema import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

logger = logging.getLogger(__name__)

class VectorStore:
    """Manages vector store with persistence"""
    
    def __init__(self, persist_dir: str = "data/vectorstore"):
        """
        Initialize VectorStore
        
        Args:
            persist_dir: Directory to persist vector store
        """
        self.embeddings = OpenAIEmbeddings()
        self.vectorstore = None
        self.persist_dir = Path(persist_dir)
        self.persist_dir.mkdir(parents=True, exist_ok=True)
    
    def create_vectorstore(self, documents: List[Document]) -> None:
        """
        Create vector store from documents
        
        Args:
            documents: List of documents to vectorize
        """
        logger.info(f"Creating vector store from {len(documents)} documents")
        self.vectorstore = FAISS.from_documents(documents, self.embeddings)
        logger.info("Vector store created successfully")
    
    def save(self, name: str = "default") -> None:
        """
        Persist vector store to disk
        
        Args:
            name: Name for the saved vector store
        """
        if self.vectorstore:
            save_path = self.persist_dir / name
            self.vectorstore.save_local(str(save_path))
            logger.info(f"Vector store saved to {save_path}")
            print(f"✅ Vector store saved to {save_path}")
        else:
            logger.warning("No vector store to save")
    
    def load(self, name: str = "default") -> bool:
        """
        Load vector store from disk
        
        Args:
            name: Name of the saved vector store
            
        Returns:
            True if loaded successfully, False otherwise
        """
        load_path = self.persist_dir / name
        if load_path.exists():
            try:
                self.vectorstore = FAISS.load_local(
                    str(load_path), 
                    self.embeddings,
                    allow_dangerous_deserialization=True
                )
                logger.info(f"Vector store loaded from {load_path}")
                print(f"✅ Vector store loaded from {load_path}")
                return True
            except Exception as e:
                logger.error(f"Failed to load vector store: {str(e)}")
                return False
        logger.info(f"No saved vector store found at {load_path}")
        return False
    
    def get_retriever(self, k: int = 4):
        """
        Get retriever from vector store
        
        Args:
            k: Number of documents to retrieve
            
        Returns:
            Retriever instance
        """
        if not self.vectorstore:
            raise ValueError("Vector store not initialized. Call create_vectorstore() or load() first.")
        return self.vectorstore.as_retriever(search_kwargs={"k": k})