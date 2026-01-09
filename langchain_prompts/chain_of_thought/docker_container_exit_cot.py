from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

def docker_exit_prompt(issue: str) -> str:
    return (
        "You are a Senior DevOps Engineer.\n"
        "Analyze the issue step by step:\n"
        "1. Understand the problem\n"
        "2. List possible causes\n"
        "3. Identify the most likely cause\n"
        "4. Provide fix\n"
        "5. Prevention steps\n\n"
        f"Issue:\n{issue}"
    )

if __name__ == "__main__":
    issue = (
        "A Docker container starts and exits immediately "
        "without any visible error in docker ps output."
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=docker_exit_prompt(issue))])

    print(result.content)

