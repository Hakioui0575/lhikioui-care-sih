# Lhikioui Care - Système d'Information Hospitalier (SIH) 🏥

Ce projet est une application web interactive développée avec **Python** et **Streamlit**. Il s'agit d'un Système d'Information Hospitalier (SIH) complet, intégrant la gestion des données médicales et des modules de diagnostic assistés par l'Intelligence Artificielle.

Ce dépôt a été conçu pour mettre en pratique des compétences en Ingénierie du Digital et Intelligence Artificielle appliquées à la Santé. L'architecture du projet et les outils utilisés démontrent une capacité à concevoir des solutions techniques adaptées aux exigences des directions des systèmes d'information (DSI) d'entités de santé (telles que Mibtech ou Akdital).

## 🚀 Fonctionnalités Principales

* **Gestion des Admissions** : Interface sécurisée pour l'enregistrement et le suivi des données cliniques et administratives des patients.
* **Diagnostic par IA** : Utilisation de modèles de Machine Learning (RandomForest) pour l'aide au diagnostic sur des pathologies spécifiques (diabète, maladies cardiovasculaires, néphrologie).
* **Tableaux de Bord (Monitoring)** : Visualisation de données et d'indicateurs clés de performance hospitalière via des graphiques interactifs.
* **Génération de Rapports** : Création automatique de dossiers et rapports médicaux au format PDF.

## 🛠️ Stack Technique

* **Langage** : Python 3.x
* **Interface Web** : Streamlit
* **Analyse et Manipulation de Données** : Pandas, NumPy
* **Visualisation** : Plotly Express
* **Machine Learning** : Scikit-Learn
* **Génération PDF** : FPDF

## 📂 Architecture du Projet

```text
lhikioui-care-sih/
│
├── assets/                   # Ressources visuelles (Logos, images)
├── Data/                     # Bases de données au format CSV (patients, personnel, pathologies)
├── scripts/                  # Scripts Python pour la génération des jeux de données
├── vues/                     # Fichiers des différentes pages de l'application (dashboard, admissions, diagnostic)
│
├── app.py                    # Point d'entrée principal de l'application sécurisée
├── requirements.txt          # Liste des dépendances et bibliothèques
└── README.md                 # Documentation du projet