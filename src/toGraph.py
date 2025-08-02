import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from itertools import combinations

# Load cast data
df = pd.read_csv("casts.csv", sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])

# Filter for movies with 5 or fewer actors
movie_actor_counts = df.groupby("movie_id")["actor"].count()
short_movies = movie_actor_counts[movie_actor_counts <= 5].index
df_subset = df[df["movie_id"].isin(short_movies)]

# Build graph
G = nx.Graph()
for movie_id, group in df_subset.groupby("movie_id"):
    actors = group["actor"].tolist()
    for actor1, actor2 in combinations(actors, 2):
        if G.has_edge(actor1, actor2):
            G[actor1][actor2]["weight"] += 1
        else:
            G.add_edge(actor1, actor2, weight=1)

# Get top 50 actors by degree centrality
centrality = nx.degree_centrality(G)
top_50 = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:50]
top_actors = [actor for actor, _ in top_50]

# Draw subgraph of top 50 actors and their connections
subgraph = G.subgraph(top_actors)
plt.figure(figsize=(12, 10))
pos = nx.spring_layout(subgraph, k=0.5, seed=42)
nx.draw(subgraph, pos, node_size=1000, node_color='skyblue', edge_color='gray', with_labels=False)
nx.draw_networkx_labels(subgraph, pos, font_size=10, font_color='black')
plt.title("Top 50 Actors by Degree Centrality")
plt.tight_layout()
plt.savefig("../results/subset_movie_cast_network.png")
plt.show()
