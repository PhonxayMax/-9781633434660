# demo-langchain-01

Minimal LangChain demonstration with OpenRouter API integration.

**Repository**: https://github.com/PhonxayMax/runtime-2026-01-04-a.git

## Installation

```bash
# Clone the repository
git clone https://github.com/PhonxayMax/runtime-2026-01-04-a.git
cd runtime-2026-01-04-a/demo-langchain-01
```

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
