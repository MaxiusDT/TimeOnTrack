import pandas as pd

# Charger le dataset
input_path = '../classification/train-trips-dataset.csv'
df = pd.read_csv(input_path)

# Filtrer uniquement les lignes où is_valid == 1
df = df[df['is_valid'] == 1]

# Fonction pour générer les tags
def tag_sentences(row):
    sentence = row['phrase'].lower()
    departure = str(row['departure']).lower()
    destination = str(row['destination']).lower()
    intermediate_stops = str(row['intermediate_stops']).lower() if pd.notna(row['intermediate_stops']) else ''
 
    # Initialisation des tags
    words = sentence.split()
    tags = ['O'] * len(words)
 
    # Marquer les villes
    def tag_city(city, tag_prefix):
        if city:
            city_words = city.split()
            for i in range(len(words)):
                if words[i:i + len(city_words)] == city_words:
                    tags[i] = f"B-{tag_prefix}"
                    for j in range(1, len(city_words)):
                        tags[i + j] = f"I-{tag_prefix}"
 
    tag_city(departure, 'DEP')
    tag_city(destination, 'DEST')
    if intermediate_stops:
        for stop in intermediate_stops.split(';'):  # Ajusté pour le séparateur ';'
            tag_city(stop.strip(), 'INT')  # Suppression des espaces inutiles
 
    return tags
 
# Appliquer la fonction à chaque ligne (uniquement sur les lignes filtrées)
df['tags'] = df.apply(tag_sentences, axis=1)

# Sauvegarder le dataset annoté
output_path = 'train-trips-dataset-with-tags.csv'
df.to_csv(output_path, index=False)

print(f"Dataset annoté sauvegardé dans {output_path}")