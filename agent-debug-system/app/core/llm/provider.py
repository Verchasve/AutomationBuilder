import ollama
from typing import List, Dict, Any

class OllamaProvider:
    def __init__(self, model: str = "gemma3:4b"):
        self.model = model

    def chat_with_tools(self, messages: List[Dict[str, Any]], tools: List[Dict[str, Any]]) -> Any:
        try:
            # Gemma 3:4b in this Ollama installation doesn't support the tools keyword natively.
            # So we pass only the messages and rely on the JSON system prompt.
            response = ollama.chat(
                model=self.model,
                messages=messages
            )
            return response.message
        except Exception as e:
            print(f"Error communicating with Ollama: {e}")
            raise e
