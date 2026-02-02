from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from langchain_classic import hub
from langchain_classic.agents import AgentExecutor
from langchain_classic.agents.react.agent import create_react_agent 

from langchain_core.tools import tool
from langchain_tavily import TavilySearch




load_dotenv()

def main():
    tools = [TavilySearch()]
    llm=ChatOpenAI(model='gpt-4')
    react_prompt=hub.pull("hwchase17/react")
    
    agent=create_react_agent(
          
        llm=llm,
        tools=tools,
        prompt=react_prompt 
    )
    
    agent_exceutor=AgentExecutor(agent=agent,tools=tools,verbose=True)
    chain = agent_exceutor
    
    result=chain.invoke(
        
        input={
            "input":"Search of 3 job posting for an AI engiener in Linkedin posted with in 24hrs and give the link"
        }
    )

    
    
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
