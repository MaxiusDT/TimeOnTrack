import matplotlib.pyplot as plt
import networkx as nx

def get_station():
    # Dictionary to store the stations
    stations_dict = {}

    with open('./timetables.csv', 'r', encoding='utf-8') as file:
        next(file)  # Ignore the first line (header)

        for line in file:
            # Remove leading and trailing whitespaces
            line = line.strip()

            # Debug print
            print(f"Ligne brute lue : {line}")

            # Check if the line is empty
            if line.count('\t') != 2:
                print(f"Erreur : Ligne mal formatée {line}")
                continue

            # Split the line into trip_id, trajet and travel time
            trip_id, trajet, travel_time = line.split('\t')

            # Remove quotes and convert travel time to integer
            travel_time = travel_time.strip().replace('\"', '')
            travel_time = int(travel_time)

            # Split the trajet into departure and arrival stations
            stations = trajet.split(" - ")

            if len(stations) != 2:
                print(f"Erreur : Format de trajet incorrect {trajet}")
                continue

            departure, arrival = stations

            # Add data to dictionary
            stations_dict[trip_id] = {
                'departure': departure,
                'arrival': arrival,
                'duration': travel_time
            }

    return stations_dict

stations = get_station()

# Print the result
for trip_id, data in stations.items():
    print(f"Trip ID: {trip_id}, Départ: {data['departure']}, Arrivée: {data['arrival']}, Durée: {data['duration']}")

# Function to create the graph
def create_graph(stations):
    G = nx.Graph()

    for trip_id, data in stations.items():
        departure = data['departure']
        arrival = data['arrival']
        duration = data['duration']
        
        # Add an edge between the departure and arrival stations
        if G.has_edge(departure, arrival):
            G[departure][arrival]['weight'] += duration
        else:
            G.add_edge(departure, arrival, weight=duration)

    return G

# Create the graph from the data
G = create_graph(stations)

# Visualization of the graph
def draw_graph(G):
    pos = nx.spring_layout(G, seed=7)  # positions for all nodes - seed for reproducibility

    # Get edges based on their weight
    elarge = [(u, v) for (u, v, d) in G.edges(data=True) if d["weight"] > 100]
    esmall = [(u, v) for (u, v, d) in G.edges(data=True) if d["weight"] <= 100]

    # Draw the nodes
    nx.draw_networkx_nodes(G, pos, node_size=700)

    # Draw the edges
    nx.draw_networkx_edges(G, pos, edgelist=elarge, width=6)
    nx.draw_networkx_edges(G, pos, edgelist=esmall, width=3, alpha=0.5, edge_color="b", style="dashed")

    # Node labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_family="sans-serif")

    # Edge weight labels
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels)

    plt.title("Graphe des trajets de trains")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

# Function to find the shortest path using Dijkstra's algorithm
def find_shortest_path(G, source, target):
    try:
        path = nx.dijkstra_path(G, source, target)
        path_length = nx.dijkstra_path_length(G, source, target)
        print(f"Chemin le plus court de {source} à {target} : {path} avec une durée totale de {path_length}")
        return path, path_length
    except nx.NetworkXNoPath:
        print(f"Aucun chemin trouvé entre {source} et {target}.")
        return None, None
    except nx.NodeNotFound as e:
        print(e)
        return None, None

# Draw the graph
draw_graph(G)

# Example of using the Dijkstra algorithm
source_station = "Gare de Lons-le-Saunier"  # Change this to your source station
target_station = "Gare de Lyon-Perrache"    # Change this to your target station
find_shortest_path(G, source_station, target_station)