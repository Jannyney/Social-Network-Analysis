import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from node2vec import Node2Vec
import os

# Paths
CAST_PATH = "casts.csv"
IMG_DIR = "../results/images"

os.makedirs("../results", exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

# Load and clean data
df = pd.read_csv(CAST_PATH, sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])
df = df.dropna(subset=["actor"])
df = df[df["actor"].str.strip() != ""]

# Build graph
G = nx.Graph()
for movie_id, group in df.groupby("movie_id"):
    actors = group["actor"].tolist()
    for i in range(len(actors)):
        for j in range(i + 1, len(actors)):
            a1, a2 = actors[i], actors[j]
            if G.has_edge(a1, a2):
                G[a1][a2]["weight"] += 1
            else:
                G.add_edge(a1, a2, weight=1)

# Use the largest connected component
largest_cc = max(nx.connected_components(G), key=len)
G_largest = G.subgraph(largest_cc).copy()

# ---------------------------------------------
#  Visualization: Top Degree Centrality Nodes
# ---------------------------------------------

centrality = nx.degree_centrality(G_largest)
top_nodes = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:20]
top_labels = {node: f"{node}\n({centrality[node]:.2f})" for node, _ in top_nodes}

plt.figure(figsize=(14, 10))
pos = nx.spring_layout(G_largest, k=0.1, seed=42)
nx.draw_networkx_nodes(G_largest, pos, node_size=20, alpha=0.3)
nx.draw_networkx_nodes(G_largest, pos, nodelist=top_labels.keys(), node_size=300, node_color='red')
nx.draw_networkx_labels(G_largest, pos, labels=top_labels, font_size=8)
plt.title("Top Actors by Degree Centrality")
plt.axis("off")
plt.tight_layout()
plt.savefig(f"{IMG_DIR}/top_degree_centrality.png")
plt.close()

