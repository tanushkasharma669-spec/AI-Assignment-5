# Knowledge Graph - Movies Domain
# Uses networkx to build and query a simple graph
# Nodes: Movies, Directors, Actors, Genres
# Relationships: DIRECTED, ACTED_IN, BELONGS_TO

import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Build the graph ──────────────────────────────────────────────────────────

def build_graph():
    G = nx.DiGraph()

    # --- Nodes (type label stored as attribute) ---
    movies = [
        "Inception", "The Dark Knight", "Interstellar",
        "Parasite", "Avengers: Endgame", "The Matrix"
    ]
    directors = ["Christopher Nolan", "Bong Joon-ho", "Anthony & Joe Russo", "Wachowski Sisters"]
    actors    = ["Leonardo DiCaprio", "Christian Bale", "Matthew McConaughey",
                 "Song Kang-ho", "Robert Downey Jr.", "Keanu Reeves"]
    genres    = ["Sci-Fi", "Thriller", "Action", "Drama"]

    for m in movies:    G.add_node(m, type="Movie")
    for d in directors: G.add_node(d, type="Director")
    for a in actors:    G.add_node(a, type="Actor")
    for g in genres:    G.add_node(g, type="Genre")

    # --- Relationships (edge label stored as attribute) ---
    directed = [
        ("Christopher Nolan",         "Inception",            "DIRECTED"),
        ("Christopher Nolan",         "The Dark Knight",      "DIRECTED"),
        ("Christopher Nolan",         "Interstellar",         "DIRECTED"),
        ("Bong Joon-ho",              "Parasite",             "DIRECTED"),
        ("Anthony & Joe Russo",       "Avengers: Endgame",    "DIRECTED"),
        ("Wachowski Sisters",         "The Matrix",           "DIRECTED"),
    ]
    acted = [
        ("Leonardo DiCaprio",  "Inception",            "ACTED_IN"),
        ("Christian Bale",     "The Dark Knight",      "ACTED_IN"),
        ("Matthew McConaughey","Interstellar",          "ACTED_IN"),
        ("Song Kang-ho",       "Parasite",             "ACTED_IN"),
        ("Robert Downey Jr.",  "Avengers: Endgame",    "ACTED_IN"),
        ("Keanu Reeves",       "The Matrix",           "ACTED_IN"),
        ("Leonardo DiCaprio",  "Inception",            "ACTED_IN"),   # already there, no dupe in graph
    ]
    genre_edges = [
        ("Inception",           "Sci-Fi",    "BELONGS_TO"),
        ("Inception",           "Thriller",  "BELONGS_TO"),
        ("The Dark Knight",     "Action",    "BELONGS_TO"),
        ("The Dark Knight",     "Thriller",  "BELONGS_TO"),
        ("Interstellar",        "Sci-Fi",    "BELONGS_TO"),
        ("Interstellar",        "Drama",     "BELONGS_TO"),
        ("Parasite",            "Thriller",  "BELONGS_TO"),
        ("Parasite",            "Drama",     "BELONGS_TO"),
        ("Avengers: Endgame",   "Action",    "BELONGS_TO"),
        ("The Matrix",          "Sci-Fi",    "BELONGS_TO"),
        ("The Matrix",          "Action",    "BELONGS_TO"),
    ]

    for src, dst, rel in directed + acted + genre_edges:
        G.add_edge(src, dst, relation=rel)

    return G


# ── Query functions ──────────────────────────────────────────────────────────

def who_directed(G, movie):
    directors = [n for n in G.predecessors(movie)
                 if G.nodes[n].get("type") == "Director"]
    if directors:
        print(f"  Director of '{movie}': {directors[0]}")
    else:
        print(f"  No director found for '{movie}'")

def movies_by_director(G, director):
    films = [n for n in G.successors(director)
             if G.nodes[n].get("type") == "Movie"]
    print(f"  Movies directed by '{director}': {films if films else 'None found'}")

def actor_movies(G, actor):
    films = [n for n in G.successors(actor)
             if G.nodes[n].get("type") == "Movie"]
    print(f"  Movies featuring '{actor}': {films if films else 'None found'}")

def movies_by_genre(G, genre):
    films = [n for n in G.predecessors(genre)
             if G.nodes[n].get("type") == "Movie"]
    print(f"  '{genre}' movies: {films if films else 'None found'}")

def genre_of_movie(G, movie):
    genres = [n for n in G.successors(movie)
              if G.nodes[n].get("type") == "Genre"]
    print(f"  Genres of '{movie}': {genres if genres else 'None found'}")

def all_relations(G, node):
    out_edges = [(node, v, G[node][v]['relation']) for v in G.successors(node)]
    in_edges  = [(u, node, G[u][node]['relation']) for u in G.predecessors(node)]
    print(f"\n  All relationships for '{node}':")
    for u, v, r in out_edges + in_edges:
        print(f"    {u}  --[{r}]-->  {v}")


# ── Visualisation ────────────────────────────────────────────────────────────

# colour each node type differently
NODE_COLORS = {
    "Movie":    "#4A90D9",
    "Director": "#E87040",
    "Actor":    "#5BAD6F",
    "Genre":    "#B07FD4",
}

def draw_graph(G):
    plt.figure(figsize=(16, 10))
    plt.title("Movie Knowledge Graph", fontsize=16, fontweight="bold", pad=20)

    pos = nx.spring_layout(G, seed=42, k=2.2)

    colors = [NODE_COLORS.get(G.nodes[n].get("type", ""), "#aaaaaa") for n in G.nodes()]
    sizes  = [2200 if G.nodes[n].get("type") == "Movie" else 1600 for n in G.nodes()]

    nx.draw_networkx_nodes(G, pos, node_color=colors, node_size=sizes, alpha=0.92)
    nx.draw_networkx_labels(G, pos, font_size=7.5, font_weight="bold")

    edge_labels = {(u, v): d["relation"] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edges(G, pos, edge_color="#888888",
                           arrows=True, arrowsize=18,
                           connectionstyle="arc3,rad=0.08",
                           width=1.4, alpha=0.75)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels,
                                 font_size=6, label_pos=0.35)

    # legend
    legend = [mpatches.Patch(color=c, label=t) for t, c in NODE_COLORS.items()]
    plt.legend(handles=legend, loc="upper left", fontsize=9)

    plt.axis("off")
    plt.tight_layout()
    plt.savefig("knowledge_graph.png", dpi=150, bbox_inches="tight")
    print("\n  Graph saved as 'knowledge_graph.png'")
    plt.show()


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    G = build_graph()

    print("=" * 52)
    print("        MOVIE KNOWLEDGE GRAPH")
    print("=" * 52)
    print(f"\n  Nodes : {G.number_of_nodes()}")
    print(f"  Edges : {G.number_of_edges()}")

    print("\n── Basic Queries ──────────────────────────────────")
    who_directed(G, "Inception")
    who_directed(G, "Parasite")

    movies_by_director(G, "Christopher Nolan")
    movies_by_director(G, "Wachowski Sisters")

    actor_movies(G, "Leonardo DiCaprio")
    actor_movies(G, "Keanu Reeves")

    movies_by_genre(G, "Sci-Fi")
    movies_by_genre(G, "Thriller")

    genre_of_movie(G, "The Dark Knight")
    genre_of_movie(G, "Interstellar")

    print("\n── Deep Query (all edges for one node) ────────────")
    all_relations(G, "Christopher Nolan")
    all_relations(G, "Inception")

    print("\n── Drawing graph ... ───────────────────────────────")
    draw_graph(G)


if __name__ == "__main__":
    main()