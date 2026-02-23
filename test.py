from backend.gemini_client import GeminiClient

client = GeminiClient()

response = client.generate_response("Give me career advice for a BCA student who wants to become an AI Engineer.")
print(response)