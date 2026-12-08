import json
import os
import requests
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("Missing GROQ_API_KEY or WEATHER_API_KEY in .env")

client = Groq(api_key=GROQ_API_KEY)
model = "openai/gpt-oss-120b"

JD="""
We are hiring a Backend Python Developer.

Requirements:
-Strong python
-FastAPI or Django 
-PostgreSQL
-Docker
-AWS
-REST APIs
-2+ years of experince
"""

RESUME="""
Name: chandrahas Kori 
skill: 
python , FastAPI, mysql , docker
git
project : Build a food recipe website using react , js and html 

deployed using Docker

"""

def ask_llm(system_prompt,user_prompt):
    system_msg={
        "role":"system",
        "content":system_prompt
    }
    user_msg={
        "role":"user",
        "content":user_prompt
    }

    messages=[system_msg,user_msg]
    response=client.chat.completions.create(model=model,messages=messages,stream=True)
    
    answer = ""

    for chunk in response:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)
            answer += content

    print()
    return answer


def step1_res_extract(RESUME):
    print("step 1")
    system_prompt="""
     You are the professional HR assistant . Extract the skill from the candidates resume provided.
    Only return the skill no other information .Do not invent any skills by yourself.
    """
    user_prompt=f"""
    Extract the skills from the resume
    {RESUME}
    """

    return ask_llm(system_prompt,user_prompt)

def step2_JD_extract(JD):
    print("step 2")
    system_prompt="""
    You are the professional HR assistant . Extract the skill from the Job description resume provided.
    Only return the skill no other information .Do not invent any skills by yourself.
    """

    user_prompt=f"""
    Extract the skills from the JD
    {JD}
    """

    return ask_llm(system_prompt,user_prompt)

def step3_match(candidate,JD):
    print("step 3")
    system_prompt="""
    you are a professional HR assistant.compare the skills of candidateand the skills required in the JD and produce a final score between 
    1 and 100. also produce a short verdict weather the candidate is a good fit for the recruitment
    """

    user_prompt=f"""
        compare and match the skills
        JD:{JD}
        candidate:{candidate}
        """

    return ask_llm(system_prompt,user_prompt)

candidate=step1_res_extract(RESUME)
print(candidate)
sleep(2)
jd=step2_JD_extract(JD)
sleep(2)
score=step3_match(candidate,jd)
print(score)
