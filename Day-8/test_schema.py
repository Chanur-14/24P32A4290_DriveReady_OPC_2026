
from schemas import Booking

booking = Booking(
    passenger_name="Rahul",
    transport_type="bus",
    source="Rajahmundry",
    destination="Hyderabad",
    travel_date="2026-12-10",
    seats=2
)

print(booking)
print(booking.model_dump())
print(booking.model_dump_json(indent=4))