from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

def jenkins_pipeline_prompt(issue: str) -> str:
    return (
        "You are a CI/CD engineer.\n"
        "Analyze step by step:\n"
        "1. Understand pipeline state\n"
        "2. Possible infrastructure or config causes\n"
        "3. Most likely issue\n"
        "4. Fix\n"
        "5. Prevention\n\n"
        f"Issue:\n{issue}"
    )

if __name__ == "__main__":
    issue = (
        "A Jenkins pipeline remains stuck in the pending state "
        "and no executor is assigned."
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=jenkins_pipeline_prompt(issue))])

    print(result.content)
