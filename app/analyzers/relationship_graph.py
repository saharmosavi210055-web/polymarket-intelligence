import networkx as nx
import pandas as pd

from app.analytics.relationship_graph import build_graph

ranking = pd.read_csv(
    "data/narrative_ranking.csv"
)

graph = build_graph(ranking)

nx.write_gexf(
    graph,
    "data/narrative_graph.gexf"
)

print(graph.number_of_nodes())
print(graph.number_of_edges())