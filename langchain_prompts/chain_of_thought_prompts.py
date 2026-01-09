from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

def kubernetes_debugging_prompt(issue_description: str) -> str:
    return (
        "You are a Senior DevOps Engineer.\n\n"
        "Analyze the following Kubernetes/Linux issue step by step.\n"
        "Follow this structure strictly:\n"
        "1. Understand the problem\n"
        "2. List possible root causes\n"
        "3. Identify the most likely cause\n"
        "4. Provide a clear fix\n"
        "5. Suggest prevention steps\n\n"
        f"Issue:\n{issue_description}"
    )

if __name__ == "__main__":
    issue = (
        "A Kubernetes pod is stuck in CrashLoopBackOff state. "
        "The container runs a Linux-based application and exits immediately after startup."
    )

    prompt_text = kubernetes_debugging_prompt(issue)

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=prompt_text)])

    print("🚨 Kubernetes Issue:")
    print(issue)
    print("\n🤖 Step-by-Step Debugging Output:\n")
    print(result.content)
