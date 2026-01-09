from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv(find_dotenv())

llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Step 1: Technical explanation
explain_prompt = PromptTemplate(
    input_variables=["topic"],
    template=(
        "Explain {topic} clearly for a DevOps engineer."
    )
)

# Step 2: Convert to interview-style answer
interview_prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Convert the explanation below into a confident interview answer:\n\n"
        "{text}"
    )
)

chain = explain_prompt | llm | interview_prompt | llm

result = chain.invoke({"topic": "Terraform remote state locking"})

print(result.content)

