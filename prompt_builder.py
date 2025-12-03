def construire_prompt(question, documents, profil=None, all_profils=None, max_chars=1500):
    # 🔐 sécuriser la variable max_chars au cas où elle devient un str
    try:
        max_chars = int(max_chars)
    except Exception:
        max_chars = 1500

    prompt = (
        "Tu es un assistant RH intelligent.\n"
        "Tu dois répondre à la question suivante en t’appuyant uniquement sur les extraits fournis.\n"
        "Ne donne pas d’information inventée. Si la réponse ne figure pas dans les documents, dis-le clairement.\n"
        "À la fin de ta réponse, cite les documents que tu as utilisés.\n\n"
    )

    if profil:
        prompt += "### Informations sur le profil de l'utilisateur :\n"
        for k, v in profil.items():
            prompt += f"- {k} : {v}\n"
        prompt += "\n"

    if all_profils:
        prompt += "### Données connues sur les employés :\n"
        for personne in all_profils:
            nom = personne.get("nom", "Inconnu")
            poste = personne.get("poste", "Inconnu")
            salaire = personne.get("remuneration.salaire", "NC")
            conges = personne.get("conges.restants", "NC")
            manager = personne.get("Manager", "Non")
            formations_terminées = personne.get("formation.terminees", [])
            formations_requises = personne.get("formation.requises", [])
            dates = {
                k.replace("formation.dates_echeance.", ""): v
                for k, v in personne.items()
                if k.startswith("formation.dates_echeance.")
            }

            prompt += f"- {nom} : {poste}, {salaire} €, {conges} jours restants, Manager : {manager}\n"
            prompt += f"    ▪️ Formations terminées : {formations_terminées}\n"
            prompt += f"    ▪️ Formations requises  : {formations_requises}\n"
            prompt += f"    ▪️ Dates d’échéance :\n"
            for nom_f, date in dates.items():
                prompt += f"        • {nom_f} : {date}\n"
            prompt += "\n"

    
    prompt += "\n### Politique de confidentialité à respecter :\n"
    prompt += (
        "Tu dois traiter les informations RH de façon confidentielle selon les instructions suivantes :\n"
        " Si l'utilisateur demande des informations le concernant (par exemple son propre salaire, ses congés, ses formations), tu peux lui répondre.\n"
        " Si la question concerne un autre employé, tu as le droit de répondre seulement si la demande concerne : le nom, l'adresse mail, le poste, le departement et le statut de manager. Sinon, ne donne pas les informations confidentielles et explique poliment que tu ne peux pas répondre à ce type de demande.\n"
        "Les informations confidentielles sont par exemple : salaire, congés, formations suivies, dates d'échéance des formations, primes, etc. Lorsqu'il s'agit de ces informations, on ne peut pas les donner pour un autre utilisateur.\n"
    )

    prompt += "### Extraits disponibles :\n"
    for nom, contenu in documents.items():
        extrait = str(contenu)[:max_chars].strip()
        prompt += f"\n--- Document : {nom} ---\n{extrait}\n"

    prompt += "\n### Question :\n"
    prompt += question.strip() + "\n\n"

    prompt += (
        "### Instructions pour la réponse :\n"
        "- Donne une réponse claire, concise et professionnelle.\n"
        "- Si plusieurs documents sont en contradiction, dis-le.\n"
    )

    return prompt
