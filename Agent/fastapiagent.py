from fastapi import FastAPI
from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.tools import tool

import os
import requests

load_dotenv()

app = FastAPI()

clients = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)


@tool
def get_weather(city: str) -> str:
    """
    Return current weather of a city
    """
    response = requests.get(f"https://wttr.in/{city}?format=j1")

    return response.json()['current_condition'][0]["FeelsLikeC"]


client_with_tools = clients.bind_tools([get_weather])


class QueryRequest(BaseModel):
    query: str


@app.post("/chat")
async def chat(request: QueryRequest):
    
    response = client_with_tools.invoke(request.query)

    if response.tool_calls:
        tools_call = response.tool_calls[0]
        tools_name = tools_call["name"]
        tools_args = tools_call["args"]

        if tools_name == "get_weather":
            result = get_weather.invoke(tools_args)

            return {
                "tool_used": tools_name,
                "result": result
            }

    return {
        "response": response.content
    }