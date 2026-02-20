"""Enhanced configuration with validation"""

import os
from typing import Optional, List
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field, field_validator

load_dotenv()

class Config(BaseModel):
    """Validated configuration class"""
    
    # API Keys
    OPENAI_API_KEY: str = Field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    
    # Model Configuration
    LLM_MODEL: str = Field(default="openai:gpt-4o")
    TEMPERATURE: float = Field(default=0.0, ge=0.0, le=2.0)
    
    # Document Processing
    CHUNK_SIZE: int = Field(default=500, ge=100, le=2000)
    CHUNK_OVERLAP: int = Field(default=50, ge=0, le=500)
    
    # Retrieval
    TOP_K_DOCS: int = Field(default=4, ge=1, le=20)
    
    # Default URLs
    DEFAULT_URLS: List[str] = Field(default=[
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/"
    ])
    
    class Config:
        arbitrary_types_allowed = True
    
    @field_validator("OPENAI_API_KEY")
    @classmethod
    def validate_api_key(cls, v):
        if not v:
            raise ValueError("OPENAI_API_KEY must be set in environment variables")
        return v
    
    @field_validator("CHUNK_OVERLAP")
    @classmethod
    def validate_overlap(cls, v, info):
        chunk_size = info.data.get("CHUNK_SIZE", 500)
        if v >= chunk_size:
            raise ValueError(f"CHUNK_OVERLAP ({v}) must be less than CHUNK_SIZE ({chunk_size})")
        return v
    
    def get_llm(self):
        """Initialize and return the LLM model"""
        os.environ["OPENAI_API_KEY"] = self.OPENAI_API_KEY
        return init_chat_model(self.LLM_MODEL, temperature=self.TEMPERATURE)

# Singleton instance
config = Config()