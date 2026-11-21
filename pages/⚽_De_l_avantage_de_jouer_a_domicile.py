import streamlit as st
from controllers.pays_hotes_controller import afficher_page_pays_hotes

st.set_page_config(
    page_title="Avantage du pays hôte",
    page_icon="⚽",
    layout="wide"
)

afficher_page_pays_hotes()