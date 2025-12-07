import streamlit as st

# Charger le texte
with open("nature.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Découper le texte en phrases
sentences = text.split('.')

# Streamlit
st.title("Chatbot Nature")
user_input = st.text_input("Posez une question sur la nature :")

if user_input:
    # Recherche simple : on retourne la première phrase contenant un mot clé
    response = next((s.strip() for s in sentences if user_input.lower() in s.lower()), "Désolé, je n'ai pas compris.")
    st.write(response)
