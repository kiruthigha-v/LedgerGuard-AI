import os
from dotenv import load_dotenv
from google import genai

# 1. Load the secret GEMINI_API_KEY from your .env file
load_dotenv()

# 2. Connect to Google's Gemini REST API
client = genai.Client()

# 3. Send a quick accounting test prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="In one short sentence, explain what double-entry bookkeeping is."
)

print("\n--- GEMINI API RESPONSE ---")
print(response.text)
