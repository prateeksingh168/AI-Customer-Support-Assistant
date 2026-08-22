import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(model_name: str | None = None, temperature: float = 0.3):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY missing in ai/.env")
    if model_name is None:
        model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    print(f"Using Groq model: {model_name}")
    return ChatGroq(model=model_name, temperature=temperature, groq_api_key=api_key, max_tokens=1024)