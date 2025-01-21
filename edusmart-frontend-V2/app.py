import streamlit as st
from utils.session import is_authenticated
from components.sidebar import sidebar

st.set_page_config(page_title="EduSmart", layout="wide")


if not is_authenticated():
    from views.auth import render
    render()
    st.stop()

role = st.session_state.role


page = sidebar(role)

if role == "user":
    if page == "Dashboard":
        from views.user.dashboard import render
        render()
    elif page == "Quiz":
        from views.user.quiz import render
        render()
    elif page == "Résultats":
        from views.user.results import render
        render()

elif role == "admin":
    if page == "Dashboard":
        from views.admin.dashboard import render
        render()
    elif page == "Articles":
        from views.admin.articles import render
        render()
    elif page == "Analytics":
        from views.admin.analytics import render
        render()
