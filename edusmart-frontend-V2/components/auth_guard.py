import streamlit as st
from utils.session import is_authenticated, init_session

def protect_page(required_role=None):
    
    init_session()

    if not is_authenticated():
        st.warning("🔒 Veuillez vous connecter pour accéder à cette page")
        st.switch_page("pages/1_Login.py")
        st.stop()

    if required_role and st.session_state.get("role") != required_role:
        st.error("❌ Vous n’avez pas les droits pour accéder à cette page")
        st.switch_page("pages/1_Login.py")
        st.stop()
