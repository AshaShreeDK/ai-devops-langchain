from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

# Load environment variables
load_dotenv(find_dotenv())

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

# Window size (last N messages)
WINDOW_SIZE = 4

store = {}

class WindowedChatHistory(InMemoryChatMessageHistory):
    def add_message(self, message):
        super().add_message(message)
        # keep only last N messages
        self.messages = self.messages[-WINDOW_SIZE:]

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = WindowedChatHistory()
    return store[session_id]

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a DevOps assistant."),
        ("placeholder", "{chat_history}"),
        ("human", "{input}")
    ]
)

chain = prompt | llm

chain_with_memory = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="chat_history",
)

# ---- Conversation ----
questions = [
    "Explain Kubernetes",
    "Explain Docker",
    "How are they related?",
    "What is container orchestration?",
    "Which one handles scaling?"
]

for q in questions:
    response = chain_with_memory.invoke(
        {"input": q},
        config={"configurable": {"session_id": "window-demo"}}
    )
    print(f"\nQ: {q}")
    print("AI:", response.content)

