from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4o")


messages = [
    ("system", "You are a fact expert who know facts about {animal}."),
    ("human", "Tell me {count} facts."),
]

prompt_template = ChatPromptTemplate.from_messages(messages)

chain = prompt_template | model | StrOutputParser()

result = chain.invoke({"animal": "lion", "count": 2})


print(result)
