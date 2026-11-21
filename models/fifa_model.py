import pandas as pd


def charger_donnees():
    """Charge le jeu de données préparé."""
    df = pd.read_csv("outputs/fifa_prepared.csv")
    return df

def calculer_indicateurs(df):
    nombre_editions = df["Year"].nunique()
    nombre_pays = df["Team_Harmonized"].nunique()
    pays_hotes = df[df["Host"] == True]["Team_Harmonized"].nunique()
    nombre_matchs = int(df["Games Played"].sum() / 2)

    return nombre_editions, nombre_pays, pays_hotes, nombre_matchs

def filtrer_edition(df, annee):
    df_edition = df[df["Year"] == annee]
    return df_edition