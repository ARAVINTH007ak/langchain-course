from dotenv import load_dotenv
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(model="gpt-4o")

querry = "What is the time Now"
prompt =PromptTemplate.from_template("{input}")
chain = prompt | llm | StrOutputParser()

res=chain.invoke({"input":querry})
print(res)
