
from langgraph.types import interrupt
from team import BookingState
import json
import os
from uuid import uuid4
from tools import calculate_fare
from tools import calculate_fare, check_availability
from knowledge import search_faq

def sales_agent(state: BookingState):

    booking = state.get("booking", {})

    # Check seat availability
    availability = check_availability.invoke({
        "transport_type": booking["transport_type"],
        "seats": booking["seats"]
    })

    if not availability.startswith("Available"):
        return {
            "reply": f"Sales Agent: {availability}",
            "done": state.get("done", []) + ["sales"]
        }

    # Calculate fare
    fare = calculate_fare.invoke({
        "transport_type": booking["transport_type"],
        "seats": booking["seats"]
    })

    return {
        "fare": fare,
        "reply": f"Sales Agent: {availability} Estimated fare: ₹{fare}.",
        "done": state.get("done", []) + ["sales"]
    }


# 2. Marketing Agent
def marketing_agent(state: BookingState):
    return {
        "post": "Travel with BookMate AI! Book your next journey.",
        "reply": "Marketing Agent: Promotional post created.",
        "done": state.get("done", []) + ["marketing"]
    }


# 3. Approval Agent
def approval_agent(state: BookingState):

    decision = interrupt("Do you approve this booking? (yes/no)")

    if str(decision).lower() == "yes":
        return {
            "approved": True,
            "reply": "Booking approved!",
            "done": state.get("done", []) + ["approval"]
        }

    return {
        "approved": False,
        "reply": "Booking rejected.",
        "done": state.get("done", []) + ["approval"]
    }




def operations_agent(state: BookingState):

    if not state.get("approved", False):
        return {
            "reply": "Operations stopped. Booking not approved.",
            "done": state.get("done", []) + ["operations"]
        }

    # Get booking details
    booking = state.get("booking", {})
    booking["fare"] = state.get("fare", 0)
    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    file_path = "data/bookings.json"

    # Read existing bookings
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            bookings = json.load(file)
    else:
        bookings = []

    # Add booking ID
    booking["booking_id"] = "BM-" + uuid4().hex[:8].upper()

    # Save booking
    bookings.append(booking)

    with open(file_path, "w") as file:
        json.dump(bookings, file, indent=4)

    return {
        "invoice": f"Booking ID: {booking['booking_id']}",
        "reply": "Operations: Booking saved successfully!",
        "done": state.get("done", []) + ["operations"]
    }



# 5. Decline Agent
def decline_agent(state: BookingState):
    return {
        "reply": "BookMate AI: Request cannot be processed.",
        "done": state.get("done", []) + ["decline"]
    }

def faq_agent(state: BookingState):
    question = state.get("message", "")

    answer = search_faq(question)

    return {
        "reply": f"BookMate AI Travel FAQ: {answer}",
        "done": state.get("done", []) + ["faq"]
    }
