from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient


load_dotenv()
tavily=TavilyClient()


@tool
def search(query: str):
    
    """
    Tool that searches over Internet
    
    Args: query: The query to search for
    
    Returns: 
    The search result 
    """
    
    print(f"Searching for {query}")
    
    return tavily.search(query=query)


def main():    
    llm=ChatOpenAI(model="gpt-4o")
    tools=[search]
    agent=create_agent(model=llm,tools=tools)
    

    result = agent.invoke({
        "messages": [HumanMessage(content="Weather in Tokyo")]
    })
        
    print(result)
    

if __name__ == "__main__":
    main()
