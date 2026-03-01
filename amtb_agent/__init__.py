"""AMTB Agent - A LangGraph-based web browser agent for Q&A.

The agent returns responses with web references/sources for all answers.
"""

__version__ = "0.2.0"
__author__ = "AMTB"

from amtb_agent.agent import create_agent, run_agent
from amtb_agent.tools import get_web_tools

__all__ = ["create_agent", "run_agent", "get_web_tools"]
