from dotenv import load_dotenv
import os
from google import genai

# Load .env explicitly
load_dotenv()

# DEBUG: check if key is loaded
api_key = os.getenv("GOOGLE_API_KEY")
print("API KEY LOADED:", bool(api_key))

client = genai.Client(api_key=api_key)

models = client.models.list()
for m in models:
    print(m.name)
