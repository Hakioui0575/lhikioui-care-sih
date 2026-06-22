import streamlit as st
import pandas as pd
import os
import plotly.express as px

def afficher_page():
    # --- EN-TÊTE ---
    st.title(":material/analytics: Tableau de Bord Analytique")
    st.markdown("Analyse visuelle et indicateurs clés de performance (KPIs).")

    fichier_csv = "Data/base_patients.csv"

    # Sécurité : Vérifier si le fichier existe
    if not os.path.exists(fichier_csv) or os.stat(fichier_csv).st_size == 0:
        st.info(":material/hourglass_empty: Le tableau de bord s'activera dès l'enregistrement du premier patient.")
        return

    try:
        df = pd.read_csv(fichier_csv)
    except Exception:
        st.error(":material/error: Erreur de lecture de la base de données.")
        return

    if df.empty:
        st.warning(":material/warning: La base de données est actuellement vide.")
        return

    # --- SECTION 1 : Les indicateurs (KPIs) ---
    # Utilisation d'un conteneur avec bordure pour un effet "Carte" professionnel
    with st.container(border=True):
        col_a, col_b, col_c, col_d = st.columns(4)
        with col_a:
            st.metric("Total Patients", len(df))
        with col_b:
            st.metric("Âge Moyen", f"{round(df['Âge'].mean(), 1)} ans")
        with col_c:
            st.metric("Tension Moy. (mmHg)", round(df['Tension'].mean(), 1))
        with col_d:
            # Ajout automatique de la moyenne de glucose si la colonne existe
            if 'Glucose' in df.columns:
                st.metric("Glycémie Moy. (mg/dL)", round(df['Glucose'].mean(), 1))

    st.markdown("<br>", unsafe_allow_html=True)

    # --- SECTION 2 : Graphiques d'Analyse ---
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            # Histogramme : Bleu clinique standard pour une bonne lisibilité
            fig_age = px.histogram(
                df, x="Âge", 
                title="Distribution Démographique (Âge)",
                color_discrete_sequence=['#1f77b4'] 
            )
            fig_age.update_layout(margin=dict(l=20, r=20, t=40, b=20))
            st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        with st.container(border=True):
            # Camembert : Couleurs contrastées (Bleu Nuit et Corail)
            col_genre = "Sexe" if "Sexe" in df.columns else "Genre"
            if col_genre in df.columns:
                fig_sexe = px.pie(
                    df, names=col_genre, 
                    title="Répartition par Genre",
                    color_discrete_sequence=['#2C3E50', '#E74C3C'] 
                )
                fig_sexe.update_layout(margin=dict(l=20, r=20, t=40, b=20))
                st.plotly_chart(fig_sexe, use_container_width=True)

    # --- SECTION 3 : Corrélation Clinique ---
    st.markdown("### :material/scatter_plot: Analyse Clinique Croisée")
    
    with st.container(border=True):
        # Scatter : Échelle de couleur "Bleu vers Rouge" pour l'âge (Heatmap intuitive)
        fig_scatter = px.scatter(
            df, x="Glucose", y="Tension", 
            color="Âge", size="IMC",
            title="Corrélation : Glycémie vs Tension Artérielle (Bulle = IMC)",
            color_continuous_scale='Bluered' 
        )
        fig_scatter.update_layout(margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_scatter, use_container_width=True)