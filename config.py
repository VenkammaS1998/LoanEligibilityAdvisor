import os
from dotenv import load_dotenv
load_dotenv()

HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")
if not HUGGINGFACEHUB_API_TOKEN:
    # do NOT raise here; we allow the app to start but chains will raise with a helpful message
    HUGGINGFACEHUB_API_TOKEN = None
