import streamlit as st
import pandas as pd

# Configuration de la page
st.set_page_config(page_title="Simplificateur RappelConso", layout="wide")

@st.cache_data # Pour éviter de recharger le fichier à chaque clic
def load_data():
    url = "https://www.data.gouv.fr/fr/datasets/r/a5bcbae9-0ad7-4815-856d-19c72c0d1c1c"
    # On charge les données (attention à l'encodage et au séparateur)
    df = pd.read_csv(url, sep=';', encoding='latin-1', on_bad_lines='skip')
    return df

df = load_data()

st.sidebar.header("🔍 Filtres")

# Filtre par catégorie de produit
categories = df['categorie_de_produit'].unique().tolist()
selected_cat = st.sidebar.multiselect("Catégorie(s)", categories)

# Filtre par risque
risques = df['nature_juridique_du_rappel'].unique().tolist()
selected_risk = st.sidebar.multiselect("Type de rappel", risques)

# Application des filtres
filtered_df = df.copy()
if selected_cat:
    filtered_df = filtered_df[filtered_df['categorie_de_produit'].isin(selected_cat)]
if selected_risk:
    filtered_df = filtered_df[filtered_df['nature_juridique_du_rappel'].isin(selected_risk)]

st.title("📢 Rappels Produits Simplifiés")
st.write(f"Il y a actuellement **{len(filtered_df)}** rappels correspondants à vos critères.")

for index, row in filtered_df.head(20).iterrows(): # On limite aux 20 premiers pour la fluidité
    with st.container():
        col1, col2 = st.columns([1, 3])
        
        with col1:
            # Si une image existe dans les données
            if pd.notna(row['lien_vers_la_photo']):
                st.image(row['lien_vers_la_photo'], width=150)
        
        with col2:
            st.subheader(f"{row['nom_de_la_marque_du_produit']} - {row['noms_des_modeles_ou_references']}")
            st.warning(f"**Risque :** {row['risques_encourus_par_le_consommateur']}")
            st.info(f"**Conduite à tenir :** {row['conduite_a_tenir_par_le_consommateur']}")
            
            # Bouton pour voir le détail officiel
            st.markdown(f"[🔗 Voir la fiche complète]({row['lien_vers_la_fiche_rappel']})")
        
        st.divider()
