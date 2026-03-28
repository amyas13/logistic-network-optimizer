import networkx as nx
import matplotlib.pyplot as plt

# reseau[u][v] = cout pour aller de u vers v
reseau = {
    "A": {"B": 10, "C": 20},
    "B": {"D": 15},
    "C": {"D": 5},
    "D": {"E": 30},
    "E": {"A": 25},
}

# ---- SERIE 1 : gestion du reseau ----

def ajouter_entrepot(reseau, nom):
    if nom in reseau:
        print("entrepot deja existant")
    else:
        reseau[nom] = {}
        print("entrepot", nom, "ajoute")

def supprimer_entrepot(reseau, nom):
    if nom not in reseau:
        print("entrepot introuvable")
        return
    del reseau[nom]
    for u in reseau:
        if nom in reseau[u]:
            del reseau[u][nom]
    print("entrepot", nom, "supprime")

def ajouter_route(reseau, source, destination, cout):
    reseau[source][destination] = cout
    print("route", source, "->", destination, "ajoutee, cout:", cout)

def supprimer_route(reseau, source, destination):
    if destination in reseau[source]:
        del reseau[source][destination]
        print("route supprimee")
    else:
        print("route inexistante")


# ---- SERIE 2 : analyse des trajets ----

def tous_les_chemins(reseau, source, destination):
    # parcours DFS pour trouver tous les chemins possibles
    resultats = []

    def dfs(sommet, chemin, visites):
        if sommet == destination:
            resultats.append(list(chemin))
            return
        for voisin in reseau.get(sommet, {}):
            if voisin not in visites:
                visites.add(voisin)
                chemin.append(voisin)
                dfs(voisin, chemin, visites)
                chemin.pop()
                visites.discard(voisin)

    dfs(source, [source], {source})
    return resultats

def cout_chemin(reseau, chemin):
    total = 0
    for i in range(len(chemin) - 1):
        total += reseau[chemin[i]][chemin[i+1]]
    return total

def chemin_minimal(reseau, source, destination):
    chemins = tous_les_chemins(reseau, source, destination)
    meilleur = chemins[0]
    for c in chemins:
        if cout_chemin(reseau, c) < cout_chemin(reseau, meilleur):
            meilleur = c
    return meilleur, cout_chemin(reseau, meilleur)

def routes_les_plus_utilisees(reseau, source, destination):
    chemins = tous_les_chemins(reseau, source, destination)
    compteur = {}
    for chemin in chemins:
        for i in range(len(chemin) - 1):
            arete = (chemin[i], chemin[i+1])
            compteur[arete] = compteur.get(arete, 0) + 1
    return compteur


# ---- SERIE 3 : algorithmes d'optimisation ----

def dijkstra(reseau, source, destination):
    G = nx.DiGraph()
    for u in reseau:
        for v in reseau[u]:
            G.add_edge(u, v, weight=reseau[u][v])
    chemin = nx.dijkstra_path(G, source, destination, weight='weight')
    distance = nx.dijkstra_path_length(G, source, destination, weight='weight')
    return chemin, distance

def bellman_ford(reseau, source):
    # implementation manuelle de bellman-ford
    distances = {s: float('inf') for s in reseau}
    predecesseurs = {s: None for s in reseau}
    distances[source] = 0

    for i in range(len(reseau) - 1):
        for u in reseau:
            for v in reseau[u]:
                if distances[u] + reseau[u][v] < distances[v]:
                    distances[v] = distances[u] + reseau[u][v]
                    predecesseurs[v] = u

    # reconstruction du chemin
    chemin = []
    sommet = list(reseau.keys())[-1]
    while sommet is not None:
        chemin.append(sommet)
        sommet = predecesseurs[sommet]
    chemin.reverse()
    return distances, chemin

def comparer(reseau, source, destination):
    chemin_d, cout_d = dijkstra(reseau, source, destination)
    distances_bf, chemin_bf = bellman_ford(reseau, source)
    print("Dijkstra     :", chemin_d, "cout =", cout_d)
    print("Bellman-Ford :", chemin_bf, "cout =", distances_bf[destination])
    if cout_d == distances_bf[destination]:
        print("meme resultat pour les deux")


# ---- SERIE 4 : planification ----

def entrepot_le_plus_central(reseau):
    G = nx.DiGraph()
    for u in reseau:
        for v in reseau[u]:
            G.add_edge(u, v, weight=reseau[u][v])
    scores = {}
    for source in reseau:
        somme = 0
        for destination in reseau:
            if source != destination and nx.has_path(G, source, destination):
                somme += nx.dijkstra_path_length(G, source, destination, weight='weight')
        scores[source] = somme
    central = min(scores, key=lambda x: scores[x])
    print("scores :", scores)
    print("entrepot le plus central :", central)
    return central

def reorganiser_routes(reseau):
    routes = [(u, v, reseau[u][v]) for u in reseau for v in reseau[u]]
    routes.sort(key=lambda x: x[2], reverse=True)
    print("routes les plus couteuses :")
    for u, v, cout in routes:
        print(" ", u, "->", v, ": cout", cout)

def simuler_fermeture(reseau, entrepot):
    copie = {u: dict(reseau[u]) for u in reseau if u != entrepot}
    for u in copie:
        copie[u].pop(entrepot, None)
    print("reseau apres fermeture de", entrepot, ":")
    for u in copie:
        print(" ", u, ":", copie[u])
    return copie


# ---- visualisation ----

def visualiser(reseau, chemin_optimal=None):
    G = nx.DiGraph()
    for u in reseau:
        for v in reseau[u]:
            G.add_edge(u, v, weight=reseau[u][v])

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=1500)
    nx.draw_networkx_labels(G, pos, font_size=12)
    nx.draw_networkx_edges(G, pos, arrows=True, arrowsize=20,
                           connectionstyle='arc3,rad=0.1')
    poids = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=poids)

    if chemin_optimal:
        aretes = [(chemin_optimal[i], chemin_optimal[i+1])
                  for i in range(len(chemin_optimal) - 1)]
        nx.draw_networkx_edges(G, pos, edgelist=aretes,
                               edge_color='red', width=3,
                               arrows=True, arrowsize=25,
                               connectionstyle='arc3,rad=0.1')

    plt.title("reseau logistique")
    plt.axis('off')
    plt.savefig("network.png", dpi=150)
    plt.show()


# ---- main ----

print("===== SERIE 1 =====")
ajouter_entrepot(reseau, "F")
ajouter_route(reseau, "F", "B", 8)
print("reseau :", reseau)
supprimer_route(reseau, "F", "B")
supprimer_entrepot(reseau, "F")
print("reseau apres suppressions :", reseau)

print("\n===== SERIE 2 =====")
chemins = tous_les_chemins(reseau, "A", "E")
print("tous les chemins A -> E :", chemins)
meilleur, cout = chemin_minimal(reseau, "A", "E")
print("chemin minimal :", meilleur, "cout =", cout)
print("routes les plus utilisees :", routes_les_plus_utilisees(reseau, "A", "E"))

print("\n===== SERIE 3 =====")
chemin_d, dist_d = dijkstra(reseau, "A", "E")
print("dijkstra A -> E :", chemin_d, "cout =", dist_d)
comparer(reseau, "A", "E")

print("\n===== SERIE 4 =====")
entrepot_le_plus_central(reseau)
reorganiser_routes(reseau)
simuler_fermeture(reseau, "C")

chemin_opt, _ = chemin_minimal(reseau, "A", "E")
visualiser(reseau, chemin_opt)
