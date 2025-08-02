#  Social Network Analysis of Movie Casts

This project performs a social network analysis on a dataset of movie casts, using actors as nodes and co-appearances in movies as edges.

---

##  Dataset Description

- **Source**: Preprocessed CSV from [`cernoch/movies`](https://github.com/cernoch/movies)
- **Structure**: Each row represents an actor in a movie.
- **Format**:
  - Movie ID
  - Movie Title
  - Actor Name
  - Role Type
  - Role Description

---
##  General Dataset Statistics

- **Number of nodes (actors):** 16,385  
- **Number of edges (collaborations):** 141,371  
- **Density of the graph:** 0.00105  
- **Number of connected components:** 350  

_These values were computed using NetworkX and are available in `../results/general_stats.txt`._



##  Top Key Players (Centrality Measures)

### Top actors by **Degree Centrality**:
| Actor | Score |
|-------|-------|
| s a | 0.2040 |
| Humphrey Bogart | 0.0251 |
| John Carradine | 0.0222 |
| James Stewart | 0.0215 |
| Peter Lorre | 0.0208 |

### Top actors by **Closeness Centrality**:
| Actor | Score |
|-------|-------|
| s a | 0.5134 |
| John Carradine | 0.3986 |
| John Gielgud | 0.3974 |
| Charlton Heston | 0.3969 |
| Henry Fonda | 0.3969 |

### Top actors by **Betweenness Centrality**:
| Actor | Score |
|-------|-------|
| s a | 0.4416 |
| Vincent Price | 0.0110 |
| Humphrey Bogart | 0.0093 |
| Jack Nicholson | 0.0092 |
| John Carradine | 0.0092 |

> Full results available in `../results/top_key_players.txt`

---

##  Clusters / Communities

Using **Greedy Modularity Optimization**, we identified **302 communities**.

###  Sample Communities

**Community 1** (size: 5,249)
- Samuel L. Jackson  
- Michael Chaban  
- Ross Malinger  
- Tim Roth  
- Ron Eldridge  

**Community 2** (size: 3,806)
- Tab Hunter  
- Ann Todd  
- Van Heflin  
- Vince Barnett  
- Murvyn Vrye  

**Community 3** (size: 2,411)
- Anouk Aimée  
- Marcello Mastroianni  
- Jerzy Radziwilowicz  
- Norman Bird  
- Michele Baumgartner  

> Full results available in `../results/clusters.txt`

---

##  Kevin Bacon Number Analysis
The **Kevin Bacon number** measures the "distance" between an actor and Kevin Bacon based on shared movie appearances. It originates from the concept of **Six Degrees of Separation**, which suggests that any two people are connected by no more than six steps. In this case, the steps are movies in which actors have co-starred.

---

##  How Kevin Bacon Numbers Work

- **Kevin Bacon number of 0**: Kevin Bacon himself has a number of 0, as there is no distance between him and himself.
- **Kevin Bacon number of 1**: Actors who have appeared in a movie alongside Kevin Bacon.
- **Kevin Bacon number of 2**: Actors who have appeared in a movie with someone who has worked with Kevin Bacon.
- **And so on**: The numbers increase for actors who are further away in the network.

---

Using Kevin Bacon as the source node:

- **Direct connections (distance = 1)**: Joe Pesci, Meryl Streep, Gary Oldman, etc.
- **Maximum distance**: 6
- **Average distance**: 2.83
- **Total reachable actors**: 15,101 / 16,385

##  Top Actors by Kevin Bacon Number

### 🔹 **Top Actors with the Lowest Bacon Number (1)**:
These actors are directly connected to Kevin Bacon, meaning they appeared in a movie with him:
- **Joe Pesci**
- **Meryl Streep**
- **Gary Oldman**
- **Tommy Lee Jones**
- **Burt Reynolds**

###  **Top Actors with the Highest Bacon Number (6)**:
These actors are the furthest from Kevin Bacon in terms of movie collaborations, requiring six steps to connect:
- **Marguerite Schön**
- **Hannah Ralph**
- **Haren Chatterjee**
- **Robert Castle**
- **Barbara Dennek**

---

This result confirms the **“Six Degrees of Kevin Bacon”** theory.

---

Visualization of the Actor Network
----------------------------------

### Objective

The purpose of the visualization is to provide a clear and intuitive understanding of the structure of the actor collaboration network. Given the size and density of the full network, a subset of the data was selected to enable meaningful visual interpretation.

### Full Graph Complexity

The full graph consists of **16,385 nodes** and **141,371 edges**, resulting in a highly dense and interconnected structure. Due to this complexity:

*   Node labels become unreadable due to overlap.
    
*   Layout algorithms struggle to position nodes effectively.
    
*   The overall structure lacks clarity, making analysis via visual inspection impractical.
      

### Subgraph Visualization Approach

To address the limitations of full-graph rendering, a focused subgraph was created based on the following criteria:

*   Only movies with **five or fewer actors** were included.
    
*   From this filtered set, **degree centrality** was computed for all actors.
    
*   The **top 50 actors** based on degree centrality were selected.
    
*   A **subgraph** was extracted consisting of these top actors and their direct connections.
    

This subgraph offers a manageable and interpretable subset of the actor network while preserving significant structural features such as centrality and clustering.

### Visualization Details

*   **Nodes** represent actors.
    
*   **Edges** represent co-appearances in the same movie.
    
*   **Node layout** uses a force-directed algorithm (spring\_layout) to position closely connected nodes near each other.
    
*   **Labels** are applied only to the top 50 nodes by degree centrality to enhance readability.
    
*   **Node color**: Sky blue.
    
*   **Edge color**: Gray.
    

The visualization was generated using **NetworkX** and **Matplotlib**, and saved as ../results/subset_movie_cast_network.png.

#### Example Output:

In the resulting graph:

*   Highly connected actors (e.g., s a, Marlon Brando, Robert Duvall) are positioned centrally.
    
*   Peripheral nodes (e.g., Robert Ryan, Walter Matthau) have fewer connections within this subgraph.
    
*   Small clusters of frequent collaborators emerge naturally based on co-appearances in smaller cast films.


Graph Embeddings
##  Steps & Methods

### 1. Graph Construction
- Nodes represent **actors**
- Undirected edges are added between actors who appeared in the same movie
- Edge weights represent the number of shared movies

### 2. Subgraph Filtering
- To simplify visualization, we select a **subset** of the full graph:
  - Only include movies with **≤ 5 actors**
- This helps focus on small, possibly more meaningful actor groups


### 3. Graph Embedding (Node2Vec)
- Learn 64-dimensional vector representations of each actor using **Node2Vec**
- Embeddings allow for:
  - **Similarity search**: Find actors with similar collaboration patterns
  - **Dimensionality reduction**: Visualize in 2D (via PCA or raw embedding)

### 4. Output
- Embeddings saved in `../results/actor_embeddings.txt`
- 2D visualization saved as `../results/actor_embeddings_plot.png`
`

##  Example Findings
- Actors are clustered by co-appearance patterns, often revealing genre-based or recurring-collaboration structures
- Outliers often represent actors with few or unique connections
- Example:
  - **Sophia Loren** and **Jean Gabin** appear in an isolated cluster, likely reflecting international collaborations


 Reflections & Future Work
----------------------------

###  Issues During Design/Implementation

*   **Graph Complexity & Scalability**:The full actor graph (16k+ nodes, 140k+ edges) posed challenges for both computation and visualization. Standard layout algorithms (e.g., spring layout) struggled with convergence, and labeling nodes was impractical due to severe overlap.
    
*   **Data Quality & Ambiguity**:Some actors were listed with generic or ambiguous names (e.g., “s a”), which skewed centrality results. Disambiguation of such entries was not performed in this project but would improve accuracy.
    
*   **Memory Limitations**:Embedding large graphs using Node2Vec and computing centrality for all nodes strained system memory, necessitating batching and subgraph sampling for tractability.
    
*   **Community Detection Limitations**:Although Greedy Modularity Optimization was used, it doesn’t scale well to massive graphs. Results can also be sensitive to component size and sparsity.
    

###  Ideas for Extensions & Improvements

*   **Actor Disambiguation**:Implement fuzzy matching or integrate additional metadata (e.g., birthdate, filmography) to distinguish between actors with similar or truncated names.
    
*   **Temporal Analysis**:Add a time dimension by analyzing how actor collaborations evolved over decades. This would allow dynamic graph visualizations and time-aware centrality metrics.
    
*   **Genre-Based Subnetworks**:Partition the network by movie genre to reveal how collaboration patterns differ between drama, comedy, action, etc.
    
*   **Role-Based Weighting**:Assign weights to edges based on role type (lead, supporting, cameo) for a richer, more nuanced network.
    
*   **Actor Similarity Recommendation System**:Use learned embeddings (from Node2Vec) to build a content-based recommendation model suggesting actors with similar collaboration histories.
    
*   **Geographical Analysis**:Combine the dataset with country-of-origin info for actors or movies to study international vs. domestic collaboration trends.