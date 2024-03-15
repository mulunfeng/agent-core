"""OpenAI Provider"""
import openai

class OpenAIProvider:
    def __init__(self, api_key: str):
        self.client = openai.Client(api_key=api_key)
    
    def chat(self, messages, tools=None):
        return self.client.chat.completions.create(
            model="gpt-4",
            messages=messages,
            tools=tools
        )
