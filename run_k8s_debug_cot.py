import yaml
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

# Load YAML prompt config
with open("prompt_configs/k8s_debug_cot.yaml", "r") as f:
    cfg = yaml.safe_load(f)

# Issue input (you can change this later)
issue_description = (
    "A Kubernetes pod is stuck in CrashLoopBackOff state "
    "and keeps restarting immediately after startup."
)

# Build final prompt
final_prompt = (
    f"You are a {cfg['persona']}.\n\n"
    f"{cfg['objective']}\n\n"
    "Analysis Steps:\n"
    + "\n".join(f"- {step}" for step in cfg["analysis_steps"])
    + "\n\n"
    + cfg["input_template"].replace(
        "{{ issue_description }}", issue_description
    )
)

# Initialize LLM
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Invoke LLM
result = llm.invoke([SystemMessage(content=final_prompt)])

# Output
print("🚨 Kubernetes Issue:")
print(issue_description)
print("\n🤖 Analysis:\n")
print(result.content)
