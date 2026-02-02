# Fonction de prétraitement du texte
import csv
import random
import re



import csv
import random
import re

# Liste des verbes classés par catégorie
verbs = [
    # Catégorie A
    ("je veux aller", "A"),
    ("je souhaite voyager", "A"),
    ("je voudrais aller", "A"),
    ("réservez-moi un billet", "A"),
    ("je veux réserver", "A"),
    ("je souhaite réserver", "A"),
    ("je dois me rendre", "A"),
    ("je prévois de voyager", "A"),
    ("je prévois de partir", "A"),
    ("je souhaite réserver", "A"),
    ("je souhaite organiser un voyage vers", "A"),
    ("je souhaite planifier un voyage vers", "A"),
    # Catégorie B
    ("billet pour", "B"),
    ("trajet vers", "B"),
    ("réservation pour", "B"),
    ("voyager vers", "B"),
    ("billet de train pour", "B"),
    ("réserver un siège pour", "B"),
    # Catégorie C
    ("je pars de", "C"),
    ("départ depuis", "C"),
    ("je me déplace depuis", "C"),
    ("organiser un trajet pour", "C"),
    # Ajouter d'autres verbes et catégories si nécessaire
]

# Liste étendue de villes françaises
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
    "Istres", "Caluire-et-Cuire", "Tarbes", "Saint-Maur-des-Fossés", "Saint-Martin-d'Hères", "Albi",
    "La Ciotat", "Bourg-en-Bresse", "Cagnes-sur-Mer", "Saint-Herblain", "Saint-Priest", "Rosny-sous-Bois",
    "Choisy-le-Roi", "Noisy-le-Sec", "Châlons-en-Champagne", "Vannes", "Bastia", "Mantes-la-Jolie",
    "Villefranche-sur-Saône", "Gap", "Alès", "Compiègne", "Melun", "Sète", "Bagneux",
    "Le Cannet", "Colomiers", "Massy", "Savigny-sur-Orge", "Gagny", "Orange", "Anglet",
    "Mâcon", "Lens", "Villepinte", "Thonon-les-Bains", "Montluçon", "Menton", "Agen",
    "Saint-Raphaël", "Palaiseau", "Saint-Étienne-du-Rouvray", "Alençon", "Sarreguemines",
    "Châtellerault", "Haguenau", "Dieppe", "Le Port", "Saint-Leu", "Mont-de-Marsan",
    "Moulins", "Saint-Jean-de-Luz", "Guéret", "Lorient", "Angoulême", "La Roche-sur-Yon",
    "Douai", "Valenciennes", "Cherbourg-en-Cotentin", "Laval", "Salon-de-Provence",
    "Meudon", "Suresnes", "Saint-Cloud", "Chambéry", "Annecy", "Bayonne", "Boulogne-sur-Mer",
    "Roanne", "Alfortville", "Sevran", "Martigues", "Hyères", "Chelles", "Puteaux",
    "Livry-Gargan", "Charleville-Mézières", "La Courneuve", "Thionville", "Belfort",
    "Beauvais", "Chalon-sur-Saône", "Saint-Nazaire", "La Seyne-sur-Mer", "Narbonne",
    "Arles", "Cayenne", "Vincennes", "Pantin", "Drancy", "Noisy-le-Grand", "Nevers",
    "Niort", "Neuilly-sur-Seine", "Montélimar", "Ivry-sur-Seine", "Bagnolet", "Saint-Ouen",
    "Aubagne", "Saint-Malo", "Béthune", "Calais", "Cannes", "Perpignan", "Vienne",
    "Bourges", "Quimper", "Poitiers", "Pau", "Colmar", "Nanterre", "Roubaix", "Dunkerque",
    "Boulogne-Billancourt", "La Rochelle", "Clermont-Ferrand", "Saint-Brieuc", "Châteauroux",
    "Rennes", "Angers", "Reims", "Le Havre", "Le Mans", "Metz", "Mulhouse", "Caen",
    "Orléans", "Amiens", "Limoges", "Troyes", "Chambéry", "Grenoble", "Saint-Denis",
    "Perpignan", "Rouen", "Nancy", "Tours", "Dijon", "Brest", "Besançon", "Avignon",
    "Montpellier", "Nice", "Toulouse", "Bordeaux", "Marseille", "Lyon", "Paris"
]

# Listes des étapes intermédiaires (peut utiliser la même liste de villes)
intermediates = cities.copy()

# Liste étendue de phrases aléatoires sans rapport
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
    "J'ai perdu mon portefeuille.", "La boutique est fermée.", "Le train est en retard.", "J'ai vu un oiseau rare.",
    "Je vais faire du vélo.", "C'est un beau paysage.", "Je vais au marché.", "J'aime écouter de la musique.",
    "Je dois étudier pour l'examen.", "Le café est délicieux.", "Je rencontre un ami.", "Le film commence à 20h.",
    "Je veux apprendre à cuisiner.", "Le chien est très amical.", "Je fais une promenade dans le parc.",
    "Je regarde les étoiles.", "Le bus est arrivé.", "Je suis allé au supermarché.", "Je fais la vaisselle.",
    "Je joue de la guitare.", "La neige tombe.", "Je vais me promener.", "Je prépare le dîner.",
    "Le soleil se couche.", "J'ai acheté une nouvelle robe.", "Je bois du thé.", "Je visite un musée.",
    "Je dessine un paysage.", "Je prends une photo.", "Je lis le journal.", "Le jardin est fleuri.",
    "Je fais du jardinage.", "Je suis allé à la plage.", "Je joue avec mon chat.", "Le gâteau est délicieux.",
    "Je prends un bain.", "Je regarde un documentaire.", "Je vais au théâtre.", "Je fais du shopping.",
    "Je me promène en ville.", "Je bois un jus d'orange.", "Je visite des amis.", "Je nettoie la maison.",
    "Je fais du yoga.", "Je regarde un match de football.", "Je chante une chanson.", "Je fais de la peinture.",
    "Je joue aux échecs.", "Je fais une randonnée.", "Je médite.", "Je regarde un concert.",
    "Je vais à la bibliothèque.", "Je fais une sieste.", "Je prends le métro.", "Je prépare un café.",
    "Je vais au restaurant.", "Je visite la famille.", "Je vais au parc d'attractions.", "Je fais un puzzle.",
    "Je regarde un film comique.", "Je lis des magazines.", "Je participe à un atelier.", "Je fais du patin à glace.",
    "Je joue au tennis.", "Je visite un zoo.", "Je peins un tableau.", "Je pratique la photographie.",
    "Je fais du skate.", "Je couds une robe.", "Je visite une galerie d'art.", "Je jardine dans mon potager.",
    "Je fais de la natation.", "Je me détends dans un spa.", "Je cuisine une nouvelle recette.", "Je fais du bénévolat.",
    "Je bois une limonade.", "Je joue à des jeux vidéo.", "Je participe à un cours en ligne.", "Je fais du tir à l'arc.",
    "Je fais du roller.", "Je danse dans le salon.", "Je lis de la poésie.", "Je fais une séance de méditation.",
    "Je prends des cours de piano.", "Je fais du kayak.", "Je regarde un lever de soleil.", "Je fais une balade en montagne.",
    "Je dessine des portraits.", "Je joue au basket.", "Je fais du ski.", "Je participe à une pièce de théâtre.",
    "Je fais du cerf-volant.", "Je visite un aquarium.", "Je fais du surf.", "Je pratique le yoga en plein air.",
    "Je fais du parapente.", "Je joue au badminton.", "Je visite un château.", "Je fais du bowling.",
    "Je fais une promenade en bateau.", "Je participe à un marathon.", "Je regarde les nuages.", "Je fais de la plongée.",
    "Je joue au rugby.", "Je visite un parc national.", "Je fais du camping.", "Je regarde un opéra.",
    "Je participe à un débat.", "Je fais du vélo en forêt.", "Je joue aux cartes.", "Je fais du tai-chi.",
]

# Listes des étapes intermédiaires (peut utiliser la même liste de villes)
intermediates = cities.copy()

# Dictionnaire des abréviations SMS (non utilisé dans ce code)
sms_abbreviations = {
    's\'il vous plaît': 'svp', 's\'il te plaît': 'stp', 's\'il vous plait': 'svp', 's\'il te plait': 'stp',
    'rendez-vous': 'rdv', 'c\'est': 'c\'', 'quoi': 'koi', 'aujourd\'hui': 'ajd', 'demain': '2m1',
    'maintenant': 'mnt', 'pour': 'pr', 'parce que': 'pcq', 'avec': 'avc', 'toujours': 'tjrs',
    'déjà': 'dja', 'je suis': 'jsuis', 'tu es': 't\'es', 'd\'accord': 'dac',
}

# Fonction de prétraitement du texte
def preprocess_text(text):
    # Supprimer les caractères spéciaux indésirables (accents inclus)
    text = re.sub(r'[^\w\s\'\-À-ÿ]', '', text)
    # Remplacer les espaces multiples par un seul espace
    text = re.sub(r'\s+', ' ', text)
    # Trim
    text = text.strip()
    return text

# Fonction pour trouver les villes dans une phrase
def find_cities_in_phrase(phrase, cities_set):
    # Utiliser une expression régulière pour trouver les villes
    escaped_cities = sorted(cities_set, key=lambda x: -len(x))  # Trier par longueur décroissante
    escaped_cities = [re.escape(city) for city in escaped_cities]
    pattern = re.compile(r'\b(' + '|'.join(escaped_cities) + r')\b', flags=re.IGNORECASE)
    matches = pattern.findall(phrase)
    # Supprimer les doublons tout en préservant l'ordre
    seen = set()
    cities_found = []
    for match in matches:
        city = match.strip()
        if city.lower() not in seen:
            cities_found.append(city)
            seen.add(city.lower())
    return cities_found

# Fonction pour ajouter des étapes intermédiaires
def add_intermediates(departure_city, destination_city, intermediates_list):
    num_intermediates = random.randint(1, 2)
    possible_intermediates = [city for city in intermediates_list if city.lower() not in [departure_city.lower(), destination_city.lower()]]
    if len(possible_intermediates) < num_intermediates:
        num_intermediates = len(possible_intermediates)
    intermediate_cities = random.sample(possible_intermediates, num_intermediates)
    intermediate_phrase = " en passant par " + " et ".join(intermediate_cities)
    intermediate_stops = ";".join(intermediate_cities)
    return intermediate_phrase, intermediate_stops

# Templates de phrases pour chaque catégorie de verbes
templates = {
    "A": [
        "{verb} de {departure} à {destination}{intermediate}",
        "{verb} depuis {departure} vers {destination}{intermediate}",
        "{verb} à partir de {departure} en direction de {destination}{intermediate}",
    ],
    "B": [
        "{verb} {destination} depuis {departure}{intermediate}",
        "{verb} {destination} à partir de {departure}{intermediate}",
        "{verb} {destination} en direction de {departure}{intermediate}",
    ],
    "C": [
        "{verb} {departure} vers {destination}{intermediate}",
        "{verb} {departure} à {destination}{intermediate}",
        "{verb} {departure} en direction de {destination}{intermediate}",
    ]
}

# Fonction pour choisir un template basé sur la catégorie
def choose_template(category):
    return random.choice(templates.get(category, templates["A"]))

# Fonction principale de génération de dataset
def generate_dataset(output_file, total_sentences=100000):
    with open(output_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["sentenceID", "phrase", "is_valid", "departure", "destination", "intermediate_stops"])
        
        sentence_id = 1
        valid_sentences = total_sentences // 2
        invalid_sentences = total_sentences - valid_sentences

        # Préparer un ensemble pour accélérer la recherche des villes
        cities_set = set(cities)
    
        # Génération de phrases valides
        for _ in range(valid_sentences):
            verb_entry = random.choice(verbs)
            verb = verb_entry[0].strip()
            category = verb_entry[1]
            
            # Sélectionner les villes
            departure_city = random.choice(cities)
            destination_city = random.choice(cities)
            while destination_city.lower() == departure_city.lower():
                destination_city = random.choice(cities)
            
            # Ajouter des étapes intermédiaires avec une chance de 30%
            intermediate_phrase, intermediate_stops = "", ""
            if random.random() < 0.3:
                intermediate_phrase, intermediate_stops = add_intermediates(departure_city, destination_city, intermediates)
            
            # Choisir un template basé sur la catégorie du verbe
            template = choose_template(category)
            
            # Construire la phrase
            phrase = template.format(
                verb=verb,
                departure=departure_city,
                destination=destination_city,
                intermediate=intermediate_phrase
            )
            
            # Prétraitement
            phrase = preprocess_text(phrase)
            
            # Extraire les villes mentionnées dans la phrase pour les labels
            cities_in_phrase = find_cities_in_phrase(phrase, cities_set)
            
            # Définir les labels
            if len(cities_in_phrase) >= 2:
                departure_label = cities_in_phrase[0].lower()
                destination_label = cities_in_phrase[-1].lower()
                if len(cities_in_phrase) > 2:
                    intermediate_stops_label = ";".join([city.lower() for city in cities_in_phrase[1:-1]])
                else:
                    intermediate_stops_label = ""
            else:
                # Si pour une raison quelconque, moins de 2 villes sont trouvées, marquer comme invalide
                # Mais cela devrait être rare si la génération est correcte
                phrase = preprocess_text(phrase)
                writer.writerow([sentence_id, phrase, 0, "", "", ""])
                sentence_id += 1
                continue
            
            writer.writerow([
                sentence_id,
                phrase,
                1,
                departure_label,
                destination_label,
                intermediate_stops_label
            ])
            sentence_id += 1
    
        # Génération de phrases non valides
        for _ in range(invalid_sentences):
            phrase = random.choice(non_travel_phrases)
            phrase = preprocess_text(phrase)
    
            writer.writerow([sentence_id, phrase, 0, "", "", ""])
            sentence_id += 1

# Exécution de la génération de dataset
generate_dataset('dataset_max_simplified_v2.csv', total_sentences=100000)






















# Listes de verbes et phrases d'introduction pour les commandes de voyage (environ 200)
# verbs = [
#     "je veux aller", "pouvez-vous me trouver un billet", "je souhaite voyager", "billet pour",
#     "je cherche un train", "aller", "je voudrais aller", "réservez-moi un billet",
#     "comment me rendre", "trajet pour", "réservation pour", "je prévois de voyager",
#     "je désire me rendre", "trouver un train", "me rendre", "je dois aller",
#     "j'ai besoin d'un billet", "aidez-moi à aller", "je pars", "besoin d'un trajet",
#     "itinéraire pour", "quel est le prochain train pour", "voyager vers", "je veux réserver",
#     "y a-t-il un train pour", "envoyez-moi un billet pour", "je compte me déplacer",
#     "je prévois un voyage", "organiser un trajet pour", "j'aimerais aller", "pouvez-vous réserver",
#     "je dois me rendre", "prochain train vers", "comment aller à", "indicatifs pour",
#     "renseignements pour un voyage vers", "je souhaite réserver", "j'ai l'intention de me rendre",
#     "serait-il possible d'aller", "je me déplace vers", "je pars pour",
#     "je souhaite prendre le train pour", "réserver un siège pour", "je cherche un billet pour",
#     "aidez-moi à me rendre", "avez-vous des trains pour", "indiquez-moi les horaires pour",
#     "je voudrais réserver un billet", "prochain départ pour", "je souhaite connaître les horaires pour",
#     "billet de train pour", "j'ai besoin d'aller", "quelle est la meilleure façon d'aller",
#     "pouvez-vous m'aider à trouver un train pour", "je prévois de me rendre", "je cherche à voyager",
#     "avez-vous des informations sur les trains pour", "je voudrais des détails sur le voyage vers",
#     "comment puis-je aller", "je veux prendre un billet", "je souhaite connaître les options pour",
#     "réservez-moi une place pour", "je voudrais partir", "je suis intéressé par un voyage vers",
#     "je cherche des billets pour", "je prévois de partir", "je veux me rendre",
#     "aidez-moi à trouver un itinéraire pour", "je cherche les horaires pour",
#     "je veux réserver un billet pour", "je cherche un moyen de me rendre", "je veux voyager",
#     "je veux un billet pour", "je veux prendre un train pour", "je veux aller à",
#     "pouvez-vous m'indiquer le prochain train vers", "je souhaite acheter un billet pour",
#     "je veux savoir comment aller à", "j'ai besoin de réserver un voyage vers",
#     "pouvez-vous me donner les horaires pour", "je cherche un moyen de transport pour",
#     "je veux connaître les options de voyage pour", "aidez-moi à planifier un trajet vers",
#     "je voudrais prendre un train pour", "je prévois un déplacement vers",
#     "pouvez-vous me trouver un itinéraire pour", "je souhaite organiser un voyage vers",
#     "j'ai l'intention de voyager vers", "comment puis-je réserver un billet pour",
#     "avez-vous des informations sur les voyages vers", "je cherche à me rendre à",
#     "je voudrais savoir comment me rendre à", "pouvez-vous m'aider à aller à",
#     "je veux planifier un voyage vers", "j'ai besoin d'informations sur les trains pour",
#     "je désire réserver un siège pour", "pouvez-vous me réserver un billet pour",
#     "je souhaite partir pour", "je prévois de prendre le train pour",
#     "comment réserver un trajet vers", "je veux acheter un billet pour",
#     "pouvez-vous m'aider à trouver un itinéraire vers", "je cherche les meilleures options pour aller à",
#     "aidez-moi à organiser un voyage vers", "je souhaite connaître les tarifs pour",
#     "je voudrais planifier un trajet vers", "pouvez-vous me donner les détails du voyage vers",
#     "j'aimerais savoir les horaires pour", "je veux réserver une place pour",
#     "je cherche des informations pour un voyage vers", "je souhaite trouver un train pour",
#     "avez-vous des billets pour", "je voudrais voyager vers", "je veux savoir s'il y a un train pour",
#     "pouvez-vous me renseigner sur les trains vers", "je cherche un moyen d'aller à",
#     "j'ai besoin de réserver un billet pour", "comment puis-je me rendre à",
#     "je souhaite voyager en train vers", "je veux planifier mon voyage vers",
#     "pouvez-vous me trouver les horaires pour", "je voudrais connaître les options de transport vers",
#     "aidez-moi à trouver le meilleur trajet pour", "je prévois de voyager vers",
#     "je veux connaître les horaires des trains pour", "pouvez-vous m'aider à réserver un billet pour",
#     "je cherche des informations sur les horaires pour", "je souhaite réserver un billet de train pour",
#     "j'ai besoin d'aide pour planifier un voyage vers", "je voudrais savoir les options pour me rendre à",
#     "pouvez-vous me donner les tarifs pour", "je cherche à organiser un voyage vers",
#     "je souhaite prendre le train vers", "je veux réserver un trajet pour",
#     "aidez-moi à trouver un train pour", "je cherche les meilleures options de voyage pour",
#     "pouvez-vous me donner des informations sur les trains vers", "je voudrais connaître les horaires des départs pour",
#     "je souhaite partir en voyage vers", "comment puis-je réserver un siège pour",
#     "j'ai besoin de connaître les horaires pour", "je veux me déplacer vers",
#     "pouvez-vous me réserver une place pour", "je cherche à réserver un billet pour",
#     "je souhaite obtenir un billet pour", "je voudrais savoir comment aller à",
#     "aidez-moi à planifier mon trajet vers", "je prévois un voyage en train vers",
#     "je veux connaître les tarifs des billets pour", "pouvez-vous m'aider à organiser un trajet vers",
#     "je cherche des options de voyage pour", "pouvez-vous m'informer sur les trains vers",
#     "je veux organiser un voyage vers", "j'ai besoin de billets pour",
#     "comment puis-je acheter un billet pour", "je souhaite me rendre à",
#     "je voudrais connaître les horaires pour", "aidez-moi à réserver un billet pour",
#     "je prévois de me déplacer vers", "pouvez-vous me trouver les meilleurs tarifs pour",
#     "je veux savoir comment réserver un train pour", "je cherche un itinéraire vers",
#     "je souhaite obtenir des informations sur les voyages vers", "j'aimerais planifier un voyage vers",
#     "comment aller vers", "pouvez-vous me guider pour réserver un billet",
#     "je veux des détails sur les trains pour", "j'ai besoin de planifier un trajet vers",
#     "je cherche des horaires de train pour", "aidez-moi à organiser mon voyage vers",
#     "je souhaite acheter un billet de train pour", "pouvez-vous me dire comment me rendre à",
#     "je voudrais savoir s'il y a des trains pour", "je prévois un voyage vers",
#     "je veux réserver un billet de train pour", "j'ai besoin d'informations sur les horaires de train pour",
#     "pouvez-vous me fournir les horaires des trains vers", "je cherche à planifier un voyage vers",
#     "je souhaite réserver une place pour", "comment puis-je organiser un trajet vers",
#     "je voudrais des informations sur les options de voyage vers", "aidez-moi à trouver des billets pour",
#     "je veux connaître les options pour me rendre à", "pouvez-vous me donner des détails sur les trains pour",
#     "je cherche à réserver une place pour", "je souhaite voyager vers",
#     "j'ai besoin de connaître les tarifs pour", "pouvez-vous m'aider à trouver un trajet vers",
#     "je voudrais planifier mon voyage vers", "je prévois de prendre le train vers",
#     "comment réserver un billet de train pour", "je veux savoir les horaires pour",
#     "aidez-moi à trouver un moyen de transport vers", "je cherche des informations sur les voyages vers",
#     "pouvez-vous me donner les options de transport pour", "je souhaite me déplacer vers",
#     "je voudrais connaître les meilleures options pour", "j'ai besoin d'un itinéraire pour",
#     "je veux réserver un billet pour", "pouvez-vous m'indiquer les trains vers",
#     "je cherche les tarifs des billets pour", "je souhaite organiser un trajet vers",
#     "aidez-moi à trouver les horaires pour", "je prévois de voyager en train vers",
#     "je voudrais savoir comment réserver un siège pour", "pouvez-vous me donner des informations sur les départs vers",
#     "je veux connaître les horaires de départ pour", "j'ai besoin de réserver une place pour",
#     "je cherche à me déplacer vers", "je souhaite planifier un trajet en train vers",
#     "comment puis-je obtenir un billet pour", "aidez-moi à organiser un trajet vers",
#     "je veux savoir s'il y a des trains disponibles pour", "pouvez-vous me trouver les meilleures options pour",
#     "je voudrais des détails sur les horaires pour", "je prévois un déplacement en train vers",
#     "je souhaite réserver un siège pour", "j'ai besoin d'aide pour trouver un train vers",
#     "je cherche les horaires de départ pour", "pouvez-vous m'aider à planifier un voyage vers",
#     "je veux organiser mon trajet vers", "je voudrais connaître les tarifs pour",
#     "aidez-moi à réserver un trajet vers", "je souhaite voyager en train vers",
#     "pouvez-vous me donner les détails du trajet vers", "j'ai l'intention de me rendre à",
#     "je cherche des options pour aller à", "je veux savoir comment me rendre à",
#     "comment puis-je organiser mon voyage vers", "je souhaite obtenir des informations sur les trains pour",
#     "je voudrais planifier un voyage en train vers", "aidez-moi à trouver les meilleures options pour",
#     "pouvez-vous me renseigner sur les options de voyage vers", "je cherche des billets de train pour",
#     "je veux réserver un billet en ligne pour", "j'ai besoin de connaître les options de transport pour",
#     "je souhaite savoir s'il y a des trains pour", "pouvez-vous me guider pour aller à",
#     "je voudrais organiser un trajet en train vers", "je prévois de partir vers",
#     "aidez-moi à connaître les horaires pour", "je veux planifier un trajet vers",
#     "je cherche des informations sur les tarifs pour", "pouvez-vous m'aider à trouver un billet pour",
#     "je souhaite réserver un trajet en train vers", "j'ai besoin de détails sur les départs pour",
#     "je voudrais me rendre à", "je veux connaître les options de voyage pour",
#     "comment puis-je réserver un billet en ligne pour", "aidez-moi à planifier un voyage en train vers",
#     "je cherche les horaires des trains pour", "pouvez-vous me donner les informations sur les trains pour",
#     "je souhaite organiser mon voyage vers", "j'ai besoin d'un billet de train pour",
#     "je voudrais savoir les horaires de départ pour", "je prévois de me déplacer en train vers",
#     "je veux réserver un siège en train pour", "pouvez-vous me fournir les horaires pour",
#     "aidez-moi à trouver un moyen de transport pour", "je cherche à planifier un trajet vers",
#     "je souhaite connaître les options de transport pour", "je voudrais voyager en train vers",
#     "je veux savoir comment réserver un trajet pour", "j'ai besoin d'informations sur les trains vers",
#     "pouvez-vous m'aider à organiser mon voyage vers", "je cherche des détails sur les trains pour",
#     "je souhaite réserver une place en train pour", "aidez-moi à trouver les meilleures options de transport pour",
#     "je voudrais connaître les tarifs des billets pour", "je prévois de réserver un voyage vers",
#     "je veux planifier un trajet en train vers", "pouvez-vous me donner des informations sur les départs pour",
#     "j'ai besoin de réserver un siège pour", "je souhaite me rendre à",
#     "je cherche des options de transport pour", "aidez-moi à organiser un voyage en train vers",
#     "je voudrais savoir comment réserver un billet pour", "je veux connaître les horaires pour",
#     "pouvez-vous m'indiquer les options de voyage vers", "je prévois de voyager en train vers",
#     "je souhaite planifier mon trajet vers", "j'ai besoin de connaître les horaires des trains pour",
#     "je veux réserver un billet de train en ligne pour", "aidez-moi à trouver un trajet vers",
#     "je cherche des informations sur les options de voyage pour", "pouvez-vous me donner les tarifs pour",
#     "je voudrais organiser mon trajet vers", "je souhaite connaître les meilleures options de voyage vers",
#     "je prévois de me rendre en train vers", "je veux savoir les horaires des trains pour",
# ]



# Liste étendue de villes françaises (environ 200)
# cities = [
#     "Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier",
#     "Bordeaux", "Lille", "Rennes", "Reims", "Saint-Étienne", "Toulon", "Le Havre", "Grenoble",
#     "Dijon", "Angers", "Nîmes", "Villeurbanne", "Saint-Denis", "Le Mans", "Aix-en-Provence",
#     "Brest", "Tours", "Amiens", "Limoges", "Annecy", "Perpignan", "Boulogne-Billancourt",
#     "Metz", "Besançon", "Orléans", "Argenteuil", "Rouen", "Montreuil", "Mulhouse", "Caen",
#     "Nancy", "Saint-Paul", "Roubaix", "Tourcoing", "Nanterre", "Avignon", "Vitry-sur-Seine",
#     "Créteil", "Poitiers", "Dunkerque", "Aubervilliers", "Versailles", "Aulnay-sous-Bois",
#     "Colmar", "Asnières-sur-Seine", "Rueil-Malmaison", "Antibes", "Saint-Malo", "Vannes",
#     "Drancy", "Calais", "Cannes", "Saint-Nazaire", "Mamoudzou", "Mérignac", "Béziers",
#     "Colombes", "Valence", "Quimper", "Noisy-le-Grand", "Villejuif", "Levallois-Perret",
#     "La Rochelle", "Pau", "Cergy", "Lorient", "Troyes", "Niort", "Neuilly-sur-Seine",
#     "Chambéry", "Ivry-sur-Seine", "Ajaccio", "Montauban", "Saint-Quentin", "Antony", "Laval",
#     "Tarbes", "Angoulême", "Bourges", "Arras", "Cholet", "Clamart", "Albi", "Bastia", "Blois",
#     "Évreux", "Bayonne", "Brive-la-Gaillarde", "Arles", "Vincennes", "Cayenne", "Narbonne",
#     "Saint-Ouen", "Bobigny", "Salon-de-Provence", "Carcassonne", "Pantin", "Châteauroux",
#     "La Seyne-sur-Mer", "Corbeil-Essonnes", "Pessac", "Issy-les-Moulineaux", "Maisons-Alfort",
#     "Fontenay-sous-Bois", "Épinay-sur-Seine", "Vienne", "Bondy", "Suresnes", "Montrouge",
#     "Le Blanc-Mesnil", "Meaux", "Sevran", "Martigues", "Hyères", "Chelles", "Saint-Brieuc",
#     "Les Abymes", "Garges-lès-Gonesse", "Clermont-Ferrand", "Sartrouville", "Puteaux",
#     "Livry-Gargan", "Alfortville", "Charleville-Mézières", "Cagnes-sur-Mer", "Vaulx-en-Velin",
#     "La Courneuve", "Saint-Priest", "Thionville", "Rosny-sous-Bois", "Belfort", "Beauvais",
#     "Chalon-sur-Saône", "Choisy-le-Roi", "Noisy-le-Sec", "Châlons-en-Champagne",
#     "Mantes-la-Jolie", "Villefranche-sur-Saône", "Palaiseau", "Saint-Martin-d'Hères",
#     "Rezé", "Saint-Herblain", "Bourg-en-Bresse", "Gap", "Bagnolet", "Talence", "Chartres",
#     "Alès", "Compiègne", "Melun", "Sète", "Joué-lès-Tours", "Le Cannet", "Colomiers",
#     "Massy", "Savigny-sur-Orge", "Viry-Châtillon", "Gennevilliers", "Stains", "Gagny",
#     "Orange", "Anglet", "Évry", "Conflans-Sainte-Honorine", "Montélimar", "Mâcon", "Lens",
#     "Villepinte", "Thonon-les-Bains", "Sainte-Geneviève-des-Bois", "Châtillon",
#     "Châtenay-Malabry", "Bagneux", "Athis-Mons", "Dieppe", "Vitrolles", "Montluçon",
#     "Menton", "Agen", "Saint-Raphaël",
#     "Istres", "Caluire-et-Cuire", "Tarbes", "Saint-Maur-des-Fossés", "Saint-Martin-d'Hères", "Albi",
#     "La Ciotat", "Bourg-en-Bresse", "Cagnes-sur-Mer", "Saint-Herblain", "Saint-Priest", "Rosny-sous-Bois",
#     "Choisy-le-Roi", "Noisy-le-Sec", "Châlons-en-Champagne", "Vannes", "Bastia", "Mantes-la-Jolie",
#     "Villefranche-sur-Saône", "Gap", "Alès", "Compiègne", "Melun", "Sète", "Bagneux",
#     "Le Cannet", "Colomiers", "Massy", "Savigny-sur-Orge", "Gagny", "Orange", "Anglet",
#     "Mâcon", "Lens", "Villepinte", "Thonon-les-Bains", "Montluçon", "Menton", "Agen",
#     "Saint-Raphaël", "Palaiseau", "Saint-Étienne-du-Rouvray", "Alençon", "Sarreguemines",
#     "Châtellerault", "Haguenau", "Dieppe", "Le Port", "Saint-Leu", "Mont-de-Marsan",
#     "Moulins", "Saint-Jean-de-Luz", "Guéret", "Lorient", "Angoulême", "La Roche-sur-Yon",
#     "Douai", "Valenciennes", "Cherbourg-en-Cotentin", "Laval", "Salon-de-Provence",
#     "Meudon", "Suresnes", "Saint-Cloud", "Chambéry", "Annecy", "Bayonne", "Boulogne-sur-Mer",
#     "Roanne", "Alfortville", "Sevran", "Martigues", "Hyères", "Chelles", "Puteaux",
#     "Livry-Gargan", "Charleville-Mézières", "La Courneuve", "Thionville", "Belfort",
#     "Beauvais", "Chalon-sur-Saône", "Saint-Nazaire", "La Seyne-sur-Mer", "Narbonne",
#     "Arles", "Cayenne", "Vincennes", "Pantin", "Drancy", "Noisy-le-Grand", "Nevers",
#     "Niort", "Neuilly-sur-Seine", "Montélimar", "Ivry-sur-Seine", "Bagnolet", "Saint-Ouen",
#     "Aubagne", "Saint-Malo", "Béthune", "Calais", "Cannes", "Perpignan", "Vienne",
#     "Bourges", "Quimper", "Poitiers", "Pau", "Colmar", "Nanterre", "Roubaix", "Dunkerque",
#     "Boulogne-Billancourt", "La Rochelle", "Clermont-Ferrand", "Saint-Brieuc", "Châteauroux",
#     "Rennes", "Angers", "Reims", "Le Havre", "Le Mans", "Metz", "Mulhouse", "Caen",
#     "Orléans", "Amiens", "Limoges", "Troyes", "Chambéry", "Grenoble", "Saint-Denis",
#     "Perpignan", "Rouen", "Nancy", "Tours", "Dijon", "Brest", "Besançon", "Avignon",
#     "Montpellier", "Nice", "Toulouse", "Bordeaux", "Marseille", "Lyon", "Paris"
# ]
