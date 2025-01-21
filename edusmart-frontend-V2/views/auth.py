import streamlit as st
from api.auth_api import login_api
from utils.session import login

def render():
    st.title("🔐 Connexion EduSmart")

    email = st.text_input("Email")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):
        try:
            user = login_api(email, password)
            st.write(user)
            login(user)
        except Exception as e:
            st.error("Identifiants incorrects")
