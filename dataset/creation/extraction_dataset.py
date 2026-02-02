import pandas as pd
import re
import unicodedata
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('punkt_tab')

from nltk.tokenize import word_tokenize

# Charger le CSV
df = pd.read_csv('dataset.csv')

# Filtrer les phrases valides
valid_df = df[df['is_valid'] == 1].reset_index(drop=True)

def normalize_text(text):
    # Convertir en minuscules
    text = text.lower()
    text = text.replace('’', "'")
    # Supprimer les accents
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )
    # Supprimer les caractères spéciaux
    text = re.sub(r'[^\w\s\-\'’]', '', text)
    return text

def normalize_city_name(city_name):
    return normalize_text(city_name.strip())

def tokenize_sentence(sentence):
    return word_tokenize(sentence, language='french')


def annotate_sentence(row):
    sentence = row['phrase']
    departure_city = str(row['departure']) if pd.notna(row['departure']) else ''
    arrival_city = str(row['destination']) if pd.notna(row['destination']) else ''
    intermediate_cities = str(row['intermediate_stops']).split(';') if pd.notna(row['intermediate_stops']) else []
    intermediate_cities = [city for city in intermediate_cities if city]

    # Normaliser la phrase
    normalized_sentence = normalize_text(sentence)
    tokens = tokenize_sentence(normalized_sentence)

    labels = ['O'] * len(tokens)

    # Normaliser les noms de villes
    departure_city_norm = normalize_city_name(departure_city)
    arrival_city_norm = normalize_city_name(arrival_city)
    intermediate_cities_norm = [normalize_city_name(city) for city in intermediate_cities]

    # Fonction pour trouver les indices des tokens correspondant à une ville
    def find_city_indices(tokens, city_name):
        city_tokens = tokenize_sentence(city_name)
        city_length = len(city_tokens)
        indices = []
        for i in range(len(tokens) - city_length + 1):
            token_window = tokens[i:i+city_length]
            if token_window == city_tokens:
                indices.extend(range(i, i+city_length))
        return indices

    # Annoter la ville de départ
    if departure_city_norm:
        dep_indices = find_city_indices(tokens, departure_city_norm)
        if dep_indices:
            labels[dep_indices[0]] = 'B-DEP'
            for idx in dep_indices[1:]:
                labels[idx] = 'I-DEP'

    # Annoter la ville d'arrivée
    if arrival_city_norm:
        arr_indices = find_city_indices(tokens, arrival_city_norm)
        if arr_indices:
            labels[arr_indices[0]] = 'B-ARR'
            for idx in arr_indices[1:]:
                labels[idx] = 'I-ARR'

    # Annoter les villes intermédiaires
    for int_city_norm in intermediate_cities_norm:
        int_indices = find_city_indices(tokens, int_city_norm)
        if int_indices:
            labels[int_indices[0]] = 'B-INT'
            for idx in int_indices[1:]:
                labels[idx] = 'I-INT'

    return tokens, labels

annotated_sentences = []

for index, row in valid_df.iterrows():
    tokens, labels = annotate_sentence(row)
    annotated_sentences.append((tokens, labels))
