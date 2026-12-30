# TODO: Create Booking model
# Fields:
# - user_id: int
# - room_id: int
# - nights: int (must be >=1)
# - rate_per_night: float
# Also, add computed field: total_amount = nights * rate_per_night

from pydantic import BaseModel, computed_field, Field

class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(
        ...,
        ge=1
    )
    rate_per_night: float

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night

demo_data = {
    "user_id": 101,
    "room_id": 202,
    "nights": 3,
    "rate_per_night": 5000
}

bk = Booking(**demo_data)
print(bk.model_dump_json())