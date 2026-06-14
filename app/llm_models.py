import os

from dotenv import load_dotenv

load_dotenv()

# Pakai OpenAI langsung — bisa ganti model ke "gpt-4o", "gpt-4o-mini", dll.
model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
