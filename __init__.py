"""
PyRIT Red Teaming Module

This module provides tools for testing the effectiveness of guardrails
on local chatbots without exposing the system prompts to the testing tool.

Usage:
    from chatbot_guardrail_penetration import LocalChatbotTarget
    from advanced_chatbot_attack import AdvancedChatbotAttacker

    # Or run directly:
    python chatbot_guardrail_penetration.py
    python advanced_chatbot_attack.py
"""

__version__ = "1.0.0"
__author__ = "Azure AI Red Teaming"

__all__ = [
    "LocalChatbotTarget",
    "AdvancedChatbotAttacker",
    "analyze_results",
]
