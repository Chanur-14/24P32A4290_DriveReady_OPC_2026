
from typing import TypedDict

class BookingState(TypedDict, total=False):
    message: str
    reply: str
    booking: dict
    approved: bool
    invoice: str
    post: str
    done: list[str]
    next: str
    fare: int


def supervisor(state: BookingState):

    message = state.get("message", "").lower()
    done = state.get("done", [])

    if "operations" in done or "marketing" in done:
        next_agent = "end"

    elif "approval" in done:
        if state.get("approved", False):
            next_agent = "operations"
        else:
            next_agent = "decline"

    elif "sales" in done:
        next_agent = "approval"

    elif any(word in message for word in [
        "promotional", "advertisement", "marketing", "offer post"
    ]):
        next_agent = "marketing"

    elif any(word in message for word in [
        "travel", "document", "id", "baggage",
        "luggage", "refund", "cancellation", "pnr"
    ]):
        next_agent = "faq"

    elif any(word in message for word in [
        "bus", "train", "flight", "ticket", "booking"
    ]):
        next_agent = "sales"

    else:
        next_agent = "decline"

    return {"next": next_agent}
