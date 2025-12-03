import os
from docx import Document

# Dossier contenant les fichiers .docx
docx_folder = os.path.join(os.path.dirname(__file__), "data")

# Dossier de sortie pour les fichiers .txt
output_folder = os.path.join(docx_folder, "textes_extraits")
os.makedirs(output_folder, exist_ok=True)

# Parcourir les fichiers du dossier
for filename in os.listdir(docx_folder):
    if filename.endswith(".docx"):
        path = os.path.join(docx_folder, filename)
        doc = Document(path)

        # Extraire le texte
        full_text = "\n".join([para.text for para in doc.paragraphs])

        # Sauvegarder le texte dans un fichier .txt
        txt_filename = os.path.splitext(filename)[0] + ".txt"
        with open(os.path.join(output_folder, txt_filename), "w", encoding="utf-8") as f:
            f.write(full_text)

print("✅ Extraction terminée.")
