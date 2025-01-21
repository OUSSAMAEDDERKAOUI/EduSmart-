import streamlit as st
from components.auth_guard import protect_page
from components.sidebar import sidebar
from api.article_api import create_article, generate_summary, translate_article, list_articles

protect_page()

# sidebar("user")

st.title("Articles")

def render():
    st.title("📊 Dashboard utilisateur")
    st.write(f"Bienvenue {st.session_state.get('username', '')}")

    with st.form("add_article_form"):
        st.subheader("Ajouter un nouvel article")
        url = st.text_input("URL de l'article")
        title = st.text_input("Titre")
        source_type = st.selectbox("Source", ["wikipedia", "pdf"])
        submitted = st.form_submit_button("Ajouter")

        if submitted:
            if not url or not title:
                st.warning("Veuillez remplir tous les champs")
            else:
                try:
                    user_id = int(st.session_state.user)
                    payload = {
                        "url": url,
                        "title": title,
                        "source_type": source_type,  
                        "user_id": user_id
                    }
                    response = create_article(payload)
                    st.success(f"Article ajouté : {response['title']}")
                except Exception as e:
                    st.error(f"Erreur : {e}")


    st.subheader("Vos articles")

    try:
        articles = st.session_state.articles
    except Exception as e:
        st.error(f"Impossible de récupérer les articles : {e}")
        articles = []

    if not articles:
        st.info("Aucun article trouvé")
    else:
        for article in articles:
            st.markdown(f"### {article['title']}")
            st.write(f"URL : {article['url']}")
            # st.write(f"Résumé : {article.get('summary_content', 'Pas encore résumé')}")
            summary = article.get("summary_content", "Pas encore résumé")
            
            max_len = 300
            if len(summary) > max_len:
                summary = summary[:max_len] + "..."
            
            st.write(f"Résumé : {summary}")

            col1, col2 = st.columns(2)

            # Résumé
            with col1:
                level = st.selectbox(f"Niveau résumé {article['id']}", ["short", "medium", "long"], key=f"level_{article['id']}")
                if st.button("Générer résumé", key=f"summary_{article['id']}"):
                    try:
                        st.write("Token JWT actuel:", st.session_state.token)
                        summary_resp = generate_summary(article['id'], level)
                        st.success("Résumé généré !")
                        st.write(summary_resp['content'])
                    except Exception as e:
                        st.error(f"Erreur résumé : {e}")

            # Traduction
            with col2:
                target_lang = st.selectbox(f"Langue traduction {article['id']}", ["fr", "en", "es"], key=f"lang_{article['id']}")
                if st.button("Traduire", key=f"translate_{article['id']}"):
                    try:
                        translate_resp = translate_article(article['id'], target_lang)
                        st.success(f"Traduction en {target_lang}")
                        st.write(translate_resp['content'])
                    except Exception as e:
                        st.error(f"Erreur traduction : {e}")
