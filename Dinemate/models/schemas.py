
from pydantic import BaseModel, Field
from typing import Literal


class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    price: float = Field(gt=0)

    diet: Literal["vegetarian"]

    spice_level: Literal[
        "mild", "medium", "hot", "none"
    ]

    ingredients: list[str]
    description: str
    available: bool


class RestaurantInfo(BaseModel):
    name: str
    description: str
    opening_hours: dict[str, str]
    table_capacity: int = Field(gt=0)
    address: str
