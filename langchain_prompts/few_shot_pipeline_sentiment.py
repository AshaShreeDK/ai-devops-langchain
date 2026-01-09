from dotenv import load_dotenv, find_dotenv
from langchain_core.prompts.few_shot import FewShotPromptTemplate
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage

# 1. Load environment variables
load_dotenv(find_dotenv())

# 2. Define few-shot examples (CI/CD pipeline context)
pipeline_examples = [
    {
        "issue_text": "The Jenkins pipeline ran smoothly and completed all stages without any errors.",
        "analysis": "sentiment: positive\nsubject: Jenkins Pipeline"
    },
    {
        "issue_text": "The pipeline completed, but the Docker build took longer than expected.",
        "analysis": "sentiment: neutral\nsubject: Docker Build"
    },
    {
        "issue_text": "The Jenkins pipeline failed during the test stage due to missing dependencies.",
        "analysis": "sentiment: negative\nsubject: Jenkins Test Stage"
    },
    {
        "issue_text": "Terraform plan executed successfully, but no infrastructure changes were required.",
        "analysis": "sentiment: neutral\nsubject: Terraform"
    },
    {
        "issue_text": "Kubernetes deployment failed and pods entered CrashLoopBackOff state.",
        "analysis": "sentiment: negative\nsubject: Kubernetes Deployment"
    }
]

# 3. Template to format each example
example_prompt = PromptTemplate(
    input_variables=["issue_text", "analysis"],
    template=(
        "Issue:\n{issue_text}\n"
        "{analysis}"
    )
)

# 4. Few-shot prompt template
few_shot_prompt = FewShotPromptTemplate(
    examples=pipeline_examples,
    example_prompt=example_prompt,
    suffix="Issue:\n{new_issue}",
    input_variables=["new_issue"]
)

# 5. New pipeline issue to analyze
new_pipeline_issue = (
    "The Jenkins pipeline triggered successfully, "
    "but the Terraform apply stage failed due to permission issues."
)

# 6. Format prompt
formatted_prompt = few_shot_prompt.format(new_issue=new_pipeline_issue)

# 7. Initialize Groq LLM
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# 8. Invoke LLM
system_msg = SystemMessage(content=formatted_prompt)
result = llm.invoke([system_msg])

print("🔎 Pipeline Issue:")
print(new_pipeline_issue)
print("\n🤖 AI Sentiment Analysis:\n")
print(result.content)
