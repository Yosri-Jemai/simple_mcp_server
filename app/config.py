import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

BASE_URL = "https://api.groq.com/openai/v1"

MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are a helpful AI assistant.

You have access to calculator mcp server.

Use it when the user asks you to perform calculations, such as addition, subtraction, multiplication, or division.

Do not use calculator tools for general questions,
explanations, definitions, or conversations.

If no tool is needed, answer directly.
"""