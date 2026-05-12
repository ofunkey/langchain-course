from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch


llm = ChatOpenAI(model="gpt-5")
tools = [TavilySearch()]  # class would be wrapped as ctor and __init__ runs each tool call
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    #result = agent.invoke({"messages":HumanMessage(content="What is the weather in Tokyo?")})
    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content=(
                        "search for 3 job postings for an ai engineer using langchain "
                        "in the bay area on linkedin and list their details"
                    )
                )
            ]
        }
    )
    print(result)


if __name__ == "__main__":
    main()
