import pandas as pd
import networkx as nx
from itertools import combinations
from node2vec import Node2Vec
import matplotlib.pyplot as plt

# Step 1: Load the cast data
df = pd.read_csv("casts.csv", sep=';', header=None, names=["movie_id", "title", "actor", "role_type", "role_desc"])

# Step 2: Drop rows with NaN actors (this is crucial)
df = df.dropna(subset=["actor"])

# Step 3: Filter movies with max 5 actors
movie_actor_counts = df.groupby('title').size()
movies_with_few_actors = movie_actor_counts[movie_actor_counts <= 5].index
filtered_df = df[df['title'].isin(movies_with_few_actors)]

# Step 4: Initialize graph
G = nx.Graph()

# Step 5: Add edges between all actor pairs
for movie_id, group in filtered_df.groupby("movie_id"):
    actors = group["actor"].dropna().tolist()  # double check no NaNs here
    for actor1, actor2 in combinations(actors, 2):
        if actor1 == actor2:
            continue  # skip self-loops
        if G.has_edge(actor1, actor2):
            G[actor1][actor2]["weight"] += 1
        else:
            G.add_edge(actor1, actor2, weight=1)

# Step 6: Clean any NaN nodes (paranoia step)
G.remove_nodes_from([n for n in G if pd.isna(n)])

# Step 7: Run Node2Vec
node2vec = Node2Vec(G, dimensions=64, walk_length=30, num_walks=200, workers=1)  # use 1 worker to simplify debugging
model = node2vec.fit()

# Save embeddings
with open("../results/actor_embeddings.txt", "w", encoding='utf-8') as f:
    for actor in G.nodes:
        vec = model.wv[actor]
        f.write(f"{actor} {' '.join(map(str, vec))}\n")

# Save basic visualization (first 2 dims only)
plt.figure(figsize=(10, 8))
for actor in list(G.nodes)[:200]:
    vec = model.wv[actor]
    plt.scatter(vec[0], vec[1], color='blue', s=15, alpha=0.6)
    plt.text(vec[0], vec[1], actor, fontsize=7, alpha=0.6)

plt.title("Node2Vec Embedding (First 2 Dimensions)")
plt.tight_layout()
plt.savefig("../results/actor_embeddings_plot.png", dpi=300)
plt.show()
