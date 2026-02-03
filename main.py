from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from langchain_classic import hub
from langchain_classic.agents import AgentExecutor
from langchain_classic.agents.react.agent import create_react_agent 

from langchain_core.tools import tool
from langchain_tavily import TavilySearch

from langchain_core.output_parsers.pydantic import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

from schemas import AgentResponse
from prompt import PROMPT_INSTRUCTION


load_dotenv()

def main():
    tools = [TavilySearch()]
    llm=ChatOpenAI(model='gpt-4')
    react_prompt=hub.pull("hwchase17/react")
    output_parser = PydanticOutputParser(pydantic_object=AgentResponse)
    react_prompt_with_formatted_instruction=PromptTemplate(
        template=PROMPT_INSTRUCTION, input_variables=[
            "input", "agent_scratchpad","tool_names"]
    ).partial(format_instruction=output_parser.get_format_instructions())
    
    print(react_prompt_with_formatted_instruction)

    agent=create_react_agent(
          
        llm=llm,
        tools=tools,
        prompt=react_prompt_with_formatted_instruction
    )
    
    agent_exceutor=AgentExecutor(agent=agent,tools=tools,verbose=True)
    chain = agent_exceutor
    
    
    
    result=chain.invoke(
        
        input={
            "input":"Search of 3 job posting for an AI engiener in Linkedin posted with in 24hrs and give the link"
        }
    )

    print(result)


if __name__ == "__main__":
    main()
