
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from team import BookingState, supervisor
from agents import (
    sales_agent,
    marketing_agent,
    approval_agent,
    operations_agent,
    decline_agent,
    faq_agent
)

builder = StateGraph(BookingState)

# Register agents
builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales_agent)
builder.add_node("marketing", marketing_agent)
builder.add_node("approval", approval_agent)
builder.add_node("operations", operations_agent)
builder.add_node("decline", decline_agent)
builder.add_node("faq", faq_agent)

builder.add_edge(START, "supervisor")

def route_next(state: BookingState):
    return state["next"]

# Conditional routing
builder.add_conditional_edges(
    "supervisor",
    route_next,
    {
        "sales": "sales",
        "marketing": "marketing",
        "approval": "approval",
        "operations": "operations",
        "decline": "decline",
        "faq": "faq",
        "end": END
    }
)

# Return to Supervisor
builder.add_edge("sales", "supervisor")
builder.add_edge("marketing", "supervisor")
builder.add_edge("approval", "supervisor")
builder.add_edge("operations", "supervisor")

# End routes
builder.add_edge("decline", END)
builder.add_edge("faq", END)

checkpointer = InMemorySaver()

graph = builder.compile(checkpointer=checkpointer)
