
"""
LLM interface using Hugging Face Inference API (CHAT MODE)
Model: Mistral-7B-Instruct (FREE, online)
"""

from huggingface_hub import InferenceClient

HF_TOKEN = ""
MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.2"

client = InferenceClient(
    model=MODEL_NAME,
    token=HF_TOKEN
)


def generate_answer(context: str, question: str) -> str:
    messages = [
        {
            "role": "system",
            "content": "Tu es un assistant expert en systèmes RAG et graphes de connaissances."
        },
        {
            "role": "user",
            "content": f"""
Contexte :
{context}

Question :
{question}

Réponds de manière claire et concise.
"""
        }
    ]

    response = client.chat_completion(
        messages=messages,
        max_tokens=300,
        temperature=0.6,
        top_p=0.9
    )

    return response.choices[0].message.content.strip()
