import os
import re

# === Dossier contenant les fichiers bruts extraits ===
input_folder = r"textes_extraits"

# === Dossier de sortie des fichiers nettoyés ===
output_folder = os.path.join(input_folder, "cleaned")
os.makedirs(output_folder, exist_ok=True)

# === Liste de caractères/symboles à supprimer ===
CHAR_TO_REMOVE = ["•", "–", "►", "\xa0", "\uf0b7", "\u200b", "●", "▪", "◆"]

def clean_text(text):
    # 1. Supprimer les caractères indésirables
    for c in CHAR_TO_REMOVE:
        text = text.replace(c, " ")

    # 2. Supprimer les lignes vides excessives
    text = re.sub(r'\n{2,}', '\n', text)

    # 3. Supprimer les entêtes/pieds de page génériques (ex: "Page X sur Y", "Document RH", etc.)
    text = re.sub(r'Page \d+ sur \d+', '', text, flags=re.IGNORECASE)
    text = re.sub(r'Document RH.*', '', text, flags=re.IGNORECASE)

    # 4. Nettoyer les espaces multiples
    text = re.sub(r'[ \t]{2,}', ' ', text)

    return text.strip()

# === Boucle sur tous les fichiers .txt ===
for filename in os.listdir(input_folder):
    if filename.endswith(".txt"):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        with open(input_path, "r", encoding="utf-8") as infile:
            raw_text = infile.read()

        cleaned = clean_text(raw_text)

        with open(output_path, "w", encoding="utf-8") as outfile:
            outfile.write(cleaned)

        print(f"✅ Nettoyé : {filename}")

print("\nTous les fichiers ont été nettoyés et enregistrés dans :", output_folder)
