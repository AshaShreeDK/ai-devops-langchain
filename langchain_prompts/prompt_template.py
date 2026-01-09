# """
# Purpose:
# - Central place for PromptTemplate examples
# - No LLM calls here
# - Prompts are reusable assets

# This file focuses ONLY on PromptTemplate usage.
# """

# from langchain.prompts import PromptTemplate


# def explain_service_prompt():
#     """
#     Returns a PromptTemplate to explain an AWS service
#     from a DevOps perspective.
#     """

#     return PromptTemplate(
#         input_variables=["service"],
#         template=(
#             "You are a Senior DevOps Engineer.\n"
#             "Explain the AWS service {service} in simple terms.\n"
#             "Include one real-world production use case."
#         )
#     )


# def compare_services_prompt():
#     """
#     Returns a PromptTemplate to compare two AWS services.
#     """

#     return PromptTemplate(
#         input_variables=["service_one", "service_two"],
#         template=(
#             "You are a cloud architect.\n"
#             "Compare {service_one} and {service_two}.\n"
#             "Focus on cost, scalability, and use cases."
#         )
#     )
from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage


def devops_tool_prompt_template():
    return PromptTemplate(
        input_variables=["tool", "scenario"],
        partial_variables={
            "role": "Senior DevOps Engineer"
        },
        template=(
            "You are a {role}.\n"
            "Explain how {tool} is used in the following scenario:\n"
            "{scenario}\n\n"
            "Include:\n"
            "- Practical workflow\n"
            "- Common issues\n"
            "- Best practices\n"
        )
    )


if __name__ == "__main__":
    load_dotenv(find_dotenv())

    prompt = devops_tool_prompt_template()

    formatted_prompt = prompt.format(
        tool="Jenkins CI/CD + Docker",
        scenario="Building, testing, and deploying a containerized application"
    )

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=formatted_prompt)])

    print("🤖 PromptTemplate Output:\n", result.content)
