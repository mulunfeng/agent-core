"""Agent Configuration"""
from dataclasses import dataclass

@dataclass
class AgentConfig:
    name: str
    model: str = "gpt-4"
    max_tokens: int = 4096
    temperature: float = 0.7
