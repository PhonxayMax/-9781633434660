# demo-langchain-01

Minimal LangChain demonstration with OpenRouter API integration.

## Setup

```bash
# Create virtual environment
uv venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
uv pip install -e .
```

## Configuration

Create `.env` file:

```env
OPENROUTER_API_KEY=sk-or-v1-your-api-key-here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1/
```

## Run

```bash
# Windows (with UTF-8 encoding)
PYTHONIOENCODING=utf-8 python demo/demo-01.py
```

## What It Does

Demonstrates LangChain basics:
- Prompt templates with variables
- Chain construction (`prompt | llm`)
- OpenRouter API integration
- Environment-based configuration
