"""Message Handling"""
from dataclasses import dataclass
from typing import Optional

@dataclass
class Message:
    role: str
    content: str
    tool_calls: Optional[list] = None
