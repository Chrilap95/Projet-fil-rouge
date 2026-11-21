from models.fifa_model import charger_donnees
from models.france_model import (
    preparer_donnees_france,
    preparer_evolution_france
)
from views.france_view import (
    afficher_indicateurs_france,
    afficher_evolution_classement,
    afficher_performances_offensives,
    afficher_historique_france
)


def afficher_page_france():
    # Charger les données
    df = charger_donnees()

    # Préparer les données de la France et les indicateurs
    df_france, indicateurs = preparer_donnees_france(df)

    # Préparer les données des graphiques
    df_evolution = preparer_evolution_france(df_france)

    # Afficher les différentes parties de la page
    afficher_indicateurs_france(indicateurs)
    afficher_evolution_classement(df_evolution)
    afficher_performances_offensives(df_evolution)
    afficher_historique_france(df_france)
