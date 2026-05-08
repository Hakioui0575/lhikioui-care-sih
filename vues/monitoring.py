import streamlit as st
import time
import numpy as np
import plotly.graph_objects as go

def afficher_page():
    # --- EN-TÊTE PROFESSIONNEL ---
    st.title(":material/monitor_heart: Unité de Soins Intensifs (IoT)")
    st.markdown("Simulation des capteurs biométriques en temps réel (Monitoring Continu).")

    # 1. Mémoire pour le graphique (les 20 dernières secondes)
    if 'historique_ecg' not in st.session_state:
        st.session_state.historique_ecg = [75] * 20 

    # 2. Boutons de contrôle stylisés avec icônes Material
    col_btn1, col_btn2 = st.columns(2)
    demarrer = col_btn1.button(":material/power: Activer le monitoring", use_container_width=True)
    arreter = col_btn2.button(":material/power_off: Suspendre le système", use_container_width=True)

    st.markdown("---")

    # 3. Les "Écrans Vides" que l'on va rafraîchir en boucle
    ecran_metriques = st.empty()
    ecran_graphique = st.empty()

    # 4. Le moteur du temps réel !
    if demarrer:
        # On simule 100 secondes
        for i in range(100): 
            # On invente un nouveau battement de cœur
            nouveau_pouls = np.random.randint(60, 95)
            
            # Petite chance d'avoir une anomalie cardiaque (Tachycardie) !
            if np.random.random() > 0.85: 
                nouveau_pouls = np.random.randint(120, 160)

            # On met à jour la mémoire du graphique
            st.session_state.historique_ecg.append(nouveau_pouls)
            st.session_state.historique_ecg.pop(0) 

            # --- MISE À JOUR VISUELLE (SANS EMOJIS) ---
            with ecran_metriques.container():
                col_m1, col_m2, col_m3 = st.columns(3)
                
                if nouveau_pouls > 100:
                    col_m1.error(f":material/warning: Pouls : {nouveau_pouls} bpm (CRITIQUE)")
                else:
                    col_m1.success(f":material/favorite: Pouls : {nouveau_pouls} bpm (Normal)")
                    
                col_m2.info(f":material/water_drop: Tension : {np.random.randint(110, 130)}/80 mmHg")
                col_m3.info(f":material/air: SpO2 (Oxygène) : {np.random.randint(95, 100)} %")

            # --- GRAPHIQUE STYLE "MONITEUR D'HÔPITAL" ---
            fig = go.Figure(data=go.Scatter(
                y=st.session_state.historique_ecg,
                mode='lines', # On enlève les points pour un aspect plus fluide
                line=dict(color='#00FF00', width=4, shape='spline'), # Vert Néon, ligne courbée
            ))
            
            # Personnalisation du fond en noir médical
            fig.update_layout(
                title="Électrocardiogramme (ECG) en direct", 
                height=350, 
                yaxis_range=[40, 180],
                plot_bgcolor='black', # Fond du graphique noir
                paper_bgcolor='rgba(0,0,0,0)', # Fond de la page transparent
                font=dict(color="#00FF00"), # Texte en vert néon
                margin=dict(l=20, r=20, t=40, b=20)
            )
            
            # On ajoute une grille vert foncé très discrète (comme sur les vrais moniteurs)
            fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#113311', visible=False)
            fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#113311')
            
            # On affiche le graphique dans l'écran vide
            ecran_graphique.plotly_chart(fig, use_container_width=True)

            # Le secret du temps réel : On met le code en pause pendant 1 seconde
            time.sleep(1)