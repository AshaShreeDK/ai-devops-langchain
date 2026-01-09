from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv(find_dotenv())

# Initialize LLM
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile"
)

# Step 1: Explanation prompt
explain_prompt = PromptTemplate(
    input_variables=["tool"],
    template=(
        "You are a Senior DevOps Engineer.\n"
        "Explain what {tool} is in simple terms."
    )
)

# Step 2: Bullet-point formatting prompt
format_prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Convert the following explanation into 4 concise bullet points:\n\n"
        "{text}"
    )
)

# Create sequential chain using Runnable composition
chain = explain_prompt | llm | format_prompt | llm

# Execute chain
result = chain.invoke({"tool": "S3"})

print(result.content)

