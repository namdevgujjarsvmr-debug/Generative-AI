from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
from langchain.tools import tool

import requests

load_dotenv()


clients = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)


@tool
def get_weather(city: str) -> str:

    """
    Return  current  weatther of a city
    """
    response = requests.get(f"https://wttr.in/{city}?format=j1")

    return response.json()['current_condition'][0]["FeelsLikeC"]




client_with_tools = clients.bind_tools([get_weather])

response = client_with_tools.invoke("What is the Weather in Ahemdabad?")

print(response.tool_calls)

if response.tool_calls:
    tools_call = response.tool_calls[0]
    tools_name = tools_call["name"]
    tools_args = tools_call["args"]

    if tools_name == "get_weather":
        result = get_weather.invoke(tools_args)
        print(result)
else:
    print(response.content)