import os
import requests

# Chargement depuis .env
from dotenv import load_dotenv
load_dotenv()

AZURE_SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
AZURE_SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
AZURE_SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX")

def rechercher_documents_pertinents(question, top_k=3):
    url = f"{AZURE_SEARCH_ENDPOINT}/indexes/{AZURE_SEARCH_INDEX}/docs/search?api-version=2023-07-01-Preview"

    headers = {
        "Content-Type": "application/json",
        "api-key": AZURE_SEARCH_KEY
    }

    data = {
        "search": question,
        "queryType": "semantic",
        "top": top_k,
        "captions": "extractive",
        "answers": "extractive"
    }


    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    results = response.json()["value"]

    documents = {}
    for doc in results:
        nom = doc.get("title", "unknown.txt")

        extrait = doc.get("@search.captions", [{}])[0].get("text", "")
        documents[nom] = extrait


    return documents
