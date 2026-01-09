# """
# Role-Based Prompts Module
# """

# def devops_engineer_prompt(service: str) -> str:
#     return (
#         "You are a Senior DevOps Engineer. "
#         f"Explain the AWS service {service} focusing on production usage, "
#         "scalability, reliability, and operational best practices."
#     )


# def cloud_architect_prompt(service: str) -> str:
#     return (
#         "You are a Cloud Architect. "
#         f"Explain the AWS service {service} focusing on architecture design, "
#         "trade-offs, cost considerations, and system integration."
#     )


# if __name__ == "__main__":
#     from dotenv import load_dotenv, find_dotenv
#     from langchain_groq import ChatGroq
#     from langchain_core.messages import SystemMessage

#     load_dotenv(find_dotenv())

#     llm = ChatGroq(model_name="llama-3.3-70b-versatile")

#     prompt_text = devops_engineer_prompt("EC2")
#     result = llm.invoke([SystemMessage(content=prompt_text)])

#     print("🤖 DevOps View:\n", result.content)

#     print("\n" + "-" * 60 + "\n")

#     prompt_text = cloud_architect_prompt("EC2")
#     result = llm.invoke([SystemMessage(content=prompt_text)])

#     print("🤖 Architect View:\n", result.content)
# ====================
"""
Role-Based Prompts Module
"""

def devops_engineer_prompt(service: str) -> str:
    return (
        "You are a Senior DevOps Engineer. "
        f"Explain the AWS service {service} focusing on production usage, "
        "scalability, reliability, and operational best practices."
    )


def aws_security_monitoring_prompt(service: str) -> str:
    return (
        "You are part of the AWS Security Monitoring team. "
        f"Explain the AWS service {service} focusing on security controls, "
        "logging, monitoring, compliance, threat detection, and incident response."
    )


if __name__ == "__main__":
    from dotenv import load_dotenv, find_dotenv
    from langchain_groq import ChatGroq
    from langchain_core.messages import SystemMessage

    load_dotenv(find_dotenv())

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")

    prompt_text = devops_engineer_prompt("IAM")
    result = llm.invoke([SystemMessage(content=prompt_text)])

    print("🤖 DevOps View:\n", result.content)

    print("\n" + "-" * 60 + "\n")

    prompt_text = aws_security_monitoring_prompt("IAM")
    result = llm.invoke([SystemMessage(content=prompt_text)])

    print("🤖 Security Monitoring View:\n", result.content)
