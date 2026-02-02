import pandas as pd

dataset_path = "extraction/final_simplified_dataset.csv"
df = pd.read_csv(dataset_path)

# Afficher le nombre de lignes restantes
print(f"Nombre de lignes : {len(df)}")

# Vérifier les colonnes restantes et afficher les valeurs nulles si présentes
print("Valeurs manquantes par colonne après nettoyage :")
print(df.isnull().sum())

# Filtrer les lignes où des éléments sont nuls
df_null = df[df.isnull().any(axis=1)]

# Afficher les lignes avec des valeurs nulles
if not df_null.empty:
    print("Lignes avec des valeurs nulles :")
    print(df_null)
else:
    print("Aucune ligne avec des valeurs nulles.")
