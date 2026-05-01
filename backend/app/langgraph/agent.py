import json
from typing import Any, Dict, List, Union
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, ToolMessage
from langgraph.graph import END, StateGraph
from langgraph.prebuilt import ToolNode
from langchain_groq import ChatGroq
from app.config import settings
from app.langgraph.tools import INTERACTION_TOOLS


# Initialize LLM
llm = ChatGroq(
    model=settings.LLM_MODEL,
    temperature=settings.LLM_TEMPERATURE,
    max_tokens=settings.LLM_MAX_TOKENS,
    api_key=settings.GROQ_API_KEY,
)

# Bind tools to LLM
llm_with_tools = llm.bind_tools(INTERACTION_TOOLS)


def create_interaction_graph():
    """Create the interaction workflow graph"""
    
    # Define the state
    class AgentState(dict):
        """State for the interaction agent"""
        messages: List[BaseMessage]
        current_interaction: Dict[str, Any] = {}
    
    # Define nodes
    def input_node(state: Dict[str, Any]) -> Dict[str, Any]:
        """Input processing node"""
        return state
    
    def extraction_node(state: Dict[str, Any]) -> Dict[str, Any]:
        """LLM extraction node"""
        messages = state.get("messages", [])
        
        # Call LLM to determine action
        response = llm_with_tools.invoke(messages)
        
        # Add response to messages
        messages.append(response)
        
        return {
            **state,
            "messages": messages,
        }
    
    def tool_node(state: Dict[str, Any]) -> Dict[str, Any]:
        """Tool execution node"""
        messages = state.get("messages", [])
        last_message = messages[-1]
        
        # Check if tool calls are present
        if not hasattr(last_message, "tool_calls") or not last_message.tool_calls:
            return state
        
        # Execute tools
        tool_results = []
        tool_map = {tool.name: tool for tool in INTERACTION_TOOLS}
        
        for tool_call in last_message.tool_calls:
            tool_name = tool_call["name"]
            tool_input = tool_call["args"]
            
            if tool_name in tool_map:
                tool = tool_map[tool_name]
                result = tool.invoke(tool_input)
                
                tool_results.append(
                    ToolMessage(
                        content=json.dumps(result),
                        tool_call_id=tool_call["id"],
                        name=tool_name,
                    )
                )
        
        # Add tool results to messages
        messages.extend(tool_results)
        
        return {
            **state,
            "messages": messages,
        }
    
    def response_node(state: Dict[str, Any]) -> Dict[str, Any]:
        """Final response node"""
        messages = state.get("messages", [])
        
        # Get final response from LLM if needed
        if messages and isinstance(messages[-1], ToolMessage):
            response = llm.invoke(messages)
            messages.append(response)
        
        return {
            **state,
            "messages": messages,
        }
    
    def should_continue(state: Dict[str, Any]) -> str:
        """Determine if we should continue or end"""
        messages = state.get("messages", [])
        
        if not messages:
            return "tool"
        
        last_message = messages[-1]
        
        # If last message has tool calls, process tools
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            return "tool"
        
        # Otherwise, end
        return "end"
    
    # Create graph
    workflow = StateGraph(dict)
    
    # Add nodes
    workflow.add_node("input", input_node)
    workflow.add_node("extraction", extraction_node)
    workflow.add_node("tool", tool_node)
    workflow.add_node("response", response_node)
    
    # Add edges
    workflow.set_entry_point("input")
    
    workflow.add_edge("input", "extraction")
    
    # Conditional edge after extraction
    workflow.add_conditional_edges(
        "extraction",
        should_continue,
        {
            "tool": "tool",
            "end": "response",
        }
    )
    
    # Tool edges
    workflow.add_edge("tool", "extraction")
    
    # Response edges
    workflow.add_edge("response", END)
    
    # Compile the graph
    app = workflow.compile()
    
    return app


# Create the graph
interaction_agent = create_interaction_graph()


def run_interaction_workflow(user_input: str) -> Dict[str, Any]:
    """Run the interaction workflow"""
    
    initial_message = HumanMessage(content=user_input)
    
    initial_state = {
        "messages": [initial_message],
    }
    
    try:
        result = interaction_agent.invoke(initial_state)
        
        messages = result.get("messages", [])
        
        # Extract the final response
        final_response = None
        for message in reversed(messages):
            if isinstance(message, AIMessage):
                final_response = message.content
                break
        
        return {
            "status": "success",
            "response": final_response,
            "message_count": len(messages),
            "all_messages": [
                {
                    "type": type(m).__name__,
                    "content": m.content if hasattr(m, "content") else str(m),
                }
                for m in messages
            ],
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Workflow execution failed: {str(e)}",
        }
