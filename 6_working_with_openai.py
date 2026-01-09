from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# response = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {"role": "user", "content": "Explain DevOps in one simple sentence."}
#     ]
# )

# print(response.choices[0].message.content)
# response = client.chat.completions.create(
#     model="gpt-4o-mini",
#     messages=[
#         {
#             "role": "user",
#             "content": """
#             1. What is LangChain? Explain in 50 words.
#             2. What is RAG? Explain in 50 words.
#             3. Give one real DevOps use case for LLMs.
#             """
#         }
#     ]
# )

# print(response.choices[0].message.content)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a senior DevOps engineer."},
        {"role": "user", "content": "Explain LangChain in simple terms."},
        {"role": "user", "content": "Now explain RAG with a real example."},
        {"role": "user", "content": "How is this useful in DevOps?"}
    ]
)

print(response.choices[0].message.content)
