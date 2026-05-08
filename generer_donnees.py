import pandas as pd
import numpy as np

print("Création de la base de données médicale en cours...")

# On génère 500 patients fictifs pour entraîner notre IA
np.random.seed(42)
n_patients = 500

df = pd.DataFrame({
    'Age': np.random.randint(21, 80, n_patients),
    'Glucose': np.random.randint(70, 200, n_patients),
    'BMI': np.random.uniform(18.0, 45.0, n_patients),
    'BloodPressure': np.random.randint(50, 110, n_patients)
})

# Logique de santé simplifiée : Si Glucose > 125 et IMC > 30 = Risque de Diabète (1)
df['Outcome'] = np.where((df['Glucose'] > 125) & (df['BMI'] > 30), 1, 0)

# Ajout d'un peu d'imprévu pour que l'IA réfléchisse vraiment
bruit = np.random.choice([0, 1], size=n_patients, p=[0.85, 0.15])
df['Outcome'] = np.where(bruit == 1, 1 - df['Outcome'], df['Outcome']) 

# Sauvegarde du fichier
df.to_csv("diabetes.csv", index=False)
print("Succès ! Le fichier 'diabetes.csv' a été créé dans votre dossier.")