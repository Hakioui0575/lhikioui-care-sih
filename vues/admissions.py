import streamlit as st
import pandas as pd
import os
import datetime

def afficher_page():
    # --- EN-TÊTE PROFESSIONNEL ---
    st.title(":material/person_add: Gestion des Admissions")
    st.markdown("Veuillez renseigner les informations cliniques et administratives du patient.")

    fichier_patients = "Data/base_patients.csv"

    # Définition de TOUTES les colonnes nécessaires pour le dossier et l'IA
    colonnes = [
        "ID", "Nom", "Âge", "Sexe", "Glucose", "IMC", "Tension", 
        "Cholesterol", "Creatinine", "eGFR", "Couverture", "Ville", "Antécédents"
    ]

    # Chargement ou création de la base de données
    if os.path.exists(fichier_patients):
        df_hopital = pd.read_csv(fichier_patients)
    else:
        df_hopital = pd.DataFrame(columns=colonnes)

    # --- FORMULAIRE D'ADMISSION ---
    with st.form("formulaire_admission"):
        st.subheader(":material/badge: Identité du patient")
        nom_patient = st.text_input("Nom et Prénom")
        
        col_age, col_sexe = st.columns(2)
        age_patient = col_age.number_input("Âge", min_value=0, max_value=120, value=30)
        sexe_patient = col_sexe.selectbox("Sexe", ["Homme", "Femme"])

        st.subheader(":material/monitor_heart: Constantes Physiologiques")
        # On utilise 3 colonnes pour rendre le formulaire plus compact et pro
        c1, c2, c3 = st.columns(3)
        glucose = c1.number_input("Glucose (mg/dL)", 0, 250, 90)
        bmi = c2.number_input("IMC", min_value=10.0, max_value=60.0, value=22.0)
        tension = c3.number_input("Tension (mmHg)", min_value=0, max_value=200, value=120)
        
        c4, c5, c6 = st.columns(3)
        cholesterol = c4.number_input("Cholestérol (mg/dL)", 0, 300, 180)
        creatinine = c5.number_input("Créatinine (mg/L)", 0.0, 10.0, 0.9, step=0.1)
        egfr = c6.number_input("eGFR (Débit de filtration)", 0, 150, 90)

        st.subheader(":material/folder_open: Administratif & Antécédents")
        col_cnss, col_ville = st.columns(2)
        type_couverture = col_cnss.selectbox("Couverture Médicale", ["AMO / CNSS", "RAMED / AMO Tadamon", "CNOPS", "Assurance Privée", "Sans Couverture"])
        ville_residence = col_ville.selectbox("Ville de Résidence", ["Casablanca", "Rabat", "Marrakech", "Fès", "Tanger", "Agadir", "Autre"])
        
        antecedents_diabete = st.radio("Antécédents familiaux de maladies chroniques ?", ["Oui", "Non"], horizontal=True)

        st.markdown("<br>", unsafe_allow_html=True)
        # Bouton stylisé prenant toute la largeur
        bouton_sauvegarder = st.form_submit_button(":material/save: Créer le dossier médical", use_container_width=True)

    # --- SAUVEGARDE DES DONNÉES ---
    if bouton_sauvegarder:
        if nom_patient == "":
            st.error(":material/error: Le champ 'Nom et Prénom' est obligatoire.")
        else:
            # Génération d'un ID unique automatique (ex: PT-20260507-1430)
            nouvel_id = f"PT-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}"
            
            nouveau_patient = pd.DataFrame([{
                "ID": nouvel_id,
                "Nom": nom_patient,
                "Âge": age_patient,
                "Sexe": sexe_patient,
                "Glucose": glucose,
                "IMC": bmi,
                "Tension": tension,
                "Cholesterol": cholesterol,
                "Creatinine": creatinine,
                "eGFR": egfr,
                "Couverture": type_couverture,
                "Ville": ville_residence,
                "Antécédents": antecedents_diabete
            }])
            
            df_hopital = pd.concat([df_hopital, nouveau_patient], ignore_index=True)
            df_hopital.to_csv(fichier_patients, index=False)
            
            st.success(f":material/check_circle: Le dossier de {nom_patient} a été créé avec succès (ID: {nouvel_id}).")

    # --- REGISTRE INTERACTIF ---
    st.markdown("---")
    st.subheader(":material/manage_accounts: Registre des Patients (Édition activée)")
    st.info(":material/info: Double-cliquez sur n'importe quelle cellule pour la modifier. Sélectionnez une ligne et appuyez sur 'Suppr' pour l'effacer.")

    if not df_hopital.empty:
        df_modifie = st.data_editor(
            df_hopital, 
            use_container_width=True, 
            num_rows="dynamic", 
            key="editeur_patients"
        )
        
        # Vérification des modifications
        if not df_hopital.equals(df_modifie):
            df_modifie.to_csv(fichier_patients, index=False)
            st.success(":material/sync: Base de données synchronisée avec succès.")
            st.rerun() 
            
    else:
        st.warning(":material/warning: Le registre des patients est actuellement vide.")