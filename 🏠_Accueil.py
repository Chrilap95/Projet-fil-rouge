import streamlit as st
from controllers.accueil_controller import afficher_page_accueil


# Configuration de la page
st.set_page_config(
    page_title="Coupes du monde de la FIFA",
    page_icon="⚽",
    layout="wide"
)

# Affichage de la page d'accueil
afficher_page_accueil()