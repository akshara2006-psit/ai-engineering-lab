
import streamlit as st
from services.llm_service import generate_response
from services.restaurant_service import (
    get_menu,
    get_vegetarian_dishes,
    get_menu_by_category,
    load_restaurant_info
)
from services.vector_db_service import setup_vector_database
from services.rag_service import build_retrieved_context
from services.context_service import build_restaurant_context

st.set_page_config(
    page_title="DineMate | The Spice Garden",
    page_icon="🍽️",
    layout="wide"
)
@st.cache_resource
def initialize_database():
    setup_vector_database()
    return True


initialize_database()

restaurant = load_restaurant_info()
menu = get_menu()


st.title("🍽️ DineMate")
st.subheader(restaurant.name)

st.write(restaurant.description)

st.divider()


# Sidebar
st.sidebar.title("Restaurant Menu")

page = st.sidebar.radio(
    "Choose an option",
    [
        "Explore Menu",
        "Vegetarian Dishes",
        "Restaurant Information"
    ]
)


if page == "Explore Menu":

    st.header("Explore Our Menu")

    categories = sorted(
        set(item.category for item in menu)
    )

    selected_category = st.selectbox(
        "Select Category",
        ["All"] + categories
    )

    if selected_category == "All":
        filtered_menu = menu
    else:
        filtered_menu = get_menu_by_category(
            selected_category
        )

    for item in filtered_menu:

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.subheader(item.name)
                st.write(item.description)

                st.caption(
                    "Ingredients: "
                    + ", ".join(item.ingredients)
                )

                st.write(
                    f"Diet: {item.diet} | "
                    f"Spice: {item.spice_level}"
                )

            with col2:
                st.subheader(f"₹{item.price:.0f}")

                if item.available:
                    st.success("Available")
                else:
                    st.error("Unavailable")


elif page == "Vegetarian Dishes":

    st.header("Vegetarian Dishes")

    for item in get_vegetarian_dishes():

        st.write(f"### {item.name}")
        st.write(item.description)
        st.write(f"Price: ₹{item.price:.0f}")
        st.divider()


elif page == "Restaurant Information":

    st.header("About Our Restaurant")

    st.write(f"**Address:** {restaurant.address}")

    st.write(
        f"**Table Capacity:** {restaurant.table_capacity}"
    )

    st.subheader("Opening Hours")

    for day, hours in restaurant.opening_hours.items():
        st.write(f"**{day}:** {hours}")


st.divider()

st.header("💬 Chat with DineMate")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Get customer input
user_input = st.chat_input(
    "Ask anything about our restaurant..."
)

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):

        with st.spinner("DineMate is thinking..."):

            try:
                retrieved_context = build_retrieved_context(
    user_input,
    top_k=6
)

                answer = generate_response(
    user_input,
    retrieved_context,
    st.session_state.messages[:-1]
)



                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
