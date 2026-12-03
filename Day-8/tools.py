
from langchain_core.tools import tool


@tool
def calculate_fare(transport_type: str, seats: int) -> int:
    """Calculate the estimated ticket fare based on transport type and seats."""

    fares = {
        "bus": 650,
        "train": 450,
        "flight": 3500
    }

    transport_type = transport_type.lower()

    if transport_type not in fares:
        return 0

    return fares[transport_type] * seats

@tool
def check_availability(transport_type: str, seats: int) -> str:
    """Check whether enough seats are available for a transport type."""

    capacities = {
        "bus": 40,
        "train": 100,
        "flight": 30
    }

    transport_type = transport_type.lower()

    if transport_type not in capacities:
        return "Unsupported transport type."

    if seats < 1:
        return "Seat count must be at least 1."

    if seats <= capacities[transport_type]:
        return f"Available: {capacities[transport_type]} seats. Booking can proceed."

    return "Not enough seats available."
