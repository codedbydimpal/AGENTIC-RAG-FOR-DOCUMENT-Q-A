# Contributing to Document RAG System

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## 🚀 Getting Started

### Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/YOUR_USERNAME/document-rag.git
   cd document-rag
   ```

2. **Set Up Environment**
   ```bash
   # Using uv (recommended)
   pip install uv
   uv sync
   
   # Or using pip
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e ".[dev]"
   ```

3. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

4. **Install Pre-commit Hooks**
   ```bash
   pre-commit install
   ```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src/ --cov-report=term --cov-report=html

# Run specific test
pytest tests/test_config.py::test_config_initialization -v

# Run tests in parallel
pytest tests/ -v -n auto
```

### Writing Tests

- Place tests in the `tests/` directory
- Name test files as `test_*.py`
- Name test functions as `test_*`
- Use fixtures for common setup
- Aim for >80% code coverage

Example test:

```python
import pytest
from src.config.config import Config

@pytest.fixture
def test_config():
    return Config(OPENAI_API_KEY="test-key")

def test_config_initialization(test_config):
    assert test_config.CHUNK_SIZE == 500
    assert test_config.CHUNK_OVERLAP == 50
```

## 💻 Code Style

### Python Style Guidelines

We follow PEP 8 with some modifications:

- **Line Length**: 100 characters max
- **Imports**: Use `isort` for organizing
- **Formatting**: Use `black` for code formatting
- **Type Hints**: Use type hints where appropriate
- **Docstrings**: Use Google-style docstrings

### Code Quality Tools

```bash
# Format code
black src/ tests/
isort src/ tests/

# Lint code
ruff check src/ tests/ --fix

# Type checking
mypy src/ --ignore-missing-imports

# Run all checks
pre-commit run --all-files
```

### Example Code

```python
"""Module docstring describing the purpose"""

import logging
from typing import List, Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class MyClass:
    """Class docstring describing the class
    
    Args:
        param1: Description of param1
        param2: Description of param2
    """
    
    def __init__(self, param1: str, param2: int = 10):
        self.param1 = param1
        self.param2 = param2
    
    def my_method(self, input_data: List[str]) -> Optional[str]:
        """Method docstring describing what it does
        
        Args:
            input_data: Description of input_data
            
        Returns:
            Description of return value
            
        Raises:
            ValueError: When input_data is empty
        """
        if not input_data:
            raise ValueError("input_data cannot be empty")
        
        logger.info(f"Processing {len(input_data)} items")
        return input_data[0]
```

## 📝 Commit Guidelines

### Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**

```
feat: Add vector store persistence functionality

- Implement save() method for FAISS storage
- Add load() method with error handling
- Update tests for persistence

Closes #123
```

```
fix: Correct path bug in document processor

Changed Path("data") to Path(src) to use actual source path
instead of hardcoded "data" directory.

Fixes #456
```

## 🔀 Pull Request Process

### Before Submitting

1. ✅ Update your fork with the latest changes from main
2. ✅ Create a new branch for your changes
3. ✅ Write tests for new functionality
4. ✅ Ensure all tests pass
5. ✅ Run code quality checks
6. ✅ Update documentation if needed
7. ✅ Commit with descriptive messages

### Submitting a PR

1. **Create Pull Request**
   - Use a clear, descriptive title
   - Reference related issues
   - Describe changes and motivation
   - Include screenshots for UI changes

2. **PR Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Breaking change
   - [ ] Documentation update
   
   ## Testing
   - [ ] All tests pass
   - [ ] Added new tests for changes
   - [ ] Manual testing completed
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Documentation updated
   - [ ] No breaking changes
   - [ ] Changelog updated (if applicable)
   
   ## Related Issues
   Closes #123
   ```

3. **Review Process**
   - Address reviewer feedback
   - Keep PR focused and small
   - Ensure CI passes
   - Squash commits if requested

## 🐛 Reporting Bugs

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Actual behavior**
What actually happened.

**Screenshots**
If applicable, add screenshots.

**Environment:**
 - OS: [e.g. Ubuntu 22.04]
 - Python version: [e.g. 3.13]
 - Package versions: [e.g. langchain==0.3.27]

**Additional context**
Any other relevant information.
```

## 💡 Feature Requests

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
Other solutions you've thought about.

**Additional context**
Any other relevant information.
```

## 📚 Documentation

### Documentation Standards

- Use clear, concise language
- Include code examples
- Keep documentation up-to-date with code
- Use proper markdown formatting
- Add docstrings to all public APIs

### Building Documentation

```bash
# Generate API documentation
pdoc --html src/ -o docs/

# View documentation
python -m http.server -d docs/
```

## 🔒 Security

### Reporting Security Issues

**DO NOT** open public issues for security vulnerabilities.

Instead, email security concerns to: [maintainer email]

Include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

## 📋 Development Workflow

### Typical Workflow

1. **Pick an Issue**
   - Check existing issues
   - Comment that you're working on it
   - Ask questions if unclear

2. **Create Branch**
   ```bash
   git checkout -b feature/my-feature
   # or
   git checkout -b fix/my-bugfix
   ```

3. **Make Changes**
   - Write code
   - Add tests
   - Update documentation

4. **Test Locally**
   ```bash
   pytest tests/ -v
   black src/ tests/
   ruff check src/ tests/
   ```

5. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add new feature"
   ```

6. **Push and Create PR**
   ```bash
   git push origin feature/my-feature
   # Then create PR on GitHub
   ```

## 🤔 Questions?

- Check existing documentation
- Search closed issues
- Ask in discussions
- Open a new issue

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

Thank you for contributing! 🎉
