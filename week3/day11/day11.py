import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API key kaha hai bhaiiii")

client =Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"


def ask_llm(question):
    context=retrieve_info(question)
    sys_prompt=f"""answer in one line only 
    Answer based on this context {context} do not hallucinate"""
    system_message={
        "role":"system",
        "content":sys_prompt
    }
    message={
        "role":"user",
        "content":question
    }
    messages=[system_message,message]
    response=client.chat.completions.create(model=model,messages=messages)
    answer=response.choices[0].message.content
    return answer
# the question which is publicly available 
question="do you know psit kanpur!!!" ## reply=Yes—PSIT (Pranveer Singh Institute of Technology) is an engineering college located in Kanpur, India.
# The question which is personal not available with llm
question2="do you know the age of Pari who is cse student"   # the reply=I don’t have any information about Akshara Gupta’s age.
knowledge_base={
    "age":"The age of Akshara is 20",
    "net worth":"The networth of Akshara is 0 as she is student currently"
}

def retrieve_info(question):
    question=question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else :
        return None

print(ask_llm(question2))