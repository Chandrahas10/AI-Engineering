import json
import os
# import requests
from dotenv import load_dotenv
from groq import Groq
# from time import sleep

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("Missing GROQ_API_KEY or WEATHER_API_KEY in .env")

client = Groq(api_key=GROQ_API_KEY)
model = "openai/gpt-oss-120b"

# step1
knowledge_base={
    "age":"the age of chandrahas kori is 22",
    "skill":"c,C++, java, mern stack, system design"

}

# step2
def retrival_info(question):
    question = question.lower()
    context = []

    if "age" in question:
        context.append(knowledge_base["age"])

    if "skill" in question:
        context.append(knowledge_base["skill"])

    return "\n".join(context) if context else None


def ask_llm(question):
    context=retrival_info(question)
    sys_prompt=f"""answer in one line do not hallucinate. answer only based on context. Context:{context}"""

    sys_message={
        "role":"system",
        "content":sys_prompt
    }
    message={
        "role":"user",
        "content":question
    }

    messages=[sys_message,message]
    Response=client.chat.completions.create(model=model,messages=messages);
    answer=Response.choices[0].message.content 
    return answer

question = "what is chandrahs age and skills"
print(ask_llm(question))