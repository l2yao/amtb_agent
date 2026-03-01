"""Tests for the agent."""

import pytest
from amtb_agent.tools import fetch_webpage, search_web


def test_fetch_webpage():
    """Test fetching a webpage."""
    url = "https://www.python.org"
    result = fetch_webpage(url)
    
    assert isinstance(result, str)
    assert len(result) > 0


def test_search_web():
    """Test web search."""
    query = "python programming"
    result = search_web(query)
    
    assert isinstance(result, str)


def test_tools_available():
    """Test that tools are available."""
    from amtb_agent import get_web_tools
    
    tools = get_web_tools()
    assert len(tools) > 0
    assert all(hasattr(tool, 'name') for tool in tools)
