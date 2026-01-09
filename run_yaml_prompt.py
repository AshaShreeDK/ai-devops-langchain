# with open("prompt_configs/k8s_debug_cot.yaml") as f:
import yaml
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

# Load YAML prompt config
with open("prompt_configs/terraform_explain.yaml", "r") as f:
    config = yaml.safe_load(f)

# Input topic (change this anytime)
terraform_topic = "Terraform state file locking and why it is important"

# Build final prompt
final_prompt = (
    f"You are a {config['persona']}.\n\n"
    f"{config['objective']}\n\n"
    "Explanation Points:\n"
    + "\n".join(f"- {point}" for point in config["explanation_points"])
    + "\n\n"
    + config["input_template"].replace(
        "{{ terraform_topic }}", terraform_topic
    )
)

# Initialize LLM
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Invoke LLM
result = llm.invoke([SystemMessage(content=final_prompt)])

print("📘 Terraform Topic:")
print(terraform_topic)
print("\n🤖 Explanation:\n")
print(result.content)
