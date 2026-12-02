
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt


# 1. Define shared state
class BookingState(TypedDict):
    message: str
    reply: str
    approved : bool


# 2. Booking agent
def booking_agent(state: BookingState):
    return {
        "reply": "Your booking details are ready for approval."
    }


def approval_agent(state: BookingState):

    decision = interrupt(
        "Do you approve this booking?"
    )

    if decision == "yes":
        return {
            "approved": True,
            "reply": "Booking approved! Proceeding to Operations."
        }

    return {
        "approved": False,
        "reply": "Booking rejected. Ticket will not be processed."
    }

def operations_agent(state: BookingState):

    if state["approved"] == True:
        return {
            "reply": "Ticket successfully processed by Operations!"
        }

    return {
        "reply": "Operations stopped. No ticket was saved."
    }

# 4. Create graph builder
builder = StateGraph(BookingState)


# 5. Add nodes
builder.add_node("booking_agent", booking_agent)
builder.add_node("approval_agent", approval_agent)
builder.add_node("operations_agent", operations_agent)

# 6. 
builder.add_edge(START, "booking_agent")
builder.add_edge("booking_agent", "approval_agent")
builder.add_edge("approval_agent", "operations_agent")
builder.add_edge("operations_agent", END)


# 7. Create checkpointer
checkpointer = InMemorySaver()


# 8. Compile graph
graph = builder.compile(
    checkpointer=checkpointer
)
