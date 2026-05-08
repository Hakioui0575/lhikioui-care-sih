import pandas as pd

print("Création de la base de données du Personnel en cours...")

# On crée 3 employés avec des rôles différents
employes = [
    {"Identifiant": "admin", "Mot_de_passe": "boss2026", "Role": "Directeur", "Nom": "Mohamed"},
    {"Identifiant": "medecin1", "Mot_de_passe": "doc123", "Role": "Medecin", "Nom": "Dr. Alaoui"},
    {"Identifiant": "accueil", "Mot_de_passe": "sec123", "Role": "Secretaire", "Nom": "Amina"}
]

df_personnel = pd.DataFrame(employes)
df_personnel.to_csv("personnel.csv", index=False)

print("✅ Succès ! Le fichier 'personnel.csv' est prêt. La liste des invités est créée !")
