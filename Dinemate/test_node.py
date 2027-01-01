
from agent.nodes import question_node

state = {
    "user_message": "  What is the price of Paneer Tikka?  ",
    "chat_history": [],
    "restaurant_context": "",
    "response": ""
}

result = question_node(state)

print(result)
