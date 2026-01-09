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
    HumanMessage(content="Explain LangChain in simple terms."),
    HumanMessage(content="Explain RAG with a real DevOps example."),
    HumanMessage(content="Why is LangChain useful in production systems?")
]

response = llm.invoke(messages)

print(response.content)
