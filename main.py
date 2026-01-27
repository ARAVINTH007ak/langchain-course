from dotenv import load_dotenv
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models import ChatOllama


load_dotenv()


def main():

    #!llm = ChatOpenAI(model="gpt-4o")
    llm = ChatOllama(temperature=0, model="gemma3:270m")


    info = """
    Elon Reeve Musk (born June 28, 1971) is a businessman and entrepreneur known for his leadership of Tesla, SpaceX, Twitter, and xAI. Musk has been the wealthiest person in the world since 2021; as of January 2026, Forbes estimates his net worth to be around US$788 billion.
    Born into a wealthy family in Pretoria, South Africa, Musk emigrated in 1989 to Canada; he has Canadian citizenship since his mother was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania in Philadelphia, United States, before moving to California to pursue business ventures. In 1995, Musk co-founded the software company Zip2. Following its sale in 1999, he co-founded X.com, an online payment company that later merged to form PayPal, which was acquired by eBay in 2002. Musk also became an American citizen in 2002.
    """

    message = [
        ("system", "You are a helpful assistant"),
        (
            "human",
            """
    give the information {information} about a person i want you to create:
    1. A Short summary
    2. Two intersting facts about them
    """,
        ),
    ]

    prompt_template = ChatPromptTemplate.from_messages(message)

    chain = prompt_template | llm | StrOutputParser()

    response = chain.invoke(
        {
            "information": info,
        }
    )

    print(response)


if __name__ == "__main__":
    main()
