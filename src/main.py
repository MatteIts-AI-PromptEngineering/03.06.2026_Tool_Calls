from src.client.OllamaClient import OllamaClient
from config import *

cli = OllamaClient(
    client_host=OLLAMA_HOST,
    client_model=CLIENT_MODEL,
    top_p=TOP_P,
    temperature=TEMPERATURE
)

print(
    cli.chat(messages=[{"role": "user", "content": "Hello!"}])
)
