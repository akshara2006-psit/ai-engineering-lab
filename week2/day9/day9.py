import os
from groq import Groq
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
client=Groq(api_key=my_api_key)
if not my_api_key:
    raise ValueError("API Kaha haii     bhaiii sahab")

model="openai/gpt-oss-120b"
prompt="Explain how internet works"
message={
    "role":"user",
    "content":prompt
}
messages=[message]
# -----------Without streaming---------------
# response=client.chat.completions.create(model=model,messages=messages)
# answer=response.choices[0].message.content
# print(answer)

# ---------------------With streaming--------------
stream=client.chat.completions.create(model=model,messages=messages,stream=True)
for chunk in stream:
    content=chunk.choices[0].delta.content
    if content:
        print(content,end="",flush=True)