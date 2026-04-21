import numpy as np
import pandas as pd

# a) Generiere die Daten

# Setze einen zufälligen Seed für Reproduzierbarkeit
np.random.seed(42)

# Erzeuge 100 Werte für Feature1 (Mittelwert 20, Standardabweichung 5)
feature1 = np.random.normal(loc=20, scale=5, size=100)

# Erzeuge 100 Werte für Feature2 (Mittelwert 30, Standardabweichung 5)
feature2 = np.random.normal(loc=30, scale=5, size=100)

# Kombiniere die Features in einen DataFrame zur besseren Darstellung
data = pd.DataFrame({
    'Feature1': feature1,
    'Feature2': feature2
})

# b) Berechne Mittelwert und Standardabweichung für jedes Feature
means = data.mean()
stds = data.std()

print("Mittelwerte vor Standardisierung:\n", means)
print("\nStandardabweichungen vor Standardisierung:\n", stds)

# c) Standardisiere jedes Feature
# Formel: (x - Mittelwert) / Standardabweichung
standardized_data = (data - means) / stds

# d) Gib die ersten 5 standardisierten Datensätze aus
print("\nErste 5 standardisierte Datensätze:\n", standardized_data.head())