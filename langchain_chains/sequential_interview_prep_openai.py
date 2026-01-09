from dotenv import load_dotenv, find_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# Load environment variables (OPENAI_API_KEY)
load_dotenv(find_dotenv())

# Initialize OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

# Step 1: Technical explanation
explain_prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} clearly for a DevOps engineer."
)

# Step 2: Convert to interview-style answer
interview_prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Convert the explanation below into a confident interview answer:\n\n"
        "{text}"
    )
)

# Sequential chain (Runnable style)
chain = explain_prompt | llm | interview_prompt | llm

# Execute chain
result = chain.invoke(
    {"topic": "Terraform remote state locking"}
)

print(result.content)

