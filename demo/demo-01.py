"""PyCharm (With LangChain) — OpenRouter minimal (ตามสไตล์ของเรา) | no main()"""

# ============================================================================
# IMPORTS
# ============================================================================
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import SecretStr

# ============================================================================
# ENVIRONMENT SETUP (load once at module level, fail-fast)
# ============================================================================
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL")

if not OPENROUTER_API_KEY:
    raise RuntimeError("Missing OPENROUTER_API_KEY in .env")
if not OPENROUTER_BASE_URL:
    raise RuntimeError("Missing OPENROUTER_BASE_URL in .env")

# ============================================================================
# LLM + PROMPT + CHAIN
# ============================================================================
llm = ChatOpenAI(
    api_key=SecretStr(OPENROUTER_API_KEY),
    base_url=OPENROUTER_BASE_URL,
    model="google/gemini-3-flash-preview",
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_template(
    "description about {topic} to understand in {word} words"
)

chain = prompt | llm

# ============================================================================
# RUN
# ============================================================================
response = chain.invoke({"topic": "physics", "word": 5})
print(response.content)