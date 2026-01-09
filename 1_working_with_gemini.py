from dotenv import load_dotenv

load_dotenv()

from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

response = client.models.generate_content(
    # model="gemini-2.5-flash", contents="Explain few words about the indian name Asha"
    # model="gemini-2.5-flash", contents="Explain what is LangChain in 100 words",
    model="gemini-2.5-flash", contents="what is RAG can you please explain in 100 words"
)
print(response.text)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="""
    1. What is LangChain? Explain in 100 words.
    2. What is RAG? Explain in 100 words.
    """
)

print(response.text)
