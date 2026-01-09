from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv(find_dotenv())

# Create a PromptTemplate
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Tell me a short joke related to {topic}."
)

# Save prompt to files
prompt.save("prompt.yaml")
prompt.save("prompt.json")

print("✅ Prompt saved as prompt.yaml and prompt.json")
