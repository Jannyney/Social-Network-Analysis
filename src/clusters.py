import pandas as pd
import networkx as nx
from networkx.algorithms.community import greedy_modularity_communities
import os

# Set up paths
CAST_PATH = "casts.csv"
RESULT_PATH = "../results/clusters.txt"

# Ensure results folder exists
os.makedirs("../results", exist_ok=True)

# Load data
df = pd.read_csv(CAST_PATH, sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])

# Clean data: remove missing or empty actor names
df = df.dropna(subset=["actor"])
df = df[df["actor"].str.strip() != ""]

# Build the graph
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

# Detect communities using greedy modularity method
communities = list(greedy_modularity_communities(G_largest))

# Write results
with open(RESULT_PATH, "w", encoding="utf-8") as f:
    f.write(f"Number of communities detected: {len(communities)}\n\n")
    for i, community in enumerate(communities[:5]):  # Save top 5 only
        f.write(f"Community {i+1} (size {len(community)}):\n")
        f.writelines([f"{actor}\n" for actor in list(community)[:10]])  # Print top 10 actors
        f.write("\n")
