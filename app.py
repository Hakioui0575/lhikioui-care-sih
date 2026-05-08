import streamlit as st
import pandas as pd

# On importe toujours tes fichiers enfants
from vues import dashboard, admissions, diagnostic, monitoring 

# ==========================================
# 0. CONFIGURATION & DESIGN (Doit toujours être en premier !)
# ==========================================
st.set_page_config(page_title="Lhikiaoui Care - SIH", layout="wide")

# CSS Personnalisé - Thème Vert Médical
st.markdown("""
    <style>
    /* Couleur de la barre latérale */
    [data-testid="stSidebar"] {
        background-color: #E8F5E9;
    }
    /* Boutons en Vert Médical */
    .stButton>button {
        border-radius: 8px;
        background-color: #2E7D32;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1B5E20;
        border: none;
        color: white;
    }
    /* Style des titres */
    h1, h2, h3 {
        color: #1B5E20 !important;
    }
    /* Personnalisation des cartes (Metrics) */
    div[data-testid="stMetricValue"] {
        color: #2E7D32;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 1. LA MÉMOIRE DE L'APPLICATION
# ==========================================
if "utilisateur_connecte" not in st.session_state:
    st.session_state["utilisateur_connecte"] = False
    st.session_state["role"] = ""
    st.session_state["nom"] = ""

# ==========================================
# 2. LA PORTE D'ENTRÉE (Page de Connexion)
# ==========================================
# ==========================================
# 2. LA PORTE D'ENTRÉE (Page de Connexion)
# ==========================================
if st.session_state["utilisateur_connecte"] == False:
    
    # --- INJECTION CSS POUR L'IMAGE EN ARRIÈRE-PLAN ---
    # --- INJECTION CSS POUR L'IMAGE EN ARRIÈRE-PLAN (VERSION FIGÉE) ---
    # --- INJECTION CSS POUR VERROUILLER TOTALEMENT L'ÉCRAN ---
    st.markdown("""
        <style>
        /* 1. Bloquer complètement la molette (Désactiver le scroll) */
        html, body, [data-testid="stAppViewContainer"], .stApp {
            overflow: hidden !important; 
            background-image: url("https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?q=80&w=2053&auto=format&fit=crop");
            background-size: cover !important;
            background-position: center !important;
            background-attachment: fixed !important;
        }

        /* 2. Forcer le centrage vertical parfait (plus besoin de <br>) */
        [data-testid="block-container"] {
            display: flex;
            flex-direction: column;
            justify-content: center;
            height: 100vh; /* Prend exactement 100% de la hauteur de ton écran */
            padding-top: 0 !important;
            padding-bottom: 0 !important;
        }

        /* 3. Masquer la barre d'en-tête de Streamlit */
        [data-testid="stHeader"] {
            display: none !important;
        }
        
        /* 4. Rendre le formulaire blanc et flottant */
        [data-testid="stForm"] {
            background-color: rgba(255, 255, 255, 0.95);
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0px 10px 30px rgba(0, 0, 0, 0.5);
        }
        
        /* 5. Masquer la barre latérale */
        [data-testid="stSidebar"] {
            display: none !important;
        }
        </style>
        """, unsafe_allow_html=True)
    
    # L'écran de connexion (directement les colonnes, plus besoin des <br>)
    col1, col2, col3 = st.columns([1, 2, 1]) 
    
    with col2:
        with st.form("form_connexion"):
            # ... (le reste de ton formulaire reste identique)
            st.title(":material/lock: Portail Sécurisé")
            st.markdown("<p style='color: #666;'>Authentification requise pour l'accès au SIH.</p>", unsafe_allow_html=True)
            st.markdown("---")
            identifiant_saisi = st.text_input("Identifiant Collaborateur")
            # ... (suite du code)
            mot_de_passe_saisi = st.text_input("Mot de passe", type="password")
            
            st.markdown("<br>", unsafe_allow_html=True)
            bouton_connexion = st.form_submit_button(":material/login: Se Connecter", use_container_width=True)
            
            if bouton_connexion:
                try:
                    df_personnel = pd.read_csv("personnel.csv")
                    utilisateur = df_personnel[(df_personnel['Identifiant'] == identifiant_saisi) & (df_personnel['Mot_de_passe'] == mot_de_passe_saisi)]
                    
                    if not utilisateur.empty:
                        st.session_state["utilisateur_connecte"] = True
                        st.session_state["role"] = utilisateur.iloc[0]['Role']
                        st.session_state["nom"] = utilisateur.iloc[0]['Nom']
                        st.success(":material/check_circle: Authentification validée. Chargement...")
                        st.rerun() 
                    else:
                        st.error(":material/error: Identifiant ou mot de passe non reconnu.")
                except FileNotFoundError:
                    st.error(":material/warning: Base de registre 'personnel.csv' inaccessible.")

# ==========================================
# 3. L'INTÉRIEUR DE L'HÔPITAL (Si accès autorisé)
# ==========================================
# ... (le reste de ton code avec le 'else:' reste exactement pareil)

# ==========================================
# 3. L'INTÉRIEUR DE L'HÔPITAL (Si accès autorisé)
# ==========================================
else:
    # --- MENU DE NAVIGATION LATÉRAL ---
    with st.sidebar:
        # Logo de l'hôpital en haut de la barre
        try:
            st.image("hopitalh.png", use_container_width=True)
        except:
            st.markdown("<h2 style='text-align: center; color: #2E7D32;'>LHIKIAOUI CARE</h2>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Encart Utilisateur Professionnel
        st.markdown(f"""
        <div style="background-color: #C8E6C9; padding: 15px; border-radius: 8px; border-left: 5px solid #2E7D32;">
            <p style="margin: 0; font-size: 12px; color: #1B5E20;">Session Active</p>
            <p style="margin: 0; font-weight: bold; font-size: 16px; color: #1B5E20;">{st.session_state['nom']}</p>
            <p style="margin: 0; font-size: 14px; color: #2E7D32;"><i>{st.session_state['role']}</i></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)

        # --- GESTION DES DROITS (La vraie sécurité) ---
        onglets_disponibles = [":material/folder_shared: Dossiers Patients"] 
        
        if st.session_state["role"] == "Directeur":
            onglets_disponibles.insert(0, ":material/dashboard: Tableau de Bord")
            
        if st.session_state["role"] in ["Directeur", "Medecin"]:
            onglets_disponibles.append(":material/biotech: Diagnostic IA")
            onglets_disponibles.append(":material/monitor_heart: Soins Intensifs")

        # Affichage du menu sans le mot "Navigation" (plus sobre)
        page_choisie = st.radio("Menu Principal", onglets_disponibles, label_visibility="collapsed")
        
        st.markdown("---")
        
        # Le bouton de déconnexion
        if st.button(":material/logout: Fermer la session", use_container_width=True):
            st.session_state["utilisateur_connecte"] = False
            st.session_state["role"] = ""
            st.session_state["nom"] = ""
            st.rerun()

    # --- LE ROUTAGE DES PAGES ---
    # Cette partie se déroule dans la page principale (à droite de la barre latérale)
    if page_choisie == ":material/dashboard: Tableau de Bord":
        dashboard.afficher_page() 

    elif page_choisie == ":material/folder_shared: Dossiers Patients":
        admissions.afficher_page() 

    elif page_choisie == ":material/biotech: Diagnostic IA":
        diagnostic.afficher_page()
        
    elif page_choisie == ":material/monitor_heart: Soins Intensifs":
        monitoring.afficher_page()