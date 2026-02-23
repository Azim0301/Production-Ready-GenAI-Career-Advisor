import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    MODEL_NAME = "gemini-2.5-flash"
    TEMPERATURE = 0.5
    MAX_OUTPUT_TOKENS = 1024

settings = Settings()