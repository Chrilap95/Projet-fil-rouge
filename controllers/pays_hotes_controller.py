from models.fifa_model import charger_donnees
from models.pays_hotes_model import (
    preparer_analyse_pays_hotes,
    filtrer_resultats_pays_hotes,
    preparer_pays_hotes_champions
)
from views.pays_hotes_view import (
    afficher_pays_hotes,
    afficher_resultats_edition,
    afficher_carte_pays_hotes_champions
)


def afficher_page_pays_hotes():
    # Charger les données
    df = charger_donnees()

    # Préparer les données de l'analyse générale
    (
        df_hote,
        taux_victoire_hote,
        taux_victoire_non_hote,
        comparaison_pays
    ) = preparer_analyse_pays_hotes(df)

    # Afficher l'analyse générale et récupérer l'année choisie
    annee_selectionnee = afficher_pays_hotes(
        df,
        df_hote,
        taux_victoire_hote,
        taux_victoire_non_hote,
        comparaison_pays
    )

    # Afficher les résultats de l'édition sélectionnée
    df_edition = filtrer_resultats_pays_hotes(df, annee_selectionnee)
    afficher_resultats_edition(df_edition, annee_selectionnee)

    # Préparer et afficher la carte des pays hôtes champions
    df_champions = preparer_pays_hotes_champions(df)
    afficher_carte_pays_hotes_champions(df_champions)
