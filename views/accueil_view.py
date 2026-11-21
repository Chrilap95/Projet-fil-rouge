import streamlit as st


def afficher_accueil(df, indicateurs):
    # Titre principal
    st.title("Coupes du monde de football (1930-2022)")

    # Présentation du projet
    st.write("""
    Bienvenue dans cette application consacrée à l'analyse des Coupes du monde de football de 1930 à 2022.

    Ce projet a pour objectif d'explorer les résultats historiques de la compétition,
    d'étudier l'avantage du pays organisateur et de présenter un focus sur l'équipe de France.
    """)

    st.divider()

    # Présentation du jeu de données
    st.header("Présentation des données")
    st.write("Voici le jeu de données nettoyé utilisé pour les analyses.")

    # Indicateurs clés
    nombre_editions, nombre_pays, pays_hotes, nombre_matchs = indicateurs

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Éditions", nombre_editions)
    with col2:
        st.metric("Pays participants", nombre_pays)
    with col3:
        st.metric("Pays organisateurs", pays_hotes)
    with col4:
        st.metric("Matchs disputés", nombre_matchs)

    # Jeu de données complet
    st.subheader("Jeu de données complet")

    nombre_lignes = st.slider(
        "Nombre de lignes à afficher",
        min_value=5,
        max_value=len(df),
        value=20
    )

    st.dataframe(df.head(nombre_lignes))

    st.divider()

    # Exploration par édition
    st.header("Explorer une Coupe du monde")

    annees = sorted(df["Year"].unique())

    annee_selectionnee = st.selectbox(
        "Choisir une édition",
        annees
    )

    return annee_selectionnee


def afficher_edition(df_edition, annee_selectionnee):

    # Identifier le ou les pays organisateurs
    pays_organisateurs = df_edition[
        df_edition["Host"] == True
    ]["Team_Harmonized"].unique()

    # Afficher les informations de l'édition
    st.subheader(f"Coupe du monde {annee_selectionnee}")

    st.write(
        "Pays organisateur(s) : " + ", ".join(pays_organisateurs)
    )

    colonnes_a_afficher = [
        "Position", "Team", "Team_Harmonized",
        "Games Played", "Win", "Draw", "Loss",
        "Goals For", "Goals Against", "Goal Difference", "Points"
    ]

    st.dataframe(df_edition[colonnes_a_afficher], hide_index=True)