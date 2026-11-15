import streamlit as st 
import pandas as pd
# Configuration de la page
st.set_page_config(
    page_title="Coupes du monde de la FIFA",
    page_icon="⚽",
    layout="wide"
)


# Titre principal
st.title("Coupes du monde de football (1930-2022)")

# Présentation du projet
st.write("""
Bienvenue dans cette application consacrée à l'analyse des Coupes du monde de football de 1930 à 2022.

Ce projet a pour objectif d'explorer les résultats historiques de la compétition,
d'étudier l'avantage du pays organisateur et de présenter un focus sur l'équipe de France.
""")
# Chargement des données
df = pd.read_csv("outputs/fifa_prepared.csv")

st.divider()

# Présentation du jeu de données
st.header("Présentation des données")

st.write("Voici le jeu de données nettoyé utilisé pour les analyses.")

# Indicateurs clés
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Éditions", df["Year"].nunique())

with col2:
    st.metric("Pays participants", df["Team_Harmonized"].nunique())

with col3:
    pays_hotes = df[df["Host"] == True]["Team_Harmonized"].nunique()
    st.metric("Pays organisateurs", pays_hotes)

with col4:
    nombre_matchs = int(df["Games Played"].sum() / 2)
    st.metric("Matchs disputés", nombre_matchs)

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

# Sélection de l'année
annees = sorted(df["Year"].unique())

annee_selectionnee = st.selectbox(
    "Choisir une édition",
    annees
)

# Filtrer les données selon l'année sélectionnée
df_edition = df[df["Year"] == annee_selectionnee]

# Identifier le ou les pays organisateurs
pays_organisateurs = df_edition[
    df_edition["Host"] == True
]["Team_Harmonized"].unique()

# Afficher les informations de l'édition
st.subheader(f"Coupe du monde {annee_selectionnee}")

st.write(
    "Pays organisateur(s) : " + ", ".join(pays_organisateurs)
)

# Afficher les résultats
colonnes_a_afficher = [
    "Position", "Team", "Team_Harmonized",
    "Games Played", "Win", "Draw", "Loss",
    "Goals For", "Goals Against", "Goal Difference", "Points"
]

st.dataframe(df_edition[colonnes_a_afficher], hide_index=True)