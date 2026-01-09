import json
from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts.few_shot import FewShotPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

# Load JSON prompt config
with open("prompt_configs/pipeline_sentiment.json", "r") as f:
    config = json.load(f)

# Prepare example formatting
example_prompt = PromptTemplate(
    input_variables=["input", "output"],
    template="Input:\n{input}\n{output}"
)

# Build few-shot prompt
few_shot_prompt = FewShotPromptTemplate(
    examples=config["examples"],
    example_prompt=example_prompt,
    suffix=(
    "Input:\n{new_issue}\n\n"
    "Output format:\n"
    "sentiment: <positive | neutral | negative>\n"
    "subject: <pipeline stage or tool>\n\n"
    "Return ONLY the output. Do NOT explain."
),

    input_variables=["new_issue"]
)

# New pipeline issue to analyze
new_pipeline_issue = (
    "Jenkins pipeline failed during the test stage due to missing dependencies."
)

formatted_prompt = few_shot_prompt.format(
    new_issue=new_pipeline_issue
)

# Initialize LLM
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Invoke LLM
result = llm.invoke([SystemMessage(content=formatted_prompt)])

print("🚨 Pipeline Issue:")
print(new_pipeline_issue)
print("\n🤖 Sentiment Analysis:\n")
print(result.content)

