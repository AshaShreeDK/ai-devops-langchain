from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv(find_dotenv())

# Initialize LLM
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile"
)

# Define prompt template
prompt = PromptTemplate(
    input_variables=["tool"],
    template=(
        "You are a Senior DevOps Engineer.\n"
        "Explain what {tool} is and when it is used in real projects."
    )
)

# Create chain using Runnable syntax (LangChain v1.x)
chain = prompt | llm

# Execute chain
result = chain.invoke({"tool": "Anisible"})

print(result.content)
