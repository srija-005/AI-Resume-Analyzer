import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def get_api_key():
    """Retrieve Google API Key from environment or return None."""
    return os.getenv("GOOGLE_API_KEY")

def init_gemini(api_key=None):
    """Configure genai with the provided API key or environment variable."""
    key = api_key or get_api_key()
    if key and key != "YOUR_API_KEY":
        genai.configure(api_key=key)
        return True
    return False

def get_model(model_name="gemini-3.6-flash", api_key=None):
    """Return a GenerativeModel instance for Gemini 3.6 Flash."""
    init_gemini(api_key)
    return genai.GenerativeModel(model_name)



