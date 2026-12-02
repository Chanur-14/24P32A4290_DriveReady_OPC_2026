
from graph import graph

# Initial booking state
initial_state = {
    "message": "I want to book a bus ticket",
    "reply": ""
}


from langgraph.types import Command

config = {
    "configurable": {
        "thread_id": "booking_101"
    }
}

# Start the workflow
result = graph.invoke(initial_state, config=config)

# Check whether approval is required
if "__interrupt__" in result:
    print("\nBookMate AI is waiting for your approval!")

    decision = input("Approve this booking? (yes/no): ").lower()

    # Resume the paused workflow
    result = graph.invoke(
        Command(resume=decision),
        config=config
    )

print("\nFinal Response:")
print(result["reply"])

print("\nApproval Status:")
print(result["approved"])
