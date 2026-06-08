import os
from dotenv import load_dotenv
from dataclasses import dataclass
load_dotenv()

@dataclass
class Settings:
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")
    openai_model: str | None = os.getenv("OPENAI_MODEL", "gpt-4.1-nano")

settings = Settings()