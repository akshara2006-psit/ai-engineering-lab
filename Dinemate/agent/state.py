
from typing import TypedDict


class DineMateState(TypedDict):

    user_message: str

    chat_history: list[dict]

    restaurant_context: str

    response: str
