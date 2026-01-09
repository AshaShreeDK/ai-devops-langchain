# AI-DevOps-LangChain

This repository contains hands-on, production-oriented examples demonstrating how LangChain can be used in AI-driven DevOps workflows.  
The focus is on **core LangChain fundamentals**—prompts, chains, memory, and batch processing—implemented using real DevOps scenarios.

This repository is intentionally kept separate from RAG-based projects to maintain clear separation of concerns.

---

## Objectives

- Understand LangChain **prompt engineering patterns**
- Implement **chains** for structured, multi-step reasoning
- Use **conversation memory** correctly with modern LangChain APIs
- Process **batch workloads** efficiently using LLMs
- Apply LangChain concepts to **real DevOps use cases**

---

## Repository Structure

```text
AI-DevOps-LangChain/
├── langchain_prompts/
│   ├── basic_prompts.py
│   ├── role_based_prompts.py
│   ├── prompt_template.py
│   ├── few_shot_prompts.py
│   ├── few_shot_pipeline_sentiment.py
│   ├── save_prompt.py
│   └── chain_of_thought/
│       ├── docker_container_exit_cot.py
│       ├── jenkins_pipeline_pending_cot.py
│       ├── terraform_apply_stuck_cot.py
│       ├── linux_service_reboot_cot.py
│       └── ansible_playbook_partial_fail_cot.py
│
├── langchain_chains/
│   ├── llm_chain_basic.py
│   ├── sequential_chain_basic.py
│   ├── sequential_incident_analysis.py
│   ├── sequential_log_processing.py
│   └── sequential_interview_prep*.py
│
├── langchain_memory/
│   ├── conversation_buffer_openai.py
│   ├── window_memory_openai.py
│   └── summary_memory_openai.py
│
├── batchprocess/
│   ├── input_sentences.txt
│   ├── output_translations.txt
│   ├── pipeline_issues.txt
│   ├── run_batch_translation.py
│   ├── run_batch_multilingual.py
│   └── run_batch_pipeline_sentiment.py
│
├── prompt_configs/
│   ├── terraform_explain.yaml
│   ├── k8s_debug_cot.yaml
│   └── pipeline_sentiment.json
│
├── app.py
├── requirements.txt
└── README.md
LangChain Prompts

## LangChain Prompts

This section demonstrates different prompt engineering patterns using LangChain.

### Covered Prompt Types

- **Basic prompts** – simple single-input prompts
- **Role-based prompts** – system-role driven instructions
- **PromptTemplate** – reusable templates with variables
- **Few-shot prompting** – examples embedded in prompts
- **Chain-of-Thought (CoT)** – guided reasoning for debugging and analysis
- **Saved prompts** – YAML and JSON-based prompt configurations

### DevOps Scenarios Used

- Jenkins pipeline failures
- Docker container exits
- Terraform apply issues
- Linux service failures
- Kubernetes debugging
- CI/CD sentiment analysis

### LLM Providers

This project demonstrates usage with **multiple LLM providers** while keeping the LangChain orchestration layer consistent.

#### Supported Providers

- **OpenAI**
- **Groq**
- **Gemini**

The LangChain orchestration logic remains unchanged across providers.  
Only the backend LLM configuration differs, highlighting LangChain’s **provider-agnostic design**.

---

### Setup Instructions

- Create a `.env` file in the project root
- Add the required API keys as environment variables

Create a .env file with required API keys:

OPENAI_API_KEY=your_key
GROQ_API_KEY=your_key
GEMINI_API_KEY=your_key

### Design Principles

- **Clear separation of concerns**
- **No hard-coded secrets**
- **Reusable and readable code**
- **Feature-level Git commits**
- **Interview-friendly project structure**

---

### Intended Audience

- **DevOps engineers** learning GenAI
- **AI engineers** exploring LangChain fundamentals
- **Candidates** preparing for AI / DevOps interviews
- **Engineers** building production-grade AI workflows

---

### Future Enhancements

- **Agent-based workflows**
- **Monitoring and observability integration**
- **CI/CD automation using LLMs**
- **Integration with RAG pipelines** (maintained in a separate repository)

---

### Author

- **Asha**
- *AI DevOps & LangChain Practitioner*
