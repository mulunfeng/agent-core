"""Tool Execution"""
class ToolExecutor:
    def __init__(self):
        self.registry = {}
    
    def register(self, name, func):
        self.registry[name] = func
    
    def execute(self, name, args):
        if name in self.registry:
            return self.registry[name](**args)
        raise ValueError(f"Tool {name} not found")
