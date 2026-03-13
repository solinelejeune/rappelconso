import streamlit as st

# Titre de l'application
st.title("Ma première application Streamlit 🚀")

# Un simple texte
st.write("Bienvenue sur mon site ! Voici quelques widgets de base :")

# Ajout d'un bouton interactif
if st.button('Cliquez ici', key = 0):
    st.success("Bravo ! Vous venez d'interagir avec l'app.")

# Un curseur (slider)
age = st.slider("Choisissez un nombre", 0, 100, 25)
st.write(f"Vous avez sélectionné : {age}")

# Ajout d'un bouton interactif
if st.button('Cliquez ici'):
    st.success("Bravo ! Vous avez cliqué.")
