from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# 1. Load environment variables (GROQ_API_KEY)
load_dotenv(find_dotenv())

# 2. Initialize Groq LLM
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile"
)

# 3. Batch messages (each inner list = one request)
# batch_messages = [
#     [
#         SystemMessage(content="You are a helpful assistant that translates English to Kannada."),
#         HumanMessage(content="Hi How are you")
#     ],
#     [
#         SystemMessage(content="You are a helpful assistant that translates English to Telugu."),
#         HumanMessage(content="Hi How are you")
#     ],
# ]
batch_messages = [
    [
        SystemMessage(
            content=(
                "You are a translation engine.\n"
                "Translate the input from English to Kannada.\n"
                "Return ONLY the translated sentence.\n"
                "Do NOT add explanations."
            )
        ),
        HumanMessage(content="Do you have vegan options?")
    ],
    [
        SystemMessage(
            content=(
                "You are a translation engine.\n"
                "Translate the input from English to Kannada.\n"
                "Return ONLY the translated sentence.\n"
                "Do NOT add explanations."
            )
        ),
        HumanMessage(content="Do you have vegan options?")
    ],
]

# 4. Run batch generation
batch_result = llm.generate(batch_messages)

# 5. Print results cleanly
for i, generation_group in enumerate(batch_result.generations, start=1):
    print(f"\n🔹 Batch Result {i}:")
    for generation in generation_group:
        print(generation.message.content)
