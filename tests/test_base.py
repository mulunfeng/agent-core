"""Test Base Agent"""
import unittest
from src.agent.base import BaseAgent

class TestBaseAgent(unittest.TestCase):
    def test_init(self):
        agent = BaseAgent("test")
        self.assertEqual(agent.name, "test")
