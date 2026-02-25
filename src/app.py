import streamlit as st
from engine import get_rag_response

st.set_page_config(page_title="Juriste IA Tunisie", page_icon="⚖️")

st.title("⚖️ Assistant Juridique Tunisien")
st.caption("Expert en Droit du Travail et Conventions Collectives")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Posez votre question juridique ici..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyse des textes légaux en cours..."):
            response = get_rag_response(prompt)
            st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})