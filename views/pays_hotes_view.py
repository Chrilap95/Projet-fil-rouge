import streamlit as st
import pandas as pd
import plotly.express as px


def afficher_pays_hotes(
    df,
    df_hote,
    taux_victoire_hote,
    taux_victoire_non_hote,
    comparaison_pays
):
    # Titre et présentation
    st.title("L'avantage de jouer à domicile")
    st.write("""
    Cette page étudie l'éventuel avantage sportif dont bénéficient
    les pays organisateurs de la Coupe du monde.

    L'objectif est de comparer leurs performances lorsqu'ils accueillent
    la compétition avec celles réalisées lors des éditions organisées
    par d'autres pays.
    """)

    st.header("Les performances des pays organisateurs")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Participations en tant que pays hôte", len(df_hote))

    with col2:
        st.metric("Victoires par match à domicile", f"{taux_victoire_hote:.1f} %")

    with col3:
        st.metric("Victoires par match hors domicile", f"{taux_victoire_non_hote:.1f} %")

    donnees_victoires = pd.DataFrame({
        "Situation": ["À domicile", "Hors domicile"],
        "Taux de victoire": [taux_victoire_hote, taux_victoire_non_hote]
    })

    st.bar_chart(donnees_victoires, x="Situation", y="Taux de victoire")

    st.header("L'avantage à domicile selon les pays")

    st.caption(
        "Pour chaque pays ayant organisé au moins une Coupe du monde "
        "et participé à au moins une édition à l'extérieur."
    )

    st.dataframe(comparaison_pays, hide_index=True)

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

    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

    # Sélection d'une édition
    st.divider()
    st.header("Les résultats des pays organisateurs par édition")

    annees = sorted(df[df["Host"] == True]["Year"].unique())

    annee_selectionnee = st.selectbox(
        "Choisir une édition",
        annees
    )

    return annee_selectionnee


def afficher_resultats_edition(df_edition, annee):
    st.subheader(f"Résultats de l'édition {annee}")

    colonnes = [
        "Team_Harmonized",
        "Position",
        "Games Played",
        "Win",
        "Draw",
        "Loss",
        "Goals For",
        "Goals Against"
    ]

    st.dataframe(
        df_edition[colonnes],
        hide_index=True
    )

def afficher_carte_pays_hotes_champions(df_champions):
    st.header("Les pays champions du monde à domicile")

    st.write(
        "Six pays ont remporté la Coupe du monde en accueillant "
        "la compétition sur leur territoire."
    )

    fig = px.choropleth(
        df_champions,
        locations="Code ISO",
        color="Année",
        hover_name="Pays",
        hover_data={"Code ISO": False, "Année": True},
        color_continuous_scale="Reds",
        range_color=(1930, 1998),
        labels={"Année": "Année du titre"},
        title="Les pays organisateurs champions du monde"
    )

    fig.update_geos(
        projection_type="natural earth",
        showcoastlines=True,
        showland=True
    )

    fig.update_layout(
        coloraxis_showscale=False
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df_champions[["Pays", "Année"]], hide_index=True)
       