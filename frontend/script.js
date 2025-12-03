let username = "";
let historique = [
  {role: "system", content: "Tu es un assistant RH compétent. Tu réponds toujours à partir des documents fournis. Si tu ne sais pas, tu le dis clairement."}
];

function startChat() {
  const nameInput = document.getElementById('usernameInput').value.trim();
  if (nameInput !== "") {
    username = nameInput;
    document.getElementById('welcomeScreen').style.display = 'none';
    document.getElementById('chatContainer').style.display = 'block';
  } else {
    alert("Veuillez entrer votre nom pour continuer.");
  }
}

document.addEventListener("DOMContentLoaded", function () {
  const sendBtn = document.getElementById("sendBtn");
  const questionInput = document.getElementById("question");
  const convDiv = document.getElementById("conversation");

  sendBtn.addEventListener("click", async () => {
    const question = questionInput.value.trim();
    if (!question) {
      alert("Veuillez entrer une question.");
      return;
    }

    // Afficher la question dans l'UI
    const questionDiv = document.createElement("div");
    questionDiv.className = "message user";
    questionDiv.textContent = "👤 Vous : " + question;
    convDiv.appendChild(questionDiv);

    questionInput.value = "";

    // Ajouter la question à l'historique
    historique.push({role: "user", content: question});

    try {
      const res = await fetch("http://localhost:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          question: question,
          nom: username,
          historique: historique
        })
      });

      if (!res.ok) {
        throw new Error("Erreur serveur : " + res.statusText);
      }

      const data = await res.json();
      let reponse = data.reponse || "Pas de réponse.";

      // Supprimer la ligne "📄 Sources utilisées : ..." si elle existe dans la réponse
      reponse = reponse.replace(/[\n\s]*📄 Sources utilisées ?[:：][^\n]*/gi, "").trim();

      // Ajouter la réponse du bot à l'historique
      historique.push({role: "assistant", content: reponse});

      const botDiv = document.createElement("div");
      botDiv.className = "message bot";
      // Ajoute un saut de ligne avant les sources
      botDiv.innerHTML = `🤖 Bot : ${reponse}<br><br><small>📄 Sources : ${data.sources?.join(", ") || "aucune"}</small>`;
      convDiv.appendChild(botDiv);

      // Scroll toujours tout en bas après chaque nouveau message
      convDiv.scrollTop = convDiv.scrollHeight;
    } catch (error) {
      const errorDiv = document.createElement("div");
      errorDiv.className = "message error";
      errorDiv.textContent = "❌ Erreur : " + error.message;
      convDiv.appendChild(errorDiv);
      convDiv.scrollTop = convDiv.scrollHeight;
    }
  });
});
