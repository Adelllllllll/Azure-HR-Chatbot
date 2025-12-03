from retriever import rechercher_documents_pertinents
from prompt_builder import construire_prompt
from chatbot_gpt import envoyer_a_gpt
import json

# Charger le fichier JSON contenant les profils employés
with open("cleaned_hr_dataset.json", "r", encoding="utf-8") as f:
    EMPLOYES = [json.loads(line) for line in f]


def main():
    print("🤖 Bienvenue dans le chatbot RH Azure (avec mémoire)")
    historique = [
        {"role": "system", "content": "Tu es un assistant RH compétent. Tu réponds toujours à partir des documents fournis dans la question. Si tu ne sais pas, tu le dis clairement."}
    ]

    while True:
        question = input("\n👤 Vous : ").strip()
        if question.lower() in ["exit", "quit", "stop"]:
            break

        docs = rechercher_documents_pertinents(question)
        prompt = construire_prompt(question, docs, all_profils=EMPLOYES)

        historique.append({"role": "user", "content": prompt})
        reponse = envoyer_a_gpt(historique)

        print("\n🤖 Bot :", reponse)

        historique.append({"role": "assistant", "content": reponse})

if __name__ == "__main__":
    main()
