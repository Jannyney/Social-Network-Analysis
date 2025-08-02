import pandas as pd
import networkx as nx
import os

# Set up paths
CAST_PATH = "casts.csv"
RESULT_PATH = "../results/kevin_bacon_numbers.txt"
KEY_ACTOR = "Kevin Bacon"  # You can change this to any other actor

# Ensure results folder exists
os.makedirs("../results", exist_ok=True)

# Load and clean data
df = pd.read_csv(CAST_PATH, sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])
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

# Compute Kevin Bacon numbers (shortest paths from key actor)
if KEY_ACTOR in G_largest:
    distances = nx.single_source_shortest_path_length(G_largest, KEY_ACTOR)
else:
    print(f"[!] Key actor '{KEY_ACTOR}' not found in graph.")
    distances = {}

# Save results
with open(RESULT_PATH, "w", encoding="utf-8") as f:
    if not distances:
        f.write(f"[!] Key actor '{KEY_ACTOR}' not found in graph.\n")
    else:
        f.write(f"Kevin Bacon numbers (distance from '{KEY_ACTOR}'):\n")
        sorted_distances = sorted(distances.items(), key=lambda x: x[1])
        for actor, dist in sorted_distances:
            f.write(f"{actor}: {dist}\n")

        # Summary statistics
        f.write("\nSummary:\n")
        f.write(f"Total reachable actors: {len(distances)}\n")
        f.write(f"Max distance: {max(distances.values())}\n")
        avg = sum(distances.values()) / len(distances)
        f.write(f"Average distance: {avg:.2f}\n")
