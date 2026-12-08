import streamlit as st

from controllers.auth_controller import (
    inscrire_utilisateur,
    connecter_utilisateur,
    deconnecter_utilisateur
)


def afficher_espace_utilisateur():
    """Affiche les formulaires de connexion et d'inscription."""

    # Initialisation de la session
    if "utilisateur_connecte" not in st.session_state:
        st.session_state["utilisateur_connecte"] = False

    if "email_utilisateur" not in st.session_state:
        st.session_state["email_utilisateur"] = ""

    st.sidebar.subheader("Espace membre")

    # Si l'utilisateur est connecté
    if st.session_state["utilisateur_connecte"]:

        st.sidebar.success(
            f"Connecté : {st.session_state['email_utilisateur']}"
        )

        if st.sidebar.button("Se déconnecter"):
            deconnecter_utilisateur()
            st.rerun()

        return True

    # Si l'utilisateur n'est pas connecté
    choix = st.sidebar.radio(
        "Votre espace",
        ["Connexion", "Créer un compte"]
    )

    if choix == "Connexion":

        with st.sidebar.form("formulaire_connexion"):

            email = st.text_input("Adresse e-mail")
            mot_de_passe = st.text_input(
                "Mot de passe",
                type="password"
            )

            bouton = st.form_submit_button("Se connecter")

            if bouton:
                succes, message = connecter_utilisateur(
                    email,
                    mot_de_passe
                )

                if succes:
                    st.session_state["utilisateur_connecte"] = True
                    st.session_state["email_utilisateur"] = email.strip().lower()
                    st.rerun()
                else:
                    st.error(message)

    else:

        with st.sidebar.form("formulaire_inscription"):

            email = st.text_input("Adresse e-mail")
            mot_de_passe = st.text_input(
                "Choisir un mot de passe",
                type="password"
            )
            confirmation = st.text_input(
                "Confirmer le mot de passe",
                type="password"
            )

            bouton = st.form_submit_button("Créer mon compte")

            if bouton:
                succes, message = inscrire_utilisateur(
                    email,
                    mot_de_passe,
                    confirmation
                )

                if succes:
                    st.success(message)
                    st.info("Vous pouvez maintenant vous connecter.")
                else:
                    st.error(message)

    return False


def afficher_telechargement(df):
    """Permet aux utilisateurs connectés de télécharger le dataset."""

    st.subheader("Télécharger le jeu de données complet")

    if st.session_state.get("utilisateur_connecte", False):

        fichier_csv = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="Télécharger le dataset CSV",
            data=fichier_csv,
            file_name="fifa_prepared.csv",
            mime="text/csv"
        )

    else:
        st.info(
            "Connectez-vous ou créez un compte pour accéder au téléchargement."
        )