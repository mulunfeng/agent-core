"""Agent Exceptions"""

class AgentError(Exception):
    pass

class ToolExecutionError(AgentError):
    pass

class MaxTokensError(AgentError):
    pass
