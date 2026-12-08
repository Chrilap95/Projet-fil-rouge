from models.fifa_model import charger_donnees, calculer_indicateurs, filtrer_edition
from views.accueil_view import afficher_accueil, afficher_edition
from views.auth_view import afficher_espace_utilisateur, afficher_telechargement


def afficher_page_accueil():
    # Afficher l'espace membre dans la barre latérale
    afficher_espace_utilisateur()

    # Récupérer les données
    df = charger_donnees()

    # Calculer les indicateurs
    indicateurs = calculer_indicateurs(df)

    # Afficher l'accueil et récupérer l'année sélectionnée
    annee_selectionnee = afficher_accueil(df, indicateurs)

    # Afficher la possibilité de télécharger le dataset
    afficher_telechargement(df)

    # Filtrer les données selon l'année choisie
    df_edition = filtrer_edition(df, annee_selectionnee)

    # Afficher les résultats de l'édition
    afficher_edition(df_edition, annee_selectionnee)