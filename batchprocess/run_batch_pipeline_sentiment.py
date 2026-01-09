from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

# Load batch inputs
with open("batchprocess/pipeline_issues.txt", "r") as f:
    issues = [line.strip() for line in f.readlines() if line.strip()]

# Prompt template (simple & strict)
def build_prompt(issue: str) -> str:
    return (
        "Classify the following CI/CD pipeline issue.\n"
        "Return ONLY in this format:\n"
        "sentiment: positive | neutral | negative\n"
        "subject: pipeline stage or tool\n\n"
        f"Issue:\n{issue}"
    )

llm = ChatGroq(model_name="llama-3.3-70b-versatile")

print("🚀 Batch Processing Started\n")

for idx, issue in enumerate(issues, start=1):
    prompt = build_prompt(issue)
    response = llm.invoke([SystemMessage(content=prompt)])

    print(f"Issue {idx}: {issue}")
    print(response.content)
    print("-" * 40)

