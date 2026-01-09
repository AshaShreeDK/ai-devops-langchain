from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

load_dotenv(find_dotenv())

def terraform_apply_prompt(issue: str) -> str:
    return (
        "You are a Terraform and cloud infrastructure expert.\n"
        "Analyze the issue step by step:\n"
        "1. Understand the Terraform behavior\n"
        "2. Possible provider or resource causes\n"
        "3. Most likely root cause\n"
        "4. Resolution\n"
        "5. Preventive practices\n\n"
        f"Issue:\n{issue}"
    )

if __name__ == "__main__":
    issue = (
        "Terraform apply is stuck for a long time while creating a resource "
        "and does not fail or complete."
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=terraform_apply_prompt(issue))])

    print(result.content)
