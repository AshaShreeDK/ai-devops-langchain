from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv(find_dotenv())

llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Step 1: Analyze incident
analysis_prompt = PromptTemplate(
    input_variables=["incident"],
    template=(
        "You are a DevOps incident responder.\n"
        "Analyze the following incident and explain what happened:\n\n"
        "{incident}"
    )
)

# Step 2: Suggest fix
fix_prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Based on the analysis below, suggest a clear fix:\n\n"
        "{text}"
    )
)

chain = analysis_prompt | llm | fix_prompt | llm

result = chain.invoke(
    {"incident": "Kubernetes pods are restarting repeatedly with CrashLoopBackOff"}
)

print(result.content)

