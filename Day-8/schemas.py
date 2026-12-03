
from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class Booking(BaseModel):

    passenger_name: str = Field(
        description="Name of the passenger"
    )

    transport_type: Literal["bus", "train", "flight"]

    source: str
    destination: str

    # from datetime import date

    travel_date: date

    seats: int = Field(
        ge=1,
        le=6,
        description="Number of seats"
    )
