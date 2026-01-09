from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

# Load environment variables
load_dotenv(find_dotenv())

# Initialize OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

# In-memory store for chat history
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# Prompt with history placeholder
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a DevOps assistant."),
        ("placeholder", "{chat_history}"),
        ("human", "{input}")
    ]
)

# Base chain
chain = prompt | llm

# Chain with memory
chain_with_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="chat_history",
)

# ---- Conversation ----
response1 = chain_with_memory.invoke(
    {"input": "Explain Kubernetes in simple terms."},
    config={"configurable": {"session_id": "devops-session"}}
)

print("AI:", response1.content)

response2 = chain_with_memory.invoke(
    {"input": "How does it differ from Docker?"},
    config={"configurable": {"session_id": "devops-session"}}
)

print("AI:", response2.content)
