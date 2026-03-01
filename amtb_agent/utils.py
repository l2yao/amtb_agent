"""Utilities for formatting agent responses with sources."""

from typing import Any
import re


def format_response_with_sources(response: dict) -> str:
    """
    Format the agent response with web references and sources.
    
    Args:
        response: Dictionary with 'answer' and 'sources' keys
        
    Returns:
        Formatted string with answer and web references
    """
    answer = response.get("answer", "")
    sources = response.get("sources", [])
    
    # Clean up the answer - remove any extras field or unwanted metadata
    if isinstance(answer, str):
        # Remove "extras" field if present
        answer = re.sub(r'\s*["\']?extras["\']?:\s*\{[^}]*\}\s*', '', answer, flags=re.IGNORECASE)
        # Remove usage metadata
        answer = re.sub(r'\s*["\']?usage["\']?:\s*\{[^}]*\}\s*', '', answer, flags=re.IGNORECASE)
    
    formatted = f"{answer}\n"
    
    if sources:
        formatted += "\n" + "=" * 70
        formatted += "\nWeb References:"
        formatted += "\n" + "-" * 70 + "\n"
        
        unique_sources = []
        seen = set()
        
        for source in sources:
            source_str = str(source)
            if source_str not in seen:
                seen.add(source_str)
                unique_sources.append(source)
        
        for i, source in enumerate(unique_sources, 1):
            if source["type"] == "webpage":
                formatted += f"{i}. Webpage: {source['url']}\n"
            elif source["type"] == "search":
                tool_name = source['tool'].replace('_', ' ').title()
                formatted += f"{i}. {tool_name}: \"{source['query']}\"\n"
    
    return formatted


def get_sources_summary(sources: list) -> str:
    """
    Get a summary of sources used in the response.
    
    Args:
        sources: List of source dictionaries
        
    Returns:
        Summary string of sources
    """
    if not sources:
        return "No web sources used."
    
    summary = f"Total sources used: {len(sources)}\n"
    
    webpage_count = sum(1 for s in sources if s["type"] == "webpage")
    search_count = sum(1 for s in sources if s["type"] == "search")
    
    if webpage_count > 0:
        summary += f"- Webpages fetched: {webpage_count}\n"
    if search_count > 0:
        summary += f"- Web searches: {search_count}\n"
    
    return summary


def clean_answer_text(answer: str) -> str:
    """
    Clean up answer text by removing unwanted metadata and fields.
    
    Args:
        answer: Raw answer text
        
    Returns:
        Cleaned answer text
    """
    if not isinstance(answer, str):
        return str(answer)
    
    # Remove extras field and surrounding whitespace
    answer = re.sub(r'\s*["\']?extras["\']?\s*:\s*\{[^}]*\}\s*', ' ', answer, flags=re.IGNORECASE)
    # Remove usage metadata
    answer = re.sub(r'\s*["\']?usage["\']?\s*:\s*\{[^}]*\}\s*', ' ', answer, flags=re.IGNORECASE)
    # Remove citation metadata
    answer = re.sub(r'\s*["\']?citation["\']?\s*:\s*\{[^}]*\}\s*', ' ', answer, flags=re.IGNORECASE)
    # Clean up multiple spaces
    answer = re.sub(r'\s+', ' ', answer)
    
    return answer.strip()
