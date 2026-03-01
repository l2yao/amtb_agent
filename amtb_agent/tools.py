"""Web browser tools for the agent."""

from typing import Any

import requests
from bs4 import BeautifulSoup
from langchain.tools import tool


@tool
def fetch_webpage(url: str) -> str:
    """
    Fetch the content of a webpage.
    
    Args:
        url: The URL of the webpage to fetch
        
    Returns:
        The text content of the webpage
    """
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = "\n".join(chunk for chunk in chunks if chunk)
        
        return text[:5000]  # Limit to 5000 characters
    except Exception as e:
        return f"Error fetching webpage: {str(e)}"


@tool
def search_web(query: str) -> str:
    """
    Search the web for information.
    
    Args:
        query: The search query
        
    Returns:
        Search results as text
    """
    try:
        # Using DuckDuckGo HTML endpoint for search
        url = f"https://html.duckduckgo.com/?q={query}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, "html.parser")
        results = []
        
        # Extract search results
        for result in soup.find_all("div", class_="result"):
            title_elem = result.find("a", class_="result__url")
            snippet_elem = result.find("a", class_="result__snippet")
            
            if title_elem and snippet_elem:
                title = title_elem.get_text(strip=True)
                snippet = snippet_elem.get_text(strip=True)
                results.append(f"Title: {title}\nSnippet: {snippet}\n")
        
        return "\n".join(results[:5]) if results else "No results found"
    except Exception as e:
        return f"Error searching web: {str(e)}"


@tool
def search_amtb_website(query: str) -> str:
    """
    Search the AMTB (Amitabha Buddhist Society) website for teachings and information.
    
    This tool searches specifically on https://www.amtb.tw for information related to 
    Venerable Master Chin Kung's teachings and AMTB organization resources.
    
    Args:
        query: The search query or topic to find on AMTB website
        
    Returns:
        Information found on AMTB website
    """
    try:
        # Search for query on AMTB website
        search_url = f"https://www.amtb.tw/#/home"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        # Try to fetch the AMTB homepage
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = "\n".join(chunk for chunk in chunks if chunk)
        
        # Search for query in the text
        if query.lower() in text.lower():
            # Find context around the query
            start_idx = text.lower().find(query.lower())
            context_start = max(0, start_idx - 200)
            context_end = min(len(text), start_idx + 500)
            return f"Found on AMTB website:\n{text[context_start:context_end]}"
        else:
            return f"AMTB website content retrieved. Search for '{query}' in: {text[:2000]}..."
            
    except Exception as e:
        return f"Error searching AMTB website: {str(e)}"


@tool
def extract_text_from_webpage(url: str) -> str:
    """
    Extract clean text from a webpage for analysis.
    
    Args:
        url: The URL of the webpage
        
    Returns:
        Extracted text content
    """
    return fetch_webpage(url)


def get_web_tools() -> list[Any]:
    """Get all available web tools including AMTB-specific search."""
    return [search_amtb_website, fetch_webpage, search_web, extract_text_from_webpage]
