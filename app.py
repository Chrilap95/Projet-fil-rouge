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

# Présentation du jeu de données
st.header("Présentation des données")

st.write("Voici le jeu de données nettoyé utilisé pour les analyses.")

st.dataframe(df)