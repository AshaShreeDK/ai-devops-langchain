from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv(find_dotenv())

llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Step 1: Summarize log
summary_prompt = PromptTemplate(
    input_variables=["log"],
    template=(
        "Summarize the following system log in one sentence:\n\n"
        "{log}"
    )
)

# Step 2: Classify severity
severity_prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Classify the severity of the issue as LOW, MEDIUM, or HIGH:\n\n"
        "{text}"
    )
)

chain = summary_prompt | llm | severity_prompt | llm

result = chain.invoke(
    {"log": "ERROR: Disk usage exceeded 95% on node ip-172-31-10-22"}
)

print(result.content)

