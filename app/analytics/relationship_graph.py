import pandas as pd
import networkx as nx


def build_graph(df):

    G = nx.Graph()

    for _, row in df.iterrows():

        G.add_node(

            row["Narrative"],

            score=row["Score"]

        )

    nodes = list(df["Narrative"])

    for i in range(len(nodes)):

        for j in range(i + 1, len(nodes)):

            score_i = df.iloc[i]["Score"]
            score_j = df.iloc[j]["Score"]

            similarity = 100 - abs(score_i - score_j)

            if similarity >= 85:

                G.add_edge(

                    nodes[i],

                    nodes[j],

                    weight=round(similarity, 2)

                )

    return G