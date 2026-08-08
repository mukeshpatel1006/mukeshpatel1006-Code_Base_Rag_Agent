"""
LangGraph workflow for the Codebase RAG Agent.

Workflow:

START
  ↓
LLM
  ↓
Tool calls?
  ├── YES → Tools → LLM
  │
  └── NO  → END
"""

from typing import Literal

from langchain.messages import SystemMessage

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END,
)

from langgraph.prebuilt import (
    ToolNode,
    tools_condition,
)


# ------------------------------------------------------------
# Build graph
# ------------------------------------------------------------

def build_graph(
    llm_with_tools,
    tools,
    system_prompt: str,
):
    """
    Build and compile the LangGraph agent.
    """

    # --------------------------------------------------------
    # LLM node
    # --------------------------------------------------------

    def call_llm(
        state: MessagesState,
    ):
        """
        Ask the LLM whether to answer directly
        or call a repository tool.
        """

        messages = [
            SystemMessage(
                content=system_prompt
            )
        ] + state["messages"]

        response = llm_with_tools.invoke(
            messages
        )

        return {
            "messages": [
                response
            ]
        }


    # --------------------------------------------------------
    # Tool node
    # --------------------------------------------------------

    tool_node = ToolNode(
        tools,
        handle_tool_errors=True,
    )


    # --------------------------------------------------------
    # Build graph
    # --------------------------------------------------------

    builder = StateGraph(
        MessagesState
    )

    builder.add_node(
        "llm",
        call_llm,
    )

    builder.add_node(
        "tools",
        tool_node,
    )

    builder.add_edge(
        START,
        "llm",
    )

    builder.add_conditional_edges(
        "llm",
        tools_condition,
        {
            "tools": "tools",
            END: END,
        },
    )

    builder.add_edge(
        "tools",
        "llm",
    )

    return builder.compile()