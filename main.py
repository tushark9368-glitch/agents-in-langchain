"""
LangChain ReAct Agent Example
-----------------------------
Demonstrates a simple ReAct agent that can:
1. Search the web (DuckDuckGo)
2. Fetch current weather for a city (Weatherstack)

Run:
    python main.py
"""

import os
import requests
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub

# ---------------------------------------------------------------------------
# Load environment variables
# ---------------------------------------------------------------------------
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found. "
        "Copy .env.example to .env and add your key."
    )

if not WEATHERSTACK_API_KEY:
    raise ValueError(
        "WEATHERSTACK_API_KEY not found. "
        "Copy .env.example to .env and add your key from https://weatherstack.com/"
    )

# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------
search_tool = DuckDuckGoSearchRun()


@tool
def get_weather_data(city: str) -> str:
    """
    Fetch the current weather data for a given city using Weatherstack.
    """
    url = (
        f"https://api.weatherstack.com/current"
        f"?access_key={WEATHERSTACK_API_KEY}&query={city}"
    )
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


# ---------------------------------------------------------------------------
# LLM + Agent
# ---------------------------------------------------------------------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Standard ReAct prompt from LangChain Hub
prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm=llm,
    tools=[search_tool, get_weather_data],
    prompt=prompt,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather_data],
    verbose=True,
    handle_parsing_errors=True,
)

# ---------------------------------------------------------------------------
# Example run
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    query = (
        "Find the capital of Madhya Pradesh, "
        "then find its current weather condition"
    )
    print(f"\nQuery: {query}\n")
    result = agent_executor.invoke({"input": query})
    print("\n" + "=" * 60)
    print("Final Answer:")
    print(result["output"])
    print("=" * 60)
