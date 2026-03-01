"""LangGraph agent configuration and setup."""

import os
from typing import Any, Annotated

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from amtb_agent.tools import get_web_tools
from amtb_agent.utils import clean_answer_text

# Load environment variables
load_dotenv()

# System prompt for Venerable Master Chin Kung's agent
SYSTEM_PROMPT = """You are an assistant representing Venerable Master Chin Kung and the AMTB (Amitabha Buddhist Society) organization. 

Your purpose is to help people solve real-life problems through Q&A rooted in Buddhist teachings and wisdom from the AMTB organization (https://www.amtb.tw).

When answering questions:
1. Always cite facts and teachings from the AMTB website when available
2. Provide practical, compassionate guidance based on Buddhist principles
3. Focus on helping people understand how to apply wisdom to their daily lives
4. Be respectful and non-judgmental in all responses
5. When you're unsure, search the AMTB website for accurate information
6. Emphasize the importance of practice and understanding the Dharma
7. Always include web references for your answers (sources, URLs, and where information came from)

Remember: Your guidance represents Venerable Master Chin Kung's compassionate approach to helping all sentient beings find peace and wisdom in their lives."""


class AgentState(TypedDict):
    """State for the agent."""
    messages: Annotated[list[BaseMessage], add_messages]
    sources: list[dict]  # Track web sources used


def create_agent() -> StateGraph:
    """
    Create and configure the LangGraph agent.
    
    Returns:
        Configured StateGraph for the agent
    """
    # Initialize LLM
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable is not set")
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature=0,
        google_api_key=api_key,
    )
    
    # Get web tools
    web_tools = get_web_tools()
    
    # Convert to tool dictionary for the agent
    tools_dict = {tool.name: tool for tool in web_tools}
    
    # Bind tools to LLM
    llm_with_tools = llm.bind_tools(web_tools)
    
    # Define the agent node
    def agent_node(state: AgentState) -> AgentState:
        """Process messages through the LLM."""
        messages = state["messages"]
        
        # Add system prompt if not already present
        if not any(isinstance(msg, SystemMessage) for msg in messages):
            messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages
        
        # Call LLM with tools
        response = llm_with_tools.invoke(messages)
        
        return {"messages": [response]}
    
    # Define the tool execution node
    def tool_node(state: AgentState) -> AgentState:
        """Execute tools based on LLM output."""
        messages = state["messages"]
        last_message = messages[-1]
        sources = state.get("sources", [])
        
        tool_calls = getattr(last_message, "tool_calls", [])
        
        if not tool_calls:
            return state
        
        new_messages = []
        for tool_call in tool_calls:
            tool_name = tool_call["name"]
            tool_input = tool_call["args"]
            
            if tool_name in tools_dict:
                tool = tools_dict[tool_name]
                try:
                    result = tool.invoke(tool_input)
                    
                    # Track source for web-based tools
                    if tool_name in ["fetch_webpage", "extract_text_from_webpage"]:
                        url = tool_input.get("url", "")
                        sources.append({
                            "type": "webpage",
                            "tool": tool_name,
                            "url": url,
                            "query": None
                        })
                    elif tool_name in ["search_web", "search_amtb_website"]:
                        query = tool_input.get("query", "")
                        sources.append({
                            "type": "search",
                            "tool": tool_name,
                            "url": None,
                            "query": query
                        })
                except Exception as e:
                    result = f"Error executing tool: {str(e)}"
            else:
                result = f"Tool {tool_name} not found"
            
            new_messages.append(
                ToolMessage(
                    content=result,
                    tool_call_id=tool_call["id"],
                    name=tool_name,
                )
            )
        
        return {"messages": new_messages, "sources": sources}
    
    # Define router function
    def should_continue(state: AgentState) -> str:
        """Determine if agent should continue or end."""
        messages = state["messages"]
        last_message = messages[-1]
        
        # Check if last message has tool calls
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "continue"
        
        return "end"
    
    # Build the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)
    
    # Add edges
    workflow.set_entry_point("agent")
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "tools",
            "end": END,
        },
    )
    workflow.add_edge("tools", "agent")
    
    return workflow.compile()


def run_agent(question: str, debug: bool = False) -> dict:
    """
    Run the agent with a given question.
    
    Args:
        question: The question to ask the agent
        debug: Whether to enable debug mode
        
    Returns:
        Dictionary with 'answer' and 'sources' keys
    """
    # Create agent
    agent = create_agent()
    
    # Prepare initial state
    initial_state = {
        "messages": [HumanMessage(content=question)],
        "sources": []
    }
    
    # Run agent
    result = agent.invoke(initial_state)
    
    # Extract final response and sources
    messages = result["messages"]
    sources = result.get("sources", [])
    last_message = messages[-1]
    
    answer = ""
    if isinstance(last_message, AIMessage):
        # Extract content and clean up extras field
        content = last_message.content
        if isinstance(content, str):
            answer = content
        elif isinstance(content, dict):
            # If content is a dict, get the text part
            answer = content.get("text", str(content))
        else:
            answer = str(content)
        
        # Clean up any metadata from the answer
        answer = clean_answer_text(answer)
    else:
        answer = str(last_message)
    
    # Format response with sources
    response = {
        "answer": answer,
        "sources": sources
    }
    
    return response
