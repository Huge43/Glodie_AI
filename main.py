import json
from difflib import get_close_matches


# 1. GESTION DE LA MÉMOIRE
def charger_memoire(nom_fichier):
    try:
        with open(nom_fichier, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Si le fichier n'existe pas ou est vide, on crée la structure de base
        return {"questions": []}


def sauvegarder_memoire(nom_fichier, donnees):
    with open(nom_fichier, "w", encoding='utf-8') as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)


# 2. LOGIQUE DE COMPRÉHENSION
def trouver_meilleure_question(question_utilisateur, liste_questions):
    # Cherche une correspondance proche (seuil de 60%)
    correspondances = get_close_matches(question_utilisateur, liste_questions, n=1, cutoff=0.6)
    return correspondances[0] if correspondances else None


def obtenir_reponse(question_utilisateur, base_de_donnees):
    liste_des_questions = [q["question"] for q in base_de_donnees["questions"]]
    meilleure_correspondance = trouver_meilleure_question(question_utilisateur, liste_des_questions)

    if meilleure_correspondance:
        for q in base_de_donnees["questions"]:
            if q["question"] == meilleure_correspondance:
                return q["reponse"]
    return None


# 3. BOUCLE PRINCIPALE (LE CHATBOT)
def lancer_ia():
    nom_fichier = "cerveau.json"
    memoire = charger_memoire(nom_fichier)

    print("--- IA opérationnelle (tape 'quitter' pour arrêter) ---")

    while True:
        utilisateur = input("\nVous : ")

        if utilisateur.lower() == "quitter":
            print("IA : Au revoir !")
            break

        reponse = obtenir_reponse(utilisateur, memoire)

        if reponse:
            print(f"IA : {reponse}")
        else:
            print("IA : Je ne sais pas quoi répondre à cela. Peux-tu m'apprendre ?")
            nouvel_apprentissage = input("Tapez la réponse souhaitée (ou 'passer' pour ignorer) : ")

            if nouvel_apprentissage.lower() != "passer":
                # On ajoute la nouvelle connaissance à la mémoire
                memoire["questions"].append({
                    "question": utilisateur,
                    "reponse": nouvel_apprentissage
                })
                # On sauvegarde immédiatement sur le disque
                sauvegarder_memoire(nom_fichier, memoire)
                print("IA : Merci ! J'ai bien retenu cette information.")


# Lancement du programme
if __name__ == "__main__":
    lancer_ia()