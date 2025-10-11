import os
from dotenv import load_dotenv

# Load .env from project root
load_dotenv()

AZURE_API_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")

if not AZURE_API_KEY or not AZURE_ENDPOINT:
    raise ValueError("Missing Azure API credentials. Please set them in the .env file.")
