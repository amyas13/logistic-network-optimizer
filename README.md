# Optimisation de réseau logistique — Python

Projet réalisé en cours d'algorithmique à l'ESEO Paris.
L'idée : modéliser un réseau d'entrepôts sous forme de graphe et tester différents algos pour trouver les meilleurs trajets.

## Ce que fait le projet

**Gestion du réseau**
- ajouter / supprimer des entrepôts et des routes

**Analyse des trajets**
- trouver tous les chemins entre deux points (DFS)
- calculer le chemin le moins cher
- voir quelles routes sont les plus empruntées

**Algorithmes**
- Dijkstra (via NetworkX)
- Bellman-Ford (implémenté à la main)
- comparaison des deux résultats

**Planification**
- trouver l'entrepôt le plus central du réseau
- simuler la fermeture d'un entrepôt et voir l'impact

## Installation

```bash
pip install networkx matplotlib
```

## Utilisation

```bash
python logistic_network.py
```

Le graphe s'affiche à la fin avec le chemin optimal en rouge.

## Exemple de sortie

```
===== SERIE 3 =====
Dijkstra     : ['A', 'C', 'D', 'E'] cout = 55
Bellman-Ford : ['A', 'C', 'D', 'E'] cout = 55
meme resultat pour les deux
```

## Stack

Python, NetworkX, Matplotlib
