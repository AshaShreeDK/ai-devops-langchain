from dotenv import load_dotenv

load_dotenv()


from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
)

prompts = [
    [HumanMessage(content="Summarize this meeting: Team discussed AWS migration.")],
    [HumanMessage(content="Summarize this meeting: Customer requested new feature release.")],
    [HumanMessage(content="Summarize this meeting: QA team reported 5 bugs in production.")],
    [HumanMessage(content="Summarize this meeting: Security patch deployment was delayed.")],
    [HumanMessage(content="Summarize this meeting: Marketing campaign was approved.")]
]

result = llm.generate(prompts)
print(result)

for i, generation in enumerate(result.generations):
    print(f"meeting {i+1} summary:", generation[0].message.content)