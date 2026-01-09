from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3
)

messages = [
    SystemMessage(
        content=(
            "You are a senior DevOps engineer. "
            "Explain concepts clearly, concisely, "
            "and with real-world examples. "
            "Avoid unnecessary jargon."
        )
    ),
    HumanMessage(
        content="Explain what Infrastructure as Code is."
    )
]

response = llm.invoke(messages)

print(response.content)
