
from graph import graph
from langgraph.types import Command
from schemas import Booking
import logging

logging.basicConfig(
    filename="team.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("\n===== BOOKMATE AI =====")

message = input("What can I help you with? ")

faq_words = [
    "travel", "document", "id", "baggage",
    "luggage", "refund", "cancellation", "pnr"
]

is_faq = any(word in message.lower() for word in faq_words)

initial_state = {
    "message": message,
    "reply": "",
    "approved": False,
    "done": []
}

# Collect booking details only for booking requests
if not is_faq and any(word in message.lower() for word in [
    "bus", "train", "flight", "ticket", "booking"
]) and not any(word in message.lower() for word in [
    "promotional", "advertisement", "marketing", "offer post"
]):

    try:
        booking = Booking(
            passenger_name=input("Passenger name: "),
            transport_type=input("Transport (bus/train/flight): ").lower(),
            source=input("From: "),
            destination=input("To: "),
            travel_date=input("Travel date (YYYY-MM-DD): "),
            seats=int(input("Number of seats: "))
        )

        initial_state["booking"] = booking.model_dump(mode="json")

    except Exception as e:
        print("\nInvalid booking details:")
        print(e)
        raise SystemExit

config = {
    "configurable": {
        "thread_id": "bookmate_" + str(__import__("uuid").uuid4())
    },
    "recursion_limit": 10
}

result = graph.invoke(initial_state, config=config)

if result.get("__interrupt__"):
    print("\nBookMate AI needs your approval!")
    decision = input("Approve this booking? (yes/no): ").strip().lower()

    result = graph.invoke(
        Command(resume=decision),
        config=config
    )

print("\n========== BOOKMATE AI ==========")
print("Response:", result.get("reply"))
print("Approval:", result.get("approved", "Not required"))
print("Booking:", result.get("booking", "Not applicable"))
print("Completed agents:", result.get("done", []))
print("Invoice:", result.get("invoice", "Not generated"))

if result.get("fare") is not None:
    print("Estimated Fare: ₹", result["fare"])

print("=================================")

logging.info("Completed agents: %s", result.get("done", []))
logging.info("Final response: %s", result.get("reply"))
