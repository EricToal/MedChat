from typing import List, Dict
from config.settings import OLLAMA_MODEL

def call_ollama(messages: List[Dict[str, str]]) -> str:
    import ollama
    resp = ollama.chat(model=OLLAMA_MODEL, messages=messages)
    return resp["message"]["content"]



