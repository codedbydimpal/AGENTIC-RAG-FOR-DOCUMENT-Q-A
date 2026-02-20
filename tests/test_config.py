"""Unit tests for Config"""

import pytest
import os
from src.config.config import Config

def test_config_initialization():
    # Set env var for test
    os.environ["OPENAI_API_KEY"] = "test-key"
    config = Config(OPENAI_API_KEY="test-key")
    assert config.OPENAI_API_KEY == "test-key"
    assert config.CHUNK_SIZE == 500
    assert config.CHUNK_OVERLAP == 50

def test_config_validation():
    os.environ["OPENAI_API_KEY"] = "test-key"
    with pytest.raises(ValueError):
        Config(OPENAI_API_KEY="test", CHUNK_OVERLAP=600, CHUNK_SIZE=500)

def test_config_defaults():
    os.environ["OPENAI_API_KEY"] = "test-key"
    config = Config(OPENAI_API_KEY="test-key")
    assert config.LLM_MODEL == "openai:gpt-4o"
    assert config.TEMPERATURE == 0.0
    assert config.TOP_K_DOCS == 4
