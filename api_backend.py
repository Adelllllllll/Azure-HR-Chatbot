from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from retriever import rechercher_documents_pertinents
from prompt_builder import construire_prompt
from chatbot_gpt import envoyer_a_gpt
import json
import os
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Optional

# Charger le fichier JSON contenant les profils employés
with open("cleaned_hr_dataset.json", "r", encoding="utf-8") as f:
    EMPLOYES = [json.loads(line) for line in f]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Autorise tous les domaines pour test local
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Schéma d'entrée attendu par l'API (accepte historique)
class QuestionRequest(BaseModel):
    question: str
    nom: str
    historique: Optional[List[Dict]] = None

# Fonction pour retrouver un employé par nom
def get_profil_employe(nom):
    for emp in EMPLOYES:
        if emp.get("nom", "").lower() == nom.lower():
            return emp
    return None

@app.post("/ask")
def ask(req: QuestionRequest):
    try:
        question = req.question
        profil = get_profil_employe(req.nom)
        if not profil:
            raise HTTPException(status_code=404, detail="Employé non trouvé")

        docs = rechercher_documents_pertinents(question)
        prompt = construire_prompt(
            question,
            documents=docs,
            profil=profil,
            all_profils=EMPLOYES
        )

        # Utiliser l'historique envoyé par le frontend si présent
        messages = req.historique if req.historique else [
            {"role": "system", "content": "Tu es un assistant RH compétent. Tu réponds toujours à partir des documents fournis. Si tu ne sais pas, tu le dis clairement."}
        ]
        # Remplacer le dernier message "user" par un message contenant le prompt enrichi
        # (le dernier élément de la liste historique est la question brute envoyée côté JS)
        if messages and messages[-1]["role"] == "user":
            messages[-1]["content"] = prompt

        reponse = envoyer_a_gpt(messages)

        return {
            "reponse": reponse,
            "sources": list(docs.keys()),
            "profil": profil
        }

    except Exception as e:
        print("❌ ERREUR BACKEND :", e)
        raise HTTPException(status_code=500, detail="Erreur interne : " + str(e))
