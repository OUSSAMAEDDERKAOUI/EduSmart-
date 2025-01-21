# views/user/results.py
import streamlit as st
from api.quiz_api import get_my_results
from components.sidebar import sidebar
from utils.session import is_authenticated

def render():
    if not is_authenticated():
        st.warning("Veuillez vous connecter")
        st.stop()


    st.title("📊 Mes résultats")
    # st.session_state.get('username', '')
    try:
        user_id=st.session_state.user
        st.write(user_id)
        results = get_my_results(user_id)
        # st.write(results)
    except Exception:
        st.error("Erreur lors du chargement des résultats")
        return

    if not results:
        st.info("Aucun quiz soumis")
        return

    for quiz in results:
        with st.expander(
            f"📝 {quiz['article_title']} — {quiz['score']} / {quiz['max_score']}"
        ):
            st.write(f"📅 Date : {quiz['submitted_at']}")

            questions = quiz.get("details", {}).get("questions", [])
            if not questions:
                st.info("Pas de détails disponibles")
                continue

            for idx, q in enumerate(questions):
                st.markdown(f"**Q{idx+1}. {q['question']}**")

                if q.get("correct"):
                    st.success("✔ Bonne réponse")
                else:
                    st.error("❌ Mauvaise réponse")

                if "feedback" in q:
                    st.info(q["feedback"])
