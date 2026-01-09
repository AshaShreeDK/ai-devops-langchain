from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

def linux_service_prompt(issue: str) -> str:
    return (
        "You are a Linux system administrator.\n"
        "Debug the issue step by step:\n"
        "1. Interpret the symptom\n"
        "2. Check system-level causes\n"
        "3. Identify root cause\n"
        "4. Fix\n"
        "5. Prevent recurrence\n\n"
        f"Issue:\n{issue}"
    )

if __name__ == "__main__":
    issue = (
        "A Linux service fails to start automatically after system reboot, "
        "but starts fine when run manually."
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=linux_service_prompt(issue))])

    print(result.content)
