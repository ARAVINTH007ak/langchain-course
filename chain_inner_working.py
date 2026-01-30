from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableSequence


load_dotenv()

model=ChatOpenAI(model="gpt-4")


prompt_template=ChatPromptTemplate(
    [
        ("system","You love facts and tell facts about {animal}"),
        ("human","Tell me {count} facts")
    ]
)

format_prompt = RunnableLambda(
    lambda x: prompt_template.format_messages(**x)
)

invoke_model = RunnableLambda(
    lambda x: model.invoke(x)
)

parse_output = RunnableLambda(
    lambda x: x.content
)
chain = RunnableSequence(
    first=format_prompt,
    middle=[invoke_model],
    last=parse_output
)

response=chain.invoke({"animal":"ant","count":3})
print(response)
