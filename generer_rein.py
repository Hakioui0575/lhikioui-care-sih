import pandas as pd
import numpy as np

print("⏳ Création de la base de données Rénale...")

np.random.seed(42)
n_patients = 500

# Simulation de données médicales pour les reins
df_rein = pd.DataFrame({
    'Age': np.random.randint(20, 90, n_patients),
    'Tension': np.random.randint(90, 180, n_patients),
    'Creatinine': np.random.uniform(0.5, 5.0, n_patients), # Normal: 0.7-1.3
    'eGFR': np.random.randint(15, 120, n_patients)        # Normal: > 90
})

# Logique : Si Créatinine > 1.5 ET eGFR < 60 = Risque élevé (Insuffisance rénale)
df_rein['Risque_Renal'] = np.where((df_rein['Creatinine'] > 1.5) & (df_rein['eGFR'] < 60), 1, 0)

# On ajoute un peu de "bruit" pour que l'IA ne soit pas trop parfaite
bruit = np.random.choice([0, 1], size=n_patients, p=[0.9, 0.1])
df_rein['Risque_Renal'] = np.where(bruit == 1, 1 - df_rein['Risque_Renal'], df_rein['Risque_Renal'])

df_rein.to_csv("rein.csv", index=False)
print("✅ Le fichier 'rein.csv' est prêt !")