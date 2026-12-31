
from services.restaurant_service import (
    get_menu,
    load_restaurant_info
)


def build_restaurant_context():

    restaurant = load_restaurant_info()
    menu = get_menu()

    context = f"""
    RESTAURANT INFORMATION

    Name: {restaurant.name}
    Description: {restaurant.description}
    Address: {restaurant.address}

    OPENING HOURS
    """

    for day, hours in restaurant.opening_hours.items():
        context += f"\n{day}: {hours}"

    context += "\n\nVEGETARIAN MENU\n"

    for item in menu:

        context += f"""
        Dish: {item.name}
        Category: {item.category}
        Price: Rs. {item.price}
        Diet: {item.diet}
        Spice Level: {item.spice_level}
        Ingredients: {", ".join(item.ingredients)}
        Description: {item.description}
        Available: {item.available}
        """

    return context
