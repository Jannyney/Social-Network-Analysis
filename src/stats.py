import pandas as pd
import networkx as nx
from itertools import combinations
from collections import defaultdict
import matplotlib.pyplot as plt
import os
from node2vec import Node2Vec



# Load data
df = pd.read_csv("casts.csv", sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])

# Build the graph
G = nx.Graph()
for movie_id, group in df.groupby("movie_id"):
    actors = group["actor"].tolist()
    for a1, a2 in combinations(actors, 2):
        if G.has_edge(a1, a2):
            G[a1][a2]["weight"] += 1
        else:
            G.add_edge(a1, a2, weight=1)

# General statistics
num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()
density = nx.density(G)
components = list(nx.connected_components(G))
num_components = len(components)
largest_component = max(components, key=len)
G_largest = G.subgraph(largest_component).copy()

with open("../results/general_stats.txt", "w") as f:
    f.write(f"Number of nodes: {num_nodes}\n")
    f.write(f"Number of edges: {num_edges}\n")
    f.write(f"Density: {density:.5f}\n")
    f.write(f"Number of connected components: {num_components}\n")

# Centrality Measures
degree_centrality = nx.degree_centrality(G_largest)
closeness_centrality = nx.closeness_centrality(G_largest)
betweenness_centrality = nx.betweenness_centrality(G_largest)

def top_n(dictionary, n=10):
    return sorted(dictionary.items(), key=lambda x: x[1], reverse=True)[:n]

top_degree = top_n(degree_centrality)
top_closeness = top_n(closeness_centrality)
top_betweenness = top_n(betweenness_centrality)

with open("../results/top_key_players.txt", "w") as f:
    f.write("Top actors by Degree Centrality:\n")
    f.writelines([f"{a}: {s:.4f}\n" for a, s in top_degree])
    f.write("\nTop actors by Closeness Centrality:\n")
    f.writelines([f"{a}: {s:.4f}\n" for a, s in top_closeness])
    f.write("\nTop actors by Betweenness Centrality:\n")
    f.writelines([f"{a}: {s:.4f}\n" for a, s in top_betweenness])

