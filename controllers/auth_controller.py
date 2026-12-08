from models.auth_model import creer_compte, verifier_connexion


def inscrire_utilisateur(email, mot_de_passe, confirmation):
    """Vérifie les informations puis crée le compte."""

    if mot_de_passe != confirmation:
        return False, "Les deux mots de passe ne correspondent pas."

    return creer_compte(email, mot_de_passe)


def connecter_utilisateur(email, mot_de_passe):
    """Vérifie les identifiants de l'utilisateur."""

    if verifier_connexion(email, mot_de_passe):
        return True, "Connexion réussie."

    return False, "Adresse e-mail ou mot de passe incorrect."


def deconnecter_utilisateur():
    """Réinitialise les informations de connexion."""
    import streamlit as st

    st.session_state["utilisateur_connecte"] = False
    st.session_state["email_utilisateur"] = ""