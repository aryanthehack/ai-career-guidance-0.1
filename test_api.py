from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

# Test the API key
api_key = os.getenv("GEMINI_API_KEY")
print(f"Testing API key: {api_key[:20]}..." if api_key else "No API key found!")

try:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents="Say hello"
    )
    print("✅ API key works!")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"❌ API key failed: {e}")
