import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Avantage du pays hôte",
    page_icon="⚽",
    layout="wide"
)

st.title("L'avantage de jouer à domicile")

st.write("""
Cette page étudie l'éventuel avantage sportif dont bénéficient
les pays organisateurs de la Coupe du monde.

L'objectif est de comparer leurs performances lorsqu'ils accueillent
la compétition avec celles réalisées lors des éditions organisées
par d'autres pays.
""")

# Chargement des données
df = pd.read_csv("outputs/fifa_prepared.csv")
# Sélection des pays ayant déjà organisé une Coupe du monde
df_pays_hotes = df[df["Team_Harmonized"].isin(
    df[df["Host"] == True]["Team_Harmonized"].unique()
)]

# Séparer les participations à domicile et à l'extérieur
df_hote = df_pays_hotes[df_pays_hotes["Host"] == True]
df_non_hote = df_pays_hotes[df_pays_hotes["Host"] == False]

# Calculer les taux de victoire
taux_victoire_hote = df_hote["Win"].sum() / df_hote["Games Played"].sum() * 100
taux_victoire_non_hote = df_non_hote["Win"].sum() / df_non_hote["Games Played"].sum() * 100

st.header("Les performances des pays organisateurs")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Participations en tant que pays hôte",
        len(df_hote)
    )

with col2:
    st.metric(
        "Victoires par match à domicile",
        f"{taux_victoire_hote:.1f} %"
    )

with col3:
    st.metric(
        "Victoires par match hors domicile",
        f"{taux_victoire_non_hote:.1f} %"
    )
    

donnees_victoires = pd.DataFrame({
    "Situation": ["À domicile", "Hors domicile"],
    "Taux de victoire": [
        taux_victoire_hote,
        taux_victoire_non_hote
    ]
})

st.bar_chart(
    donnees_victoires,
    x="Situation",
    y="Taux de victoire"
)

st.header("L'avantage à domicile selon les pays")

st.caption(
    "Pour chaque pays ayant organisé au moins une Coupe du monde "
    "et participé à au moins une édition à l'extérieur."
)

# Classement moyen lorsque le pays organise la compétition
classement_hote = df_hote.groupby("Team_Harmonized")["Position"].mean().reset_index()

# Classement moyen lorsque le pays ne l'organise pas
classement_non_hote = df_non_hote.groupby("Team_Harmonized")["Position"].mean().reset_index()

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

st.dataframe(comparaison_pays, hide_index=True)


# Graphique interactif des écarts de classement
fig = px.bar(
    comparaison_pays,
    x="Ecart de classement",
    y="Team_Harmonized",
    orientation="h",
    hover_data=[
        "Position moyenne domicile",
        "Position moyenne extérieur"
    ],
    labels={
        "Ecart de classement": "Écart de classement moyen",
        "Team_Harmonized": "Pays"
    },
    title="Écart de classement moyen entre domicile et extérieur"
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig, use_container_width=True)