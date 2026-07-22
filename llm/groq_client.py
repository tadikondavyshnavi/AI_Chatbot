import requests
import json
from config.config import get_llm_config
from utils.logger import app_logger

class GroqClient:
    def __init__(self):
        self.config = get_llm_config()
        self.api_key = self.config["api_key"]
        self.model = self.config["model"]
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"

    def generate(self, prompt: str, stream: bool = False):
        """Generates a response from Groq."""
        if not self.api_key:
            app_logger.error("Groq API key not found.")
            return "I apologize, but my AI engine is not properly configured."

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": stream,
            "temperature": self.config.get("temperature", 0.7),
            "max_tokens": self.config.get("max_tokens", 2048)
        }

        try:
            if stream:
                return self._generate_stream(self.base_url, headers, payload)
            else:
                response = requests.post(self.base_url, headers=headers, json=payload, timeout=60)
                response.raise_for_status()
                return response.json()["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            error_details = e.response.text if hasattr(e, 'response') and e.response is not None else ""
            app_logger.error(f"Groq API request failed: {e}. Details: {error_details}")
            return "I apologize, but I am currently unable to process your request due to a connection issue with my AI engine."
        except (KeyError, IndexError) as e:
            app_logger.error(f"Failed to parse Groq response: {e}")
            return "I apologize, but I encountered an error while processing the response."

    def _generate_stream(self, url: str, headers: dict, payload: dict):
        """Generator for streaming responses."""
        try:
            with requests.post(url, headers=headers, json=payload, stream=True, timeout=60) as response:
                response.raise_for_status()
                for line in response.iter_lines():
                    if line:
                        line_text = line.decode("utf-8")
                        if line_text.startswith("data: "):
                            data_str = line_text[6:]
                            if data_str == "[DONE]":
                                break
                            try:
                                chunk = json.loads(data_str)
                                if chunk.get("choices") and len(chunk["choices"]) > 0:
                                    delta = chunk["choices"][0].get("delta", {})
                                    if "content" in delta:
                                        yield delta["content"]
                            except json.JSONDecodeError:
                                continue
        except Exception as e:
            error_details = e.response.text if hasattr(e, 'response') and e.response is not None else ""
            app_logger.error(f"Groq streaming failed: {e}. Details: {error_details}")
            yield " [Error: Connection to AI engine lost.]"

def get_groq_client():
    return GroqClient()
