from pydantic import BaseModel, Field
from typing import Literal, Optional

class Budget(BaseModel):
    amount: Optional[float] = None
    currency: Optional[str] = Field(None, description="ISO code, e.g. GBP")
    basis: Optional[Literal["per_person", "total"]] = None


class BookingRequest(BaseModel):
    customer_name: Optional[str] = None
    trip_type: Literal["cruise", "package_holiday", "flight", "hotel", "other", "unknown"] = "unknown"
    destinations: list[str] = []
    departure_location: Optional[str] = None
    depart_date: Optional[str] = Field(None, description="YYYY-MM-DD")
    return_date: Optional[str] = Field(None, description="YYYY-MM-DD")
    duration_nights: Optional[int] = None
    dates_flexible: Optional[bool] = None
    adults: Optional[int] = None
    children: Optional[int] = None
    child_ages: list[int] = []
    budget: Budget = Budget()
    preferences: list[str] = Field([], description="e.g. balcony cabin, all-inclusive")
    special_requirements: list[str] = Field([], description="accessibility, dietary, medical")
    missing_info: list[str] = Field([], description="details an agent must ask the customer for")