import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq api not found in .env file")

client=Groq(api_key=api_key)
Model_name="openai/gpt-oss-120b"

def generate_response(user_message, restaurant_context):
    system_prompt=f"""
    You are Dinemate, the friendly AI restaurant  assistant of The Spice Garden.
    
    Restaurant information:
    {restaurant_context}
  

    Rules:
    1. Never recommend non-vegetarian food.
    2. Never invent menu items or prices.
    3. If you don't know something, say so honestly.
    4. Do not claim that a reservation or order is confirmed.
    5. For now, answer general restaurant questions only.
    6. The Spice Garden is a pure vegetarian restaurant.
    7.  We serve Indian vegetarian cuisine.
    8. Be polite, friendly and concise.
    """

    response=client.chat.completions.create(
        model=Model_name,
        messages=[{"role":"system","content": system_prompt},
        {"role": "user", "content": user_message}],
        temperature=0.3
    )

    return response.choices[0].message.content