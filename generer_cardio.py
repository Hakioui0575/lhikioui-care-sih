import pandas as pd
import numpy as np

print("Création de la base de données Cardiovasculaire en cours...")

np.random.seed(123)
n_patients = 500

# On génère des données réalistes pour le cœur
df_cardio = pd.DataFrame({
    'Age': np.random.randint(30, 90, n_patients),
    'Tension': np.random.randint(100, 180, n_patients),
    'Cholesterol': np.random.randint(150, 320, n_patients),
    'Rythme_Cardiaque_Repos': np.random.randint(50, 110, n_patients)
})

# Logique médicale simplifiée : Tension > 140 ET Cholestérol > 240 = Risque Cardiaque
df_cardio['Risque_Cardio'] = np.where((df_cardio['Tension'] > 140) & (df_cardio['Cholesterol'] > 240), 1, 0)

# On ajoute 15% de bruit pour forcer l'IA à réfléchir
bruit = np.random.choice([0, 1], size=n_patients, p=[0.85, 0.15])
df_cardio['Risque_Cardio'] = np.where(bruit == 1, 1 - df_cardio['Risque_Cardio'], df_cardio['Risque_Cardio'])

df_cardio.to_csv("cardio.csv", index=False)
print("✅ Succès ! Le fichier 'cardio.csv' est prêt.")