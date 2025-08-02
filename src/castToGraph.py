import pandas as pd
import networkx as nx
from itertools import combinations

# Step 1: Load the cast data
df = pd.read_csv("casts.csv", sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])

# Step 2: Initialize graph
G = nx.Graph()

# Step 3: Group by movie and add edges between all actor pairs
for movie_id, group in df.groupby("movie_id"):
    actors = group["actor"].tolist()
    for actor1, actor2 in combinations(actors, 2):
        if G.has_edge(actor1, actor2):
            G[actor1][actor2]["weight"] += 1  # Optional: track co-appearances
        else:
            G.add_edge(actor1, actor2, weight=1)

# Step 4: Save graph to file
nx.write_edgelist(G, "../results/actor_graph.edgelist")
nx.write_gexf(G, "../results/actor_graph.gexf")  # for use in Gephi
nx.write_graphml(G, "../results/actor_graph.graphml")  # for compatibility with other tools
