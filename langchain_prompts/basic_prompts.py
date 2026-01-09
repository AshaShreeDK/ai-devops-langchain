"""
Basic Prompts Module
"""

def simple_explain_prompt(service: str) -> str:
    return (
        f"Explain the AWS service {service} in simple terms. "
        "Keep the explanation concise and beginner-friendly."
    )


if __name__ == "__main__":
    from dotenv import load_dotenv, find_dotenv
    from langchain_groq import ChatGroq
    from langchain_core.messages import SystemMessage

    load_dotenv(find_dotenv())

    prompt_text = simple_explain_prompt("EC2")

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=prompt_text)])

    print("🤖 AI Response:\n", result.content)
