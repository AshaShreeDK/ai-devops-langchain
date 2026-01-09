from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

# Main LLM (answers user)
chat_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

# LLM used to summarize conversation
summary_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.0
)

store = {}

class SummaryChatHistory(InMemoryChatMessageHistory):
    def add_message(self, message):
        super().add_message(message)

        # If conversation grows, summarize older messages
        if len(self.messages) > 6:
            self._summarize()

    def _summarize(self):
        # Separate old and recent messages
        old_messages = self.messages[:-4]
        recent_messages = self.messages[-4:]

        # Convert old messages to text
        convo_text = "\n".join(
            f"{m.type}: {m.content}" for m in old_messages
        )

        # Ask LLM to summarize
        summary = summary_llm.invoke(
            f"Summarize the following conversation briefly:\n{convo_text}"
        ).content

        # Replace history with summary + recent messages
        self.messages = [
            SystemMessage(content=f"Conversation summary: {summary}")
        ] + recent_messages

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = SummaryChatHistory()
    return store[session_id]

# Prompt with history placeholder
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a DevOps assistant."),
        ("placeholder", "{chat_history}"),
        ("human", "{input}")
    ]
)

chain = prompt | chat_llm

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
    "How does Kubernetes handle scaling?",
    "What problems does it solve?"
]

for q in questions:
    response = chain_with_memory.invoke(
        {"input": q},
        config={"configurable": {"session_id": "summary-demo"}}
    )
    print(f"\nQ: {q}")
    print("AI:", response.content)
