import os
import openai
from dotenv import load_dotenv

load_dotenv()

client = openai.AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2023-07-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def envoyer_a_gpt(messages, engine="chatbot-gpt4"):
    response = client.chat.completions.create(
        model=engine,
        messages=messages,
        temperature=0.6
    )
    return response.choices[0].message.content
