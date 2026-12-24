

from agent.state import DineMateState
from services.rag_service import build_retrieved_context


def question_node(state: DineMateState):

    user_message = state["user_message"].strip()

    return {
        "user_message": user_message
    }


def retrieval_node(state: DineMateState):

    user_message = state["user_message"]

    retrieved_context = build_retrieved_context(
        user_message,
        top_k=6
    )

    return {
        "restaurant_context": retrieved_context
    }
