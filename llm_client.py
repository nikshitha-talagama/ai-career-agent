
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(
    Path(__file__).resolve().parent / ".env",
    override=True
)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
    max_retries=5,
    timeout=60.0
)

MODEL = os.environ["OPENROUTER_MODEL"]
