def preparer_donnees_france(df):
    # Sélectionner uniquement les participations de la France
    df_france = df[df["Team_Harmonized"] == "France"].copy()

    # Calculer les indicateurs généraux
    nombre_participations = len(df_france)
    nombre_titres = len(df_france[df_france["Position"] == 1])
    nombre_top_4 = len(df_france[df_france["Position"] <= 4])
    nombre_matchs = df_france["Games Played"].sum()
    nombre_victoires = df_france["Win"].sum()
    nombre_buts = df_france["Goals For"].sum()

    indicateurs = {
        "participations": nombre_participations,
        "titres": nombre_titres,
        "top_4": nombre_top_4,
        "matchs": nombre_matchs,
        "victoires": nombre_victoires,
        "buts": nombre_buts
    }

    return df_france, indicateurs


def preparer_evolution_france(df_france):
    # Trier les participations par année
    df_evolution = df_france.sort_values("Year").copy()

    # Calculer les moyennes de buts par match
    df_evolution["Buts marqués par match"] = (
        df_evolution["Goals For"] / df_evolution["Games Played"]
    )

    df_evolution["Buts encaissés par match"] = (
        df_evolution["Goals Against"] / df_evolution["Games Played"]
    )

    return df_evolution