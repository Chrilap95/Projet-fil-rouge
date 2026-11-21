import pandas as pd


def preparer_analyse_pays_hotes(df):

    # Sélectionner les pays ayant déjà organisé une Coupe du monde
    df_pays_hotes = df[df["Team_Harmonized"].isin(
        df[df["Host"] == True]["Team_Harmonized"].unique()
    )]

    # Séparer les participations à domicile et à l'extérieur
    df_hote = df_pays_hotes[df_pays_hotes["Host"] == True]
    df_non_hote = df_pays_hotes[df_pays_hotes["Host"] == False]

    # Calculer les taux de victoire
    taux_victoire_hote = (
        df_hote["Win"].sum() / df_hote["Games Played"].sum() * 100
    )

    taux_victoire_non_hote = (
        df_non_hote["Win"].sum() / df_non_hote["Games Played"].sum() * 100
    )

    # Calculer le classement moyen à domicile
    classement_hote = df_hote.groupby(
        "Team_Harmonized"
    )["Position"].mean().reset_index()

    # Calculer le classement moyen à l'extérieur
    classement_non_hote = df_non_hote.groupby(
        "Team_Harmonized"
    )["Position"].mean().reset_index()

    # Regrouper les deux résultats
    comparaison_pays = pd.merge(
        classement_hote,
        classement_non_hote,
        on="Team_Harmonized",
        suffixes=("_domicile", "_exterieur")
    )

    comparaison_pays = comparaison_pays.rename(columns={
        "Position_domicile": "Position moyenne domicile",
        "Position_exterieur": "Position moyenne extérieur"
    })

    # Calculer l'écart de classement
    comparaison_pays["Ecart de classement"] = (
        comparaison_pays["Position moyenne extérieur"]
        - comparaison_pays["Position moyenne domicile"]
    )

    comparaison_pays = comparaison_pays.round(1)

    # Trier les pays selon l'avantage observé
    comparaison_pays = comparaison_pays.sort_values(
        by="Ecart de classement",
        ascending=False
    )

    return (
        df_hote,
        taux_victoire_hote,
        taux_victoire_non_hote,
        comparaison_pays
    )

def filtrer_resultats_pays_hotes(df, annee):
    # Récupérer uniquement les pays organisateurs de l'édition choisie
    df_edition = df[
        (df["Year"] == annee) &
        (df["Host"] == True)
    ]

    return df_edition

def preparer_pays_hotes_champions(df):
    # Sélectionner les pays organisateurs ayant remporté la compétition
    df_champions = df[
        (df["Host"] == True) &
        (df["Position"] == 1)
    ][["Team_Harmonized", "Year"]].copy()

    # Renommer les colonnes
    df_champions = df_champions.rename(columns={
        "Team_Harmonized": "Pays",
        "Year": "Année"
    })

    # Associer chaque pays à son code ISO pour la carte Plotly
    codes_pays = {
        "Uruguay": "URY",
        "Italy": "ITA",
        "England": "GBR",
        "Germany": "DEU",
        "Argentina": "ARG",
        "France": "FRA"
    }

    df_champions["Code ISO"] = df_champions["Pays"].map(codes_pays)

    return df_champions
