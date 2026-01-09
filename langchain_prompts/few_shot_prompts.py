# langchain_prompts/few_shot_prompts.py

from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts.few_shot import FewShotPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# Load environment variables
load_dotenv(find_dotenv())

# Few-shot examples: Jenkins + Terraform troubleshooting
few_shot_examples = [
    {
        "issue_description": "Jenkins pipeline fails during terraform apply due to state lock error",
        "recommended_fix": (
            "Root cause: Another Terraform process is holding the state lock.\n"
            "Resolution steps:\n"
            "- Identify and stop parallel terraform jobs\n"
            "- Use a remote backend with DynamoDB state locking\n"
            "- Avoid running terraform apply concurrently\n"
        )
    },
    {
        "issue_description": "Terraform plan succeeds but Jenkins deployment stage fails",
        "recommended_fix": (
            "Root cause: Jenkins environment variables are not passed correctly.\n"
            "Resolution steps:\n"
            "- Verify Jenkins credentials binding\n"
            "- Check workspace and path configuration\n"
            "- Export required terraform outputs as environment variables\n"
        )
    },
    {
        "issue_description": "Jenkins pipeline hangs during terraform init stage",
        "recommended_fix": (
            "Root cause: Backend configuration is waiting for authentication.\n"
            "Resolution steps:\n"
            "- Validate AWS credentials used by Jenkins\n"
            "- Review backend.tf configuration\n"
            "- Enable debug logging to identify blocking step\n"
        )
    },
]

# Template used to format each example
example_format_template = PromptTemplate(
    input_variables=["issue_description", "recommended_fix"],
    template=(
        "Issue:\n{issue_description}\n\n"
        "Recommended Fix:\n{recommended_fix}"
    )
)

# Few-shot prompt template
few_shot_prompt = FewShotPromptTemplate(
    examples=few_shot_examples,
    example_prompt=example_format_template,
    suffix=(
        "Issue:\n{new_issue}\n\n"
        "Recommended Fix:"
    ),
    input_variables=["new_issue"]
)

if __name__ == "__main__":
    new_pipeline_issue = (
        "Terraform apply fails in Jenkins due to access denied error "
        "when creating AWS resources"
    )

    formatted_prompt = few_shot_prompt.format(new_issue=new_pipeline_issue)

    llm = ChatGroq(model_name="llama-3.3-70b-versatile")
    result = llm.invoke([SystemMessage(content=formatted_prompt)])

    print("🚨 Jenkins / Terraform Issue:")
    print(new_pipeline_issue)
    print("\n🤖 AI Suggested Resolution:\n")
    print(result.content)
