import streamlit as st

def init_session():
    st.session_state.setdefault("authenticated", False)
    st.session_state.setdefault("token", None)
    st.session_state.setdefault("user_id", None)
    st.session_state.setdefault("username", None)
    st.session_state.setdefault("role", None)

def login(user):
    st.session_state.authenticated = True
    st.session_state.token = user["access_token"]
    st.session_state.user = user["user_id"]
    st.session_state.username = user["username"]
    st.session_state.role = user.get("role")  
    st.session_state.articles = user.get("articles", [])
    st.success("Connexion réussie")

def logout():
    st.session_state.clear()

def is_authenticated():
    init_session()
    return st.session_state.authenticated
