from backend.gemini_client import GeminiClient
from prompts.career_prompt import get_system_prompt


class ChatService:
    def __init__(self):
        self.client = GeminiClient()
        self.system_prompt = get_system_prompt()

    def generate_reply(self, chat_history):
        """
        chat_history: list of dicts
        [
            {"role": "user", "content": "..."},
            {"role": "assistant", "content": "..."}
        ]
        """

        conversation = self.system_prompt + "\n\n"

        for msg in chat_history:
            role = msg["role"].capitalize()
            content = msg["content"]
            conversation += f"{role}: {content}\n"

        response = self.client.generate_response(conversation)

        return response