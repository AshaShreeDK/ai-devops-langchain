from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

# Load environment variables
load_dotenv(find_dotenv())

# Initialize Groq LLM
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

# Target languages
TARGET_LANGUAGES = ["Kannada", "Telugu", "Hindi"]

# Load input sentences
with open("batchprocess/input_sentences.txt", "r") as f:
    sentences = [line.strip() for line in f if line.strip()]

# Build batch messages
batch_messages = []

for sentence in sentences:
    for language in TARGET_LANGUAGES:
        batch_messages.append(
            [
                SystemMessage(
                    content=(
                        "You are a translation engine.\n"
                        f"Translate the input from English to {language}.\n"
                        "Return ONLY the translated sentence.\n"
                        "Do NOT add explanations."
                    )
                ),
                HumanMessage(content=sentence)
            ]
        )

# Run batch generation (THIS MUST COME FIRST)
batch_result = llm.generate(batch_messages)

# Write results to file
with open("batchprocess/output_translations.txt", "w", encoding="utf-8") as f:
    index = 0
    for sentence in sentences:
        f.write(f"\nOriginal: {sentence}\n")
        for language in TARGET_LANGUAGES:
            f.write(f"{language}: {batch_result.generations[index][0].message.content}\n")
            index += 1

# Optional: print results to terminal
index = 0
for sentence in sentences:
    print(f"\n🔹 Original: {sentence}")
    for language in TARGET_LANGUAGES:
        print(f"{language}: {batch_result.generations[index][0].message.content}")
        index += 1
