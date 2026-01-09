from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

def ansible_playbook_prompt(issue: str) -> str:
    return (
        "You are an Ansible automation engineer.\n"
        "Debug step by step:\n"
        "1. Identify failure pattern\n"
        "2. Analyze task execution order\n"
        "3. Root cause\n"
        "4. Fix\n"
        "5. Best practices\n\n"
        f"Issue:\n{issue}"
    )

if __name__ == "__main__":
    issue = (
        "An Ansible playbook runs successfully on some hosts "
        "but fails on others with permission errors."
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=ansible_playbook_prompt(issue))])

    print(result.content)
