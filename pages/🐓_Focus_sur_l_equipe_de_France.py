import streamlit as st
from controllers.france_controller import afficher_page_france

st.set_page_config(
    page_title="Focus sur l'équipe de France",
    page_icon="🐓",
    layout="wide"
)

afficher_page_france()
