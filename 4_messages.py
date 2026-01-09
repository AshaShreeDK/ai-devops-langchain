from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)

messages = [
    SystemMessage(content="You are a senior DevOps engineer."),
    HumanMessage(content="What is CI/CD?"),
    HumanMessage(content="Why is CI/CD important in DevOps?"),
    HumanMessage(content="Give one real-world example.")
]

response = llm.invoke(messages)

print(response.content)
