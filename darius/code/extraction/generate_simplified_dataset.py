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
cities = [
    "Abancourt", "Abbeville", "Agen", "Aillevillers", "Aiton-Salle-Polyvalente", "Aix-Gare-Routière",
    "Aix-en-Provence", "Aix-les-Bains-le-Revard", "Albens", "Albert", "Albertville", "Albi-Ville",
    "Alençon", "Allamps-Esat", "Altkirch", "Alès", "Ambert", "Ambérieu-en-Bugey", "Amiens",
    "Ancenis", "Ancizes-St-Georges-Bour", "Andelot", "Angers-St-Laud", "Angoulême", "Annecy",
    "Annemasse", "Annonay-Gare-Route", "Antibes", "Arcachon", "Arches", "Argentan", "Argentine",
    "Argenton-sur-Creuse", "Arras", "Arvant", "Aubagne", "Aubenas-Pl.-de-la-Paix",
    "Aubigny-sur-Nere-Mail", "Auch", "Audun-le-Roman", "Aulnoye Aymeries",
    "Aurillac", "Autun", "Auxerre-St-Gervais", "Auxonne", "Avallon", "Avesnes", "Avignon-Centre",
    "Avignon-TGV", "Ax-les-Thermes", "Bar-le-Duc", "Bar-sur-Aube",
    "Barenton-sur-Serre", "Baroncourt", "Barr", "Bas-Monistrol", "Basel-SBB",
    "Bayel-Eglise", "Bayonne", "Beauvais-Gare-SNCF", "Bedous", "Belfort-Ville",
    "Bellegarde-s-V. Gare", "Benfeld", "Bening", "Bergerac", "Berthelming-Mairie",
    "Besançon-Franche-Comté", "Besançon-Mouillère", "Beslé", "Bettembourg", "Bidos", "Biel",
    "Biganos-Facture", "Bitche", "Bitche-Camp", "Bitche-Quartier-Driant", "Blois-Chambord",
    "Bléré-la-Croix", "Bois-d'Oingt-Centre", "Bonneville", "Bordeaux-St-Jean", "Bort-les-Orgues",
    "Boulogne Ville", "Bourg-Achard Champ de F", "Bourg-St-Maurice", "Bourg-en-Bresse",
    "Bourg-en-Bresse Gare R", "Bourges", "Bourges-Gare-Routière", "Bourgoin-Jallieu", "Boussens",
    "Bouxwiller-Babenhausen", "Bouxwiller-Schattenmann", "Bouzonville", "Boën", "Breil-sur-Roya",
    "Bresse-Claudel", "Bressuire", "Brest", "Briançon", "Bricon", "Brignais",
    "Brioude", "Brioude-Lycée-Lafayette", "Briouze", "Brive-la-Gaillarde", "Brou",
    "Bruyères", "Bruyères Chanzy Gare", "Bréauté-Beuzeville", "Bueil", "Busigny",
    "Bussang", "Buswiller-Eglise", "Buzançais", "Bédarieux", "Béthune", "Béziers",
    "Caen", "Cahors", "Calais Fréthun", "Calais Ville", "Callac", "Cambo-les-Bains",
    "Cambrai Ville", "Cannes", "Cannes-la-Bocca", "Capdenac", "Carcassonne", "Carhaix",
    "Carmaux", "Carnoules", "Carpentras", "Castelnaudary", "Castelsarrasin", "Castres",
    "Cavaillon", "Cerbère", "Cercy-la-Tour", "Cernay", "Cernay",
    "Chagny", "Chalon-sur-Saône", "Chamberry-Jacob", "Chambourg-Chopin",
    "Chambéry-Chal.-les-Eaux", "Chamonix-Mont-Blanc", "Champagne-Ardenne", "Champagnole",
    "Champagnole-PE-Victor", "Chantonnay", "Charleroi Sud", "Charleville-Mézières",
    "Charmes", "Chartres", "Chartres-Gare-Routière", "Chatellerault",
    "Chatillon-Mail", "Chauffailles-Gambetta", "Chaumont", "Chaumont-sur-Tharonne",
    "Chedde", "Cherbourg", "Chinon", "Chinon-Lycée-Rabelais", "Cholet", "Châlons-en-Champagne",
    "Château-Gaillard", "Château-Renault", "Château-Thierry", "Château-du-Loir",
    "Châteaubriant", "Châteaubriant", "Châteaudun",
    "Châteauroux", "Châteauroux-Charmilles",
    "Châteauroux-L-Giraudoux", "Châteauroux-Ly-B-Pascal", "Châteauroux-Lycée-Agric",
    "Clamecy", "Clelles-Mairie", "Clelles-Mens", "Clermont-Ferrand",
    "Clermont-de-l'Oise", "Clion-sur-Indre", "Clisson", "Cluses", "Colmar",
    "Colomiers", "Comines", "Commentry", "Communay-Stade", "Compiègne",
    "Condat-le-Lardin", "Conflans-Jarny", "Connerré-Beillé", "Contrexéville", "Coppet",
    "Corbigny", "Corcieux Le Conti", "Cormery", "Cosne-sur-Loire", "Courtalain-Centre",
    "Courtalain-St-Pellerin", "Coutances", "Coutras", "Creil",
    "Creutzwald G.R.", "Crépy-en-Valois", "Culmont-Chalindrey", "Culoz", "Damblain Eglise",
    "Dax", "Decize", "Delle", "Delémont", "Die", "Diemeringen", "Dieppe", "Digoin",
    "Dijon-Porte-Neuve", "Dijon-Ville", "Dinan", "Dives-Cabourg", "Dol", "Dole-Ville",
    "Dompierre-Halte-Rout.", "Dormans", "Douai", "Dourdan",
    "Dreux", "Droué", "Dunkerque", "Durtol-Nohanent", "Egletons", "Eguzon",
    "Elbeuf-St-Aubin", "Entzheim-Aéroport", "Epernay", "Epierre-St-Léger", "Epinal",
    "Erstein", "Esvres", "Etang", "Etaples Le Touquet",
    "Ettendorf-Pl,-de-L'ecol", "Evian-les-Bains", "Evreux", "Eymoutiers-Vassiviere",
    "Felletin-Gare", "Feurs", "Figeac", "Firminy", "Fismes",
    "Flers", "Foix", "Font-Romeu-Odeillo-Via", "Forbach", "Fougères", "Franois",
    "Frasne", "Freiburg-Breisgau", "Frohmuhl", "Fécamp",
    "Fénétrange", "Gannat", "Gap", "Gardanne", "Genève", "Gien", "Givet",
    "Givors-Ville", "Gramat", "Grandris-Centre", "Granville", "Grasse", "Grenoble",
    "Grenoble-Gare-Routière", "Guingamp", "Guéret",
    "Lyon-Gorge-de-Loup", "Lyon-Part-Dieu", "Lyon-Part-Dieu-Gare-Rou",
    "Lyon-Perrache", "Lyon-Perrache", "Lyon-St-Paul", "Lyon-St-Paul-Quai-Bondy",
    "Lyon-St-Paul-la-Feuilée", "Macau", "Manosque-Gréoux", "Mantes-la-Jolie",
    "Marle-sur-Serre", "Marmande", "Marvejols",
    "Massiac-Blesle", "Maubeuge", "Mauriac", "Mauriac-Lycée-Cortat", "Mauzé",
    "Mazamet", "Mende", "Menton", "Meroux", "Messac-Guipry", "Milan", "Mirecourt",
    "Modane", "Molsheim", "Mommenheim", "Munster", "Muret", "Mussidan",
    "Mutzig-Passage-A-Niveau", "Mâcon-Loché-TGV", "Mâcon-Ville", "Namur", "Nancy",
    "Nantes", "Narbonne", "Neuchâtel", "Neufchateau-Lp", "Neufchâteau",
    "Neuilly-lès-Dijon", "Neussargues", "Neuwiller-R.-Bouxwiller",
    "Nevers", "Nevers-Le-Banlay", "Nexon", "Nice-Ville", "Niederbronn",
    "Niort", "Nogent-le-Rotrou", "Nogent-sur-Seine", "Noirétable", "Normandie",
    "Nort-sur-Erdre", "Nouan-le-Fuzelier", "Nouzonville", "Nîmes", "Obermodern",
    "Obernai", "Objat", "Offenburg", "Oissel", "Oloron-Ste-Marie", "Orange", "Orléans",
    "Oyonnax", "Pagny-sur-Moselle", "Paimpol", "Pamiers", "Paray-le-Monial",
    "Paris-Gare-du-Nord", "Paris-Austerlitz", "Paris-Bercy", "Paris-Est",
    "Paris-Gare-de-Lyon", "Paris-Montparnasse",
    "Paris-St-Lazare", "Pau", "Pauillac",
    "Perpignan", "Persan-Beaumont", "Pessac",
    "Pierrelatte", "Plouaret-Trégor", "Poitiers", "Poitiers-Gare-Routière", "Poligny",
    "Pompadour", "Pont-Audemer-Gare-SNCF", "Pont-St-Vincent", "Pont-de-Beauvoisin",
    "Pont-d-Dore", "Pontarlier", "Pontgibaud-Ville", "Pontorson-Mt-St-Michel",
    "Pornic", "Port-Bou", "Port-Boulet", "Port-de-Piles", "Poule-Mairie",
    "Prissé-la-Charrière", "Privas-Cours-du-Palais", "Puyoô", "Périgueux", "Quillan",
    "Quimper", "Quimperlé", "Raedersheim", "Rambervillers", "Redon", "Reignac", "Reignac-Bourg-Du-Fau", "Reims",
    "Remiremont", "Rennes", "Rethel", "Retiers", "Revigny",
    "Ribeauville-Gare-Routiè", "Ribécourt", "Riom-Châtel-Guyon",
    "Riquewihr-Poste", "Rives", "Roanne",
    "Roanne-Gare-Routière", "Rochefort", "Rodange", "Rodez", "Roeschwoog",
    "Rolleville", "Romans-Bourg-de-Péage", "Romilly-sur-Seine",
    "Romorantin-Blanc-Argent", "Romorantin-Lycée-de-F",
    "Rosporden", "Rothau", "Rouen-Gare-Routière", "Rouen-Rive-Droite",
    "Routot-Place-de-mairie", "Royan", "Rue", "Rumilly", "Rémilly", "Saales",
    "Sablé-sur-Sarthe", "Saillat-Chassenon", "Sain-Bel",
    "Saint-Claude", "Saint-Cyprien-Arènes", "Saint-Etienne-Chtx GR"
    "Saintes", "Salbris", "Sancerre-Porte-Cesar",
    "Sarlat", "Sarralbe", "Sarre-Union", "Sarrebourg",
    "Sarrebourg-Abri-Phalsbo", "Sarrebourg-Hôpital",
    "Sarrebourg-LP-Messmer", "Sarreguemines", "Sathonay-Rillieux", "Saumur",
    "Savenay", "Saverne",
    "Sedan", "Sedan-Place-Calonne", "Sens", "Serquigny",
    "Seurre", "Sisteron", "Sospel", "Souillac",
    "St-Aignan-Lep", "St-Aignan-Noyers", "St-Aignan-Pl-Wilson",
    "St-Amand-Montrond-Orval", "St-André-le-Gaz", "St-Brieuc",
    "St-Chély-d'Apcher", "St-Denis-près-Martel", "St-Dizier",
    "St-Dié-des-Vosges", "St-Eloy", "St-Eloy-les-Mines-Lycée",
    "St-Emilion", "St-Etienne-du-Rouvray", "St-Florian", "St-Gervais-Mairie",
    "St-Gervais-L-B-Le-Fayet", "St-Gervais-SP", "St-Gervais-La-Prette",
    "St-Gilles-Croix-de-Vie", "St-Jean-Pied-de-Port",
    "St-Jean-de-Bassel-Eglis", "St-Junien",
    "St-Just-SNCF", "St-Louis-57-Incliné", "St-Lô", "St-Malo", "St-Marcellin",
    "St-Mariens-St-Yzan"
]

# Fonction pour prétraiter le texte
def preprocess_text(text):
    # Remplacer les espaces multiples par un seul espace
    text = re.sub(r'\s+', ' ', text)
    # Trim
    text = text.strip()
    return text

# Fonction pour trouver les villes dans une phrase
def find_cities_in_phrase(phrase, cities_set):
    # Créer une regex qui gère les noms de villes, y compris les espaces et les caractères spéciaux
    cities_escaped = [re.escape(city) for city in cities_set]
    # Regex pour matcher les villes, sans inclure la condition de délimitation de mots (\b)
    regex = r'(?<!\S)(' + '|'.join(cities_escaped) + r')(?!\S)'
    return re.findall(regex, phrase, flags=re.IGNORECASE)

# Templates de phrases pour chaque catégorie de verbes
templates = {
    "A": [
        "{verb} de {departure} à {destination}",
        "{verb} depuis {departure} vers {destination}",
        "{verb} à partir de {departure} en direction de {destination}",
    ],
    "B": [
        "{verb} {destination} depuis {departure}",
        "{verb} {destination} à partir de {departure}",
        "{verb} {destination} en direction de {departure}",
    ],
    "C": [
        "{verb} {departure} vers {destination}",
        "{verb} {departure} à {destination}",
        "{verb} {departure} en direction de {destination}",
    ]
}

# Fonction pour choisir un template basé sur la catégorie
def choose_template(category):
    return random.choice(templates.get(category, templates["A"]))

# Fonction principale de génération de dataset
def generate_dataset(output_file, sentences=20000):
    with open(output_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["sentenceID", "phrase", "departure", "destination"])
        
        sentence_id = 1

        # Préparer un ensemble pour accélérer la recherche des villes
        cities_set = set(cities)
    
        # Génération de phrases valides
        for _ in range(sentences):
            verb_entry = random.choice(verbs)
            verb = verb_entry[0].strip()
            category = verb_entry[1]
            
            # Sélectionner les villes
            departure_city = random.choice(cities)
            destination_city = random.choice(cities)
            while destination_city.lower() == departure_city.lower():
                destination_city = random.choice(cities)
            
            # Choisir un template basé sur la catégorie du verbe
            template = choose_template(category)
            
            # Construire la phrase
            phrase = template.format(
                verb=verb,
                departure=departure_city,
                destination=destination_city,
            )
            
            # Prétraitement
            phrase = preprocess_text(phrase)
            
            # Extraire les villes mentionnées dans la phrase pour les labels
            cities_in_phrase = find_cities_in_phrase(phrase, cities_set)
            
            # Définir les labels
            departure_label = cities_in_phrase[0] if len(cities_in_phrase) > 0 else ""
            destination_label = cities_in_phrase[1] if len(cities_in_phrase) > 1 else ""
            
            writer.writerow([
                sentence_id,
                phrase,
                departure_label,
                destination_label,
            ])
            sentence_id += 1
    
# Exécution de la génération de dataset
generate_dataset('extraction/final_simplified_dataset.csv', sentences=20000)
print("Dataset généré avec succès")