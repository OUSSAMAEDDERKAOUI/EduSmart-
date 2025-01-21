import streamlit as st
from utils.session import logout


def sidebar(role: str):
    st.sidebar.title("📚 EduSmart")

    if role == "admin":
        menu = ["Dashboard", "Articles", "Utilisateurs"]
    else:
        menu = ["Dashboard", "Quiz", "Résultats"]

    page = st.sidebar.radio(
        "Menu",
        menu,
        key="main_sidebar" 
    )


    st.divider()
    if st.button("🚪 Déconnexion"):
        logout()
        st.experimental_rerun()
    return page
