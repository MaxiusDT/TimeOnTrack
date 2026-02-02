import csv
import random
import nltk
from nltk.corpus import wordnet
from googletrans import Translator
import re

# Télécharger les ressources nécessaires pour NLTK
nltk.download('omw-1.4')
nltk.download('wordnet')

# Initialiser le traducteur pour la back-translation
translator = Translator()

# Listes de verbes et phrases d'introduction pour les commandes de voyage (environ 200)
verbs = [
    "je veux aller", "pouvez-vous me trouver un billet", "je souhaite voyager", "billet pour",
    "je cherche un train", "aller", "je voudrais aller", "réservez-moi un billet",
    "comment me rendre", "trajet pour", "réservation pour", "je prévois de voyager",
    "je désire me rendre", "trouver un train", "me rendre", "je dois aller",
    "j'ai besoin d'un billet", "aidez-moi à aller", "je pars", "besoin d'un trajet",
    "itinéraire pour", "quel est le prochain train pour", "voyager vers", "je veux réserver",
    "y a-t-il un train pour", "envoyez-moi un billet pour", "je compte me déplacer",
    "je prévois un voyage", "organiser un trajet pour", "j'aimerais aller", "pouvez-vous réserver",
    "je dois me rendre", "prochain train vers", "comment aller à", "indicatifs pour",
    "renseignements pour un voyage vers", "je souhaite réserver", "j'ai l'intention de me rendre",
    "serait-il possible d'aller", "je me déplace vers", "je pars pour",
    "je souhaite prendre le train pour", "réserver un siège pour", "je cherche un billet pour",
    "aidez-moi à me rendre", "avez-vous des trains pour", "indiquez-moi les horaires pour",
    "je voudrais réserver un billet", "prochain départ pour", "je souhaite connaître les horaires pour",
    "billet de train pour", "j'ai besoin d'aller", "quelle est la meilleure façon d'aller",
    "pouvez-vous m'aider à trouver un train pour", "je prévois de me rendre", "je cherche à voyager",
    "avez-vous des informations sur les trains pour", "je voudrais des détails sur le voyage vers",
    "comment puis-je aller", "je veux prendre un billet", "je souhaite connaître les options pour",
    "réservez-moi une place pour", "je voudrais partir", "je suis intéressé par un voyage vers",
    "je cherche des billets pour", "je prévois de partir", "je veux me rendre",
    "aidez-moi à trouver un itinéraire pour", "je cherche les horaires pour",
]

# Liste étendue de villes françaises (environ 200)
cities = [
    "Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier",
    "Bordeaux", "Lille", "Rennes", "Reims", "Saint-Étienne", "Toulon", "Le Havre", "Grenoble",
    "Dijon", "Angers", "Nîmes", "Villeurbanne", "Saint-Denis", "Le Mans", "Aix-en-Provence",
    "Brest", "Tours", "Amiens", "Limoges", "Annecy", "Perpignan", "Boulogne-Billancourt",
    "Metz", "Besançon", "Orléans", "Argenteuil", "Rouen", "Montreuil", "Mulhouse", "Caen",
    "Nancy", "Saint-Paul", "Roubaix", "Tourcoing", "Nanterre", "Avignon", "Vitry-sur-Seine",
    "Créteil", "Poitiers", "Dunkerque", "Aubervilliers", "Versailles", "Aulnay-sous-Bois",
    "Colmar", "Asnières-sur-Seine", "Rueil-Malmaison", "Antibes", "Saint-Malo", "Vannes",
    "Drancy", "Calais", "Cannes", "Saint-Nazaire", "Mamoudzou", "Mérignac", "Béziers",
    "Colombes", "Valence", "Quimper", "Noisy-le-Grand", "Villejuif", "Levallois-Perret",
    "La Rochelle", "Pau", "Cergy", "Lorient", "Troyes", "Niort", "Neuilly-sur-Seine",
    "Chambéry", "Ivry-sur-Seine", "Ajaccio", "Montauban", "Saint-Quentin", "Antony", "Laval",
    "Tarbes", "Angoulême", "Bourges", "Arras", "Cholet", "Clamart", "Albi", "Bastia", "Blois",
    "Évreux", "Bayonne", "Brive-la-Gaillarde", "Arles", "Vincennes", "Cayenne", "Narbonne",
    "Saint-Ouen", "Bobigny", "Salon-de-Provence", "Carcassonne", "Pantin", "Châteauroux",
    "La Seyne-sur-Mer", "Corbeil-Essonnes", "Pessac", "Issy-les-Moulineaux", "Maisons-Alfort",
    "Fontenay-sous-Bois", "Épinay-sur-Seine", "Vienne", "Bondy", "Suresnes", "Montrouge",
    "Le Blanc-Mesnil", "Meaux", "Sevran", "Martigues", "Hyères", "Chelles", "Saint-Brieuc",
    "Les Abymes", "Garges-lès-Gonesse", "Clermont-Ferrand", "Sartrouville", "Puteaux",
    "Livry-Gargan", "Alfortville", "Charleville-Mézières", "Cagnes-sur-Mer", "Vaulx-en-Velin",
    "La Courneuve", "Saint-Priest", "Thionville", "Rosny-sous-Bois", "Belfort", "Beauvais",
    "Chalon-sur-Saône", "Choisy-le-Roi", "Noisy-le-Sec", "Châlons-en-Champagne",
    "Mantes-la-Jolie", "Villefranche-sur-Saône", "Palaiseau", "Saint-Martin-d'Hères",
    "Rezé", "Saint-Herblain", "Bourg-en-Bresse", "Gap", "Bagnolet", "Talence", "Chartres",
    "Alès", "Compiègne", "Melun", "Sète", "Joué-lès-Tours", "Le Cannet", "Colomiers",
    "Massy", "Savigny-sur-Orge", "Viry-Châtillon", "Gennevilliers", "Stains", "Gagny",
    "Orange", "Anglet", "Évry", "Conflans-Sainte-Honorine", "Montélimar", "Mâcon", "Lens",
    "Villepinte", "Thonon-les-Bains", "Sainte-Geneviève-des-Bois", "Châtillon",
    "Châtenay-Malabry", "Bagneux", "Athis-Mons", "Dieppe", "Vitrolles", "Montluçon",
    "Menton", "Agen", "Saint-Raphaël",
]

# Listes des étapes intermédiaires (peut utiliser la même liste de villes)
intermediates = cities.copy()

# Liste étendue de phrases aléatoires sans rapport (environ 200)
non_travel_phrases = [
    "Quelle heure est-il ?", "Il fait beau aujourd'hui.", "Je vais au cinéma.",
    "Quelles sont les nouvelles ?", "Je ne trouve pas mes clés.", "Bonjour, comment ça va ?",
    "J'ai faim, que puis-je manger ?", "Quelle est la météo demain ?", "Je lis un livre intéressant.",
    "Pouvez-vous m'aider avec mes devoirs ?", "Je cherche un nouvel emploi.", "Le chat est sur le canapé.",
    "C'est mon anniversaire aujourd'hui.", "Je suis fatigué, je vais dormir.", "As-tu vu le match hier soir ?",
    "Je prépare un gâteau au chocolat.", "La voiture est en panne.", "Il y a beaucoup de trafic ce matin.",
    "Je pars en vacances demain.", "Je dois acheter du pain.", "Quel est ton film préféré ?",
    "Je vais faire du sport ce soir.", "La musique est trop forte.", "Je suis en retard pour mon rendez-vous.",
    "Le concert était incroyable.", "Peux-tu me prêter ton stylo ?", "Je pense que c'est une bonne idée.",
    "Je voudrais un café s'il vous plaît.", "Je n'ai pas compris ce que tu as dit.", "C'est une journée ensoleillée.",
    "Je regarde la télévision.", "Le dîner est prêt.", "Je dois faire les courses.",
    "Quelle est ta couleur préférée ?", "Je joue au football.", "Je suis allé au musée.", "Je travaille sur un projet.",
    "J'apprends une nouvelle langue.", "Le film était ennuyeux.", "Je prends un taxi.", "Je vais me coucher tôt ce soir.",
    "Il pleut depuis ce matin.", "Je cherche un bon restaurant.", "As-tu des frères et sœurs ?", "Je suis allergique aux chats.",
    "Je dois appeler mes parents.", "Le café est trop chaud.", "Je ne me sens pas bien.", "La vue est magnifique ici.",
    "J'ai acheté un nouveau livre.", "Le chien aboie toute la nuit.", "Je vais faire une sieste.", "La réunion commence bientôt.",
    "Je cuisine un plat épicé.", "Le parc est fermé aujourd'hui.", "Je cherche mes lunettes.", "La fleur est belle.",
]

# Fonction pour remplacer des mots par leurs synonymes
def synonym_replacement(sentence):
    """
    Remplace aléatoirement certains mots par des synonymes.
    """
    words = sentence.split()
    new_sentence = []
    for word in words:
        synonyms = wordnet.synsets(word, lang='fra')
        if synonyms and random.random() < 0.3:
            lemmas = []
            for syn in synonyms:
                for lemma in syn.lemmas('fra'):
                    lemmas.append(lemma.name())
            lemmas = list(set(lemmas))
            lemmas = [lemma for lemma in lemmas if lemma != word]
            if lemmas:
                synonym = random.choice(lemmas)
                new_sentence.append(synonym)
            else:
                new_sentence.append(word)
        else:
            new_sentence.append(word)
    return ' '.join(new_sentence)

# Fonction pour la back-translation
def back_translation(sentence):
    """
    Traduit une phrase de français à anglais et retourne la traduction en français.
    """
    try:
        translation = translator.translate(sentence, src='fr', dest='en')
        back_translated = translator.translate(translation.text, src='en', dest='fr')
        return back_translated.text
    except Exception:
        return sentence  # En cas d'erreur, retourner la phrase originale

def add_random_city(phrase):
    """
    Ajoute un ou plusieurs noms de villes aléatoires dans une phrase.
    """
    num_cities = random.randint(1, 2)  # Insérer 1 ou 2 villes
    random_cities = random.sample(cities, num_cities)
    
    # Positionner les villes aléatoirement dans la phrase
    words = phrase.split()
    for city in random_cities:
        position = random.randint(0, len(words))
        words.insert(position, city)
    
    return ' '.join(words)

# Fonction de prétraitement du texte
def preprocess_text(text):
    # Supprimer les caractères spéciaux
    text = re.sub(r'[^\w\s\'\-]', '', text)
    # Remplacer les espaces multiples par un seul espace
    text = re.sub(r'\s+', ' ', text)
    # Trim
    text = text.strip()
    return text

def load_invalid_sentences(file_path):
    invalid_phrases = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        for line in file:
            invalid_phrases.append(line.strip())
    return invalid_phrases

custom_invalid_sentences = load_invalid_sentences('classification/invalid-sentences.txt')

with open('classificationtrain-trips-dataset.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["sentenceID", "phrase", "is_valid", "departure", "destination", "intermediate_stops"])
    
    sentence_id = 1
    total_sentences = 20000
    valid_sentences = total_sentences // 2
    invalid_sentences = total_sentences - valid_sentences

    # Génération de phrases valides
    for _ in range(valid_sentences):
        verb = random.choice(verbs)
        departure_city = random.choice(cities)
        destination_city = random.choice(cities)
        while destination_city == departure_city:
            destination_city = random.choice(cities)
        intermediate_chance = random.random()
        if intermediate_chance < 0.3:
          num_intermediates = random.randint(1, 2)
          intermediate_cities = random.sample(
              [city for city in intermediates if city not in [departure_city, destination_city]],
              num_intermediates
          )
          intermediate_phrase = random.choice([
              " en passant par " + " et ".join(intermediate_cities),
              " avec une halte à " + " et ".join(intermediate_cities),
              " via " + " et ".join(intermediate_cities),
              " traversant " + " et ".join(intermediate_cities)
          ])
          intermediate_stops = ";".join(intermediate_cities)
        else:
            intermediate_phrase = ""
            intermediate_stops = ""
        
        # Construire la phrase
        prepositions = [" de ", " depuis ", " à partir de ", " en partant de ", " au départ de ",  " quittant ", " en venant de ", " originaire de "]
        to_prepositions = [" à ", " vers ", " en direction de ", " en arrivant à ", " pour finir à ", " jusqu'à ", " à destination de ", " en route pour "]
        departure = random.choice(prepositions) + departure_city
        destination = random.choice(to_prepositions) + destination_city
        phrase = f"{verb}{departure}{destination}{intermediate_phrase}".strip()

        # Appliquer des transformations
        transformations = []

        # Appliquer des synonymes et paraphrases
        transformations.append(lambda x: synonym_replacement(x) if random.random() < 0.2 else x)

        # Appliquer la back-translation
        transformations.append(lambda x: back_translation(x) if random.random() < 0.2 else x)

        # Variations de majuscules
        transformations.append(lambda x: x.upper() if random.random() < 0.1 else x)
        transformations.append(lambda x: x.capitalize() if random.random() < 0.1 else x)

        # Mélanger les transformations pour varier l'ordre
        random.shuffle(transformations)

        # Appliquer les transformations
        for transform in transformations:
            phrase = transform(phrase)

        # Prétraitement
        phrase = preprocess_text(phrase)

        writer.writerow([
            sentence_id,
            phrase,
            1,
            departure_city.lower(),
            destination_city.lower(),
            intermediate_stops.lower()
        ])
        sentence_id += 1

    for phrase in custom_invalid_sentences:
            writer.writerow([sentence_id, phrase, 0, "", "", ""])
            sentence_id += 1

    # Génération de phrases non valides
    remaining_invalid_sentences = invalid_sentences - len(custom_invalid_sentences)
    for _ in range(remaining_invalid_sentences):
        # Générer une phrase invalide
        phrase = random.choice(non_travel_phrases)

        # Appliquer des transformations
        transformations = []
        transformations.append(lambda x: synonym_replacement(x) if random.random() < 0.2 else x)
        transformations.append(lambda x: back_translation(x) if random.random() < 0.2 else x)
        transformations.append(lambda x: add_random_city(x) if random.random() < 0.2 else x)  # Ajout de villes
        transformations.append(lambda x: x.upper() if random.random() < 0.05 else x)
        transformations.append(lambda x: x.capitalize() if random.random() < 0.05 else x)

        random.shuffle(transformations)

        # Appliquer les transformations
        for transform in transformations:
            phrase = transform(phrase)

        # Prétraitement
        phrase = preprocess_text(phrase)

        writer.writerow([sentence_id, phrase, 0, "", "", ""])
        sentence_id += 1

print("Dataset successfully generated.")