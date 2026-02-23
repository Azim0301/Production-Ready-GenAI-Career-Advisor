from google import genai
from google.genai import types
from config.settings import settings
from utils.logger import get_logger

logger = get_logger()


class GeminiClient:
    def __init__(self):
        try:
            self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
            self.model_name = settings.MODEL_NAME
            logger.info("Gemini client initialized successfully.")
        except Exception as e:
            logger.error(f"Initialization Error: {str(e)}")
            raise

    def generate_response(self, prompt: str):
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=settings.TEMPERATURE,
                    max_output_tokens=settings.MAX_OUTPUT_TOKENS,
                ),
            )

            return response.text

        except Exception as e:
            logger.error(f"Gemini API Error: {str(e)}")
            raise e