"""Base Agent Implementation"""
class BaseAgent:
    def __init__(self, name: str):
        self.name = name
        self.tools = []
    
    def add_tool(self, tool):
        self.tools.append(tool)
    
    def run(self, prompt: str):
        raise NotImplementedError
