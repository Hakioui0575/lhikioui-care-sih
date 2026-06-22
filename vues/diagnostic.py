import streamlit as st
import pandas as pd
import os
import datetime
from fpdf import FPDF
import io

# --- 1. GÉNÉRATEUR DE PDF PROFESSIONNEL ---
def generer_pdf_professionnel(patient, module, prediction, probabilite):
    pdf = FPDF()
    pdf.add_page()
    
    # En-tête : Logo et Titre
    try:
        pdf.image("assets/monlogo.png", x=10, y=10, w=35)
    except:
        pdf.set_font('Arial', 'B', 12)
        pdf.text(10, 20, "HÔPITAL LHIKIOUI")
    
    pdf.set_text_color(46, 125, 50) # Vert Médical
    pdf.set_font('Arial', 'B', 16)
    pdf.set_xy(80, 15)
    pdf.cell(0, 10, 'RAPPORT MEDICAL OFFICIEL', 0, 1, 'R')
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 5, f'Fait le : {datetime.date.today().strftime("%d/%m/%Y")}', 0, 1, 'R')
    pdf.ln(20)

    # Infos Patient
    pdf.set_font('Arial', 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, 'IDENTITE DU PATIENT', 0, 1, 'L')
    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 7, f"Nom complet : {patient['Nom']}", 0, 1)
    pdf.cell(0, 7, f"Age : {patient['Âge']} ans", 0, 1)
    pdf.cell(0, 7, f"ID Dossier : {patient.get('ID', patient.get('Identifiant', 'N/A'))}", 0, 1)
    pdf.ln(10)

    # Tableau des Constantes
    pdf.set_fill_color(232, 245, 233)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(95, 8, 'Parametre', 1, 0, 'C', True)
    pdf.cell(95, 8, 'Valeur', 1, 1, 'C', True)
    
    pdf.set_font('Arial', '', 10)
    pdf.cell(95, 8, "Tension Arterielle", 1); pdf.cell(95, 8, f"{patient['Tension']} mmHg", 1, 1)
    pdf.cell(95, 8, "Glycemie (Glucose)", 1); pdf.cell(95, 8, f"{patient['Glucose']} mg/dL", 1, 1)
    pdf.cell(95, 8, "Cholesterol", 1); pdf.cell(95, 8, f"{patient['Cholesterol']} mg/dL", 1, 1)
    pdf.cell(95, 8, "Indice de Masse Corporelle (IMC)", 1); pdf.cell(95, 8, f"{patient['IMC']}", 1, 1)
    pdf.ln(10)

    # Conclusion IA
    res_text = "RISQUE ELEVE / POSITIF" if prediction == 1 else "SANS ANOMALIE / NEGATIF"
    res_color = (211, 47, 47) if prediction == 1 else (46, 125, 50)
    
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, f'CONCLUSION DU DIAGNOSTIC IA ({module.upper()})', 0, 1, 'L')
    pdf.set_fill_color(245, 245, 245)
    pdf.set_text_color(*res_color)
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 15, f'  RESULTAT : {res_text}', 0, 1, 'L', True)
    
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Arial', 'I', 9)
    pdf.multi_cell(0, 7, f"\nNote : Ce diagnostic a ete etabli avec un score de confiance de {round(probabilite*100, 1)}%.")

    # Signature
    pdf.ln(15)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 10, 'Signature du Responsable du Service :', 0, 1, 'R')
    pdf.cell(0, 10, '__________________________', 0, 1, 'R')
    
    return pdf.output(dest='S').encode('latin-1')

# --- 2. FONCTION PRINCIPALE DE LA PAGE ---
def afficher_page():
    st.image("assets/IA.jpg", use_container_width=True)
    
    st.title(":material/psychology: Centre de Diagnostic IA")
    st.markdown("<p style='color: #666; font-size: 18px;'>Analyse prédictive et aide à la décision clinique.</p>", unsafe_allow_html=True)

    fichier_patients =  "Data/base_patients.csv"

    if not os.path.exists(fichier_patients) or os.stat(fichier_patients).st_size == 0:
        st.warning(":material/warning: Aucun dossier patient trouvé. Veuillez enregistrer un patient aux Admissions.")
        return

    df_patients = pd.read_csv(fichier_patients)

    # --- SÉLECTION DU PATIENT ---
    st.markdown("---")
    st.subheader(":material/person_search: 1. Identification du Patient")
    noms_patients = df_patients['Nom'].tolist()
    patient_selectionne = st.selectbox("Sélectionner un dossier :", noms_patients)

    donnees_patient = df_patients[df_patients['Nom'] == patient_selectionne].iloc[0]
    id_patient = donnees_patient.get('ID', donnees_patient.get('Identifiant', 'N/A'))
    
    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        c1.markdown(f":material/person: **Nom :** {donnees_patient['Nom']}")
        c2.markdown(f":material/calendar_today: **Âge :** {donnees_patient['Âge']} ans")
        c3.markdown(f":material/fingerprint: **ID :** {id_patient}")

    # --- SÉLECTION DU MODULE IA ---
    st.markdown("---")
    st.subheader(":material/settings_heart: 2. Protocole d'Analyse")
    module_choisi = st.radio(
        "Spécialité :",
        [":material/bloodtype: Diabète", ":material/favorite: Risque Cardiovasculaire", ":material/nephrology: Maladie Rénale"],
        horizontal=True
    )

    prediction = None
    probabilite = 0
    module_nom = ""

    # --- EXÉCUTION DES MODÈLES ---
    from sklearn.ensemble import RandomForestClassifier

    if "Diabète" in module_choisi:
        module_nom = "Dépistage Diabète"
        if st.button(":material/play_circle: Lancer l'analyse Diabète"):
            data = pd.read_csv("Data/diabetes.csv")
            model = RandomForestClassifier(n_estimators=100, random_state=42).fit(data[['Glucose', 'BMI']], data['Outcome'])
            input_ia = pd.DataFrame([[donnees_patient['Glucose'], donnees_patient['IMC']]], columns=['Glucose', 'BMI'])
            prediction = model.predict(input_ia)
            probabilite = model.predict_proba(input_ia)[0][1]
            
            # --- GARDE-FOU CLINIQUE (IMPORTANT) ---
            if donnees_patient['Glucose'] >= 126:
                prediction[0] = 1 
                st.warning(":material/priority_high: Alerte clinique : Hyperglycémie détectée (≥ 126 mg/dL). Risque confirmé indépendamment de l'IA.")

    elif "Cardiovasculaire" in module_choisi:
        module_nom = "Risque Cardiovasculaire"
        rythme = st.slider("Rythme Cardiaque au repos (bpm) :", 40, 180, 75)
        if st.button(":material/play_circle: Lancer l'analyse Cardio"):
            data = pd.read_csv("Data/cardio.csv")
            model = RandomForestClassifier(n_estimators=100, random_state=42).fit(data[['Age', 'Tension', 'Cholesterol', 'Rythme_Cardiaque_Repos']], data['Risque_Cardio'])
            input_ia = pd.DataFrame([[donnees_patient['Âge'], donnees_patient['Tension'], donnees_patient['Cholesterol'], rythme]], columns=['Age', 'Tension', 'Cholesterol', 'Rythme_Cardiaque_Repos'])
            prediction = model.predict(input_ia)
            probabilite = model.predict_proba(input_ia)[0][1]

    elif "Rénale" in module_choisi:
        module_nom = "Fonction Rénale"
        if st.button(":material/play_circle: Lancer l'analyse Rénale"):
            data = pd.read_csv("Data/rein.csv")
            model = RandomForestClassifier(n_estimators=100, random_state=42).fit(data[['Age', 'Tension', 'Creatinine', 'eGFR']], data['Risque_Renal'])
            input_ia = pd.DataFrame([[donnees_patient['Âge'], donnees_patient['Tension'], donnees_patient['Creatinine'], donnees_patient['eGFR']]], columns=['Age', 'Tension', 'Creatinine', 'eGFR'])
            prediction = model.predict(input_ia)
            probabilite = model.predict_proba(input_ia)[0][1]

    # --- RÉSULTATS ET RAPPORT ---
    if prediction is not None:
        st.markdown("---")
        st.subheader(":material/assignment: 3. Résultats et Rapport Médical")
        
        res_text = "RISQUE ÉLEVÉ" if prediction[0] == 1 else "SANS ANOMALIE"
        res_color = "#d32f2f" if prediction[0] == 1 else "#2e7d32"
    
        with st.container(border=True):
            col_l, col_r = st.columns([1, 2])
            with col_l:
                try: st.image("assets/monlogo.png", width=120)
                except: st.markdown("### LOGO")
            with col_r:
                st.markdown(f"<div style='text-align: right;'><h2 style='color: #1B5E20; margin:0;'>HÔPITAL LHIKIAOUI CARE</h2><p style='margin:0;'>Unité de Santé Numérique</p><p style='margin:0;'>{datetime.date.today().strftime('%d/%m/%Y')}</p></div>", unsafe_allow_html=True)
            
            st.markdown("---")
            st.write(f"**EXAMEN :** {module_nom.upper()} | **PATIENT :** {donnees_patient['Nom']}")
            
            st.table(pd.DataFrame({
                "Indicateur": ["Tension", "Glucose", "Cholestérol", "IMC"],
                "Valeur": [f"{donnees_patient['Tension']} mmHg", f"{donnees_patient['Glucose']} mg/dL", f"{donnees_patient['Cholesterol']} mg/dL", f"{donnees_patient['IMC']}"]
            }))
            
            st.markdown(f"<div style='background-color: #f8f9fa; padding: 20px; border-left: 10px solid {res_color}; border-radius: 5px;'><h3 style='color: {res_color}; margin: 0;'>CONCLUSION : {res_text}</h3><p style='margin: 5px 0;'>Probabilité IA : {round(probabilite*100, 1)}%</p></div>", unsafe_allow_html=True)
            st.markdown("<br><p style='text-align: right;'>Signature du Spécialiste<br>__________________________</p>", unsafe_allow_html=True)

        # Bouton PDF
        pdf_data = generer_pdf_professionnel(donnees_patient, module_nom, prediction[0], probabilite)
        st.download_button(
            label=":material/picture_as_pdf: Télécharger le Rapport PDF Officiel",
            data=pdf_data,
            file_name=f"Rapport_{donnees_patient['Nom']}.pdf",
            mime="application/pdf",
            use_container_width=True
        )