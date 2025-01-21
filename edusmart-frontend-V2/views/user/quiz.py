
import streamlit as st
from api.article_api import list_articles
from api.quiz_api import generate_quiz,submit_quiz


def render():

    if "user" not in st.session_state:
        st.warning("Vous devez être connecté pour accéder aux quiz")
        st.stop()
    
    user_id = st.session_state.user  
    st.title("QCM et Quiz interactifs")
    
    
    articles = st.session_state.get("articles", [])
    
    if not articles:
        st.info("Aucun article trouvé")
    else:
        for article in articles:
            st.markdown(f"### {article['title']}")
            st.write(f"URL : {article['url']}")
    
           
            generate_key = f"generate_{article['id']}"
            if st.button(f"Générer le quiz pour {article['title']}", key=generate_key):
                try:
                    quiz = generate_quiz(article_id=article['id'], user_id=user_id)
                    # st.write(quiz)
                    st.session_state[f"quiz_{article['id']}"] = quiz
                    st.success("Quiz généré !")
                except Exception as e:
                    st.error(f"Erreur génération quiz : {e}")
    
            quiz_key = f"quiz_{article['id']}"
            if quiz_key in st.session_state:
                quiz = st.session_state[quiz_key]
                questions = quiz.get("questions", [])
    
                if not questions:
                    st.info("Aucune question disponible pour ce quiz.")
                    continue
                
                st.markdown("#### Questions")
                if f"answers_{article['id']}" not in st.session_state:
                    st.session_state[f"answers_{article['id']}"] = {}
    
                for idx, q in enumerate(questions):
                    answer_key = f"{article['id']}_{idx}"
                    if 'options' in q:  
                        st.session_state[f"answers_{article['id']}"][answer_key] = st.radio(
                            f"{idx+1}. {q['question']}",
                            options=q['options'],
                            key=answer_key
                        )
                    else:  
                        st.session_state[f"answers_{article['id']}"][answer_key] = st.text_input(
                            f"{idx+1}. {q['question']}",
                            key=answer_key
                        )
    
                from api.quiz_api import submit_quiz
    
            submit_key = f"submit_{article['id']}"
            if st.button(f"Soumettre le quiz {article['title']}", key=submit_key):
                user_answers = []
                for idx, q in enumerate(questions):
                    answer_key = f"{article['id']}_{idx}"
                    user_answer = st.session_state[f"answers_{article['id']}"].get(answer_key, "")
                    user_answers.append({"question_idx": idx, "answer": user_answer})
                
                try:
                    token = st.session_state.get("token", None)
                    result = submit_quiz(quiz_id=quiz['quiz_id'], answers=user_answers, token=token)
                    
                    st.success(f"Quiz soumis ! Score : {result['score']} / {result['max_score']}")
                    st.markdown("### Feedback")
                    for q in result.get('questions', []):
                       st.write(f"Q: {q['question']}")
                       if 'answer' in q:
                           st.info(f"Bonne réponse : {q['answer']}" )
                except Exception as e:
                    st.error(f"Erreur soumission quiz : {e}")
            