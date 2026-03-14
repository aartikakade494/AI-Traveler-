import os

from dotenv import load_dotenv

# Load environment variables from .env (if present)
load_dotenv()

# NOTE: For production use, it's better to load these from environment variables
# or a secrets manager instead of hard-coding them.

SERPAPI_KEY = os.getenv("SERPAPI_KEY", "")

# Gemini is no longer used; we now rely on Hugging Face.
# Keep GOOGLE_API_KEY only if you still use it elsewhere.
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Hugging Face token (create one at https://huggingface.co/settings/tokens)
HF_TOKEN = os.getenv("HF_TOKEN", "")

if GOOGLE_API_KEY:
    os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

if HF_TOKEN:
    os.environ["HF_TOKEN"] = HF_TOKEN



