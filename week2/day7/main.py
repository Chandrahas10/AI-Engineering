import json
import os
import requests
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

if not GROQ_API_KEY or not WEATHER_API_KEY:
    raise RuntimeError("Missing GROQ_API_KEY or WEATHER_API_KEY in .env")

client = Groq(api_key=GROQ_API_KEY)
MODEL = "openai/gpt-oss-120b"


# 1. Actual Python function that uses WEATHER_API_KEY securely on your backend
def get_current_weather(city: str, units: str = "metric") -> str:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": units,  # "metric" = Celsius, "imperial" = Fahrenheit
    }
    try:
        res = requests.get(url, params=params, timeout=10)
        data = res.json()

        if res.status_code != 200:
            return json.dumps({"error": data.get("message", "Failed to fetch weather")})

        return json.dumps({
            "city": data.get("name"),
            "country": data.get("sys", {}).get("country"),
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "condition": data["weather"][0]["description"],
            "wind_speed": data["wind"]["speed"],
            "units": "°C" if units == "metric" else "°F",
        })
    except requests.RequestException as exc:
        return json.dumps({"error": str(exc)})


# 2. Tool schema passed to Groq (notice: NO API key is exposed here)
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "Fetch live current weather for a given city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g., 'Pune' or 'Shirwal, IN'",
                    },
                    "units": {
                        "type": "string",
                        "enum": ["metric", "imperial"],
                        "description": "Temperature units: metric for Celsius, imperial for Fahrenheit.",
                    },
                },
                "required": ["city"],
            },
        },
    }
]


# 3. Tool-calling loop
def ask_weather_assistant(user_prompt: str) -> str:
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use get_current_weather for live weather."},
        {"role": "user", "content": user_prompt},
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    assistant_msg = response.choices[0].message
    messages.append(assistant_msg)

    if assistant_msg.tool_calls:
        for tool_call in assistant_msg.tool_calls:
            if tool_call.function.name == "get_current_weather":
                args = json.loads(tool_call.function.arguments)
                tool_output = get_current_weather(
                    city=args["city"],
                    units=args.get("units", "metric"),
                )
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": tool_output,
                })

        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tool_choice="none",
        )
        return final_response.choices[0].message.content or ""

    return assistant_msg.content or ""


if __name__ == "__main__":
    print(ask_weather_assistant("What is the current weather in Pune right now?"))