import pandas as pd

def read_csv(dateipfad):
    df = pd.read_csv(dateipfad)
    zeilen, spalten = df.shape
    print(f"Zeilen: {zeilen}, Spalten: {spalten}")
    head = df.head()
    print(f"Head: {head}")
    print(df.mean(numeric_only=True))

read_csv("datei.csv")


