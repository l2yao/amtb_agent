# Web References Feature - User Guide

## Overview

The AMTB Agent now includes **web references for all answers**. Every response tracks and displays the sources used to generate the answer, providing transparency and verifiability.

## How It Works

When you ask the agent a question, it:

1. **Searches for information** using available tools (AMTB website, web search, webpage fetch)
2. **Tracks all sources** used during the search
3. **Returns answer with sources** in a structured format

## Response Format

The `run_agent()` function now returns a dictionary:

```python
{
    "answer": "The actual answer to your question...",
    "sources": [
        {
            "type": "webpage",           # or "search"
            "tool": "fetch_webpage",     # which tool was used
            "url": "https://...",        # webpage URL (if applicable)
            "query": "search terms"      # search query (if applicable)
        },
        # ... more sources
    ]
}
```

## Usage Examples

### Simple Usage

```python
from amtb_agent import run_agent
from amtb_agent.utils import format_response_with_sources

response = run_agent("How can I cultivate compassion in my daily life?")
print(format_response_with_sources(response))
```

Output:
```
The Buddhist teaching on compassion emphasizes...

======================================================================
Web References:
----------------------------------------------------------------------
1. AMTB Website Search: "compassion daily practice"
2. Webpage: https://www.amtb.tw/teachings/...
```

### Access Individual Components

```python
response = run_agent("What is the significance of Amitabha Buddha?")

# Get just the answer
answer = response["answer"]

# Get sources
sources = response["sources"]
for source in sources:
    if source["type"] == "webpage":
        print(f"From webpage: {source['url']}")
    elif source["type"] == "search":
        print(f"From {source['tool']}: {source['query']}")
```

### Get Sources Summary

```python
from amtb_agent.utils import get_sources_summary

response = run_agent("Tell me about Venerable Master Chin Kung's teachings")
summary = get_sources_summary(response["sources"])
print(summary)
```

Output:
```
Total sources used: 3
- Webpages fetched: 1
- Web searches: 2
```

## Available Tools and Their Sources

### 1. AMTB Website Search
- **Tool**: `search_amtb_website()`
- **Source Type**: "search"
- **Source URL**: None (searches the homepage)
- **Use**: Primary source for Venerable Master Chin Kung's teachings

### 2. Fetch Webpage
- **Tool**: `fetch_webpage()`
- **Source Type**: "webpage"
- **Source URL**: The fetched URL
- **Use**: Extract specific content from URLs

### 3. General Web Search
- **Tool**: `search_web()`
- **Source Type**: "search"
- **Source URL**: None (uses DuckDuckGo)
- **Use**: General web search when needed

### 4. Extract Text
- **Tool**: `extract_text_from_webpage()`
- **Source Type**: "webpage"
- **Source URL**: The extracted URL
- **Use**: Clean text extraction from webpages

## Why Web References Matter

1. **Transparency**: See exactly where information comes from
2. **Verifiability**: Check sources to verify answers
3. **Trust**: Builds confidence in agent responses
4. **Attribution**: Proper credit to source materials
5. **Buddhist Principles**: Align with AMTB's commitment to authentic teachings

## System Prompt

The agent's system prompt now emphasizes:
> "Always include web references for your answers (sources, URLs, and where information came from)"

This ensures that all responses are grounded in accessible web sources that can be verified.

## Advanced Usage

### Filter Sources by Type

```python
response = run_agent("Your question")

# Get only webpage sources
webpages = [s for s in response["sources"] if s["type"] == "webpage"]

# Get only search sources
searches = [s for s in response["sources"] if s["type"] == "search"]
```

### Create Custom Formatted Output

```python
response = run_agent("Your question")

# Custom formatting with markdown
output = f"## Answer\n\n{response['answer']}\n\n"
output += "## Sources\n\n"

for i, source in enumerate(response["sources"], 1):
    if source["type"] == "webpage":
        output += f"{i}. [{source['url']}]({source['url']})\n"
    elif source["type"] == "search":
        output += f"{i}. Web search for: *{source['query']}*\n"

print(output)
```

## Best Practices

1. **Always display sources** when sharing agent responses
2. **Verify important information** by checking the provided sources
3. **Cite the AMTB website** as the primary authority for Buddhist teachings
4. **Keep sources available** for users who want to learn more
5. **Use formatting utilities** for consistent, professional output

## Troubleshooting

**Issue**: Sources list is empty
- **Cause**: Agent answered without using tools (general knowledge)
- **Solution**: This is normal for simple questions; more complex questions will use more sources

**Issue**: Sources don't match the answer
- **Cause**: Agent may have reasoning over multiple tool calls
- **Solution**: Check the answer content against each source URL individually

**Issue**: AMTB website sources not appearing
- **Cause**: Website may be unreachable or content not available
- **Solution**: Check internet connection and verify https://www.amtb.tw is accessible
