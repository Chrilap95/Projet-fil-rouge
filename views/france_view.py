import streamlit as st
import plotly.express as px


def afficher_indicateurs_france(indicateurs):
    st.title("Focus sur l'équipe de France")

    st.write("""
    Cette page retrace les performances de l'équipe de France
    lors des différentes éditions de la Coupe du monde de football,
    de 1930 à 2022.
    """)

    st.header("Les chiffres clés")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Participations", indicateurs["participations"])

    with col2:
        st.metric("Titres mondiaux", indicateurs["titres"])

    with col3:
        st.metric("Top 4", indicateurs["top_4"])

    with col4:
        st.metric("Matchs disputés", indicateurs["matchs"])


def afficher_evolution_classement(df_france):
    st.header("L'évolution des résultats de la France")

    fig = px.line(
        df_france,
        x="Year",
        y="Position",
        markers=True,
        hover_data=["Team"],
        labels={
            "Year": "Année",
            "Position": "Classement final"
        },
        title="Classement de la France à chaque Coupe du monde"
    )

    fig.update_yaxes(autorange="reversed", dtick=1)

    st.plotly_chart(fig, use_container_width=True)


def afficher_performances_offensives(df_evolution):
    st.header("Les performances offensives et défensives")

    fig = px.line(
        df_evolution,
        x="Year",
        y=["Buts marqués par match", "Buts encaissés par match"],
        markers=True,
        labels={
            "Year": "Année",
            "value": "Buts par match",
            "variable": "Indicateur"
        },
        title="Buts marqués et encaissés par match selon l'édition"
    )

    st.plotly_chart(fig, use_container_width=True)


def afficher_historique_france(df_france):
    st.header("L'historique des participations")

    colonnes = [
        "Year",
        "Position",
        "Games Played",
        "Win",
        "Draw",
        "Loss",
        "Goals For",
        "Goals Against"
    ]

    st.dataframe(
        df_france[colonnes],
        hide_index=True
    )
    