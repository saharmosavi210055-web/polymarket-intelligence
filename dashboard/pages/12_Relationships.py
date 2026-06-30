import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from pathlib import Path

from utils.cache import get_intelligence
from components.footer import footer

# =====================================================
# Header
# =====================================================

st.title("🕸 Narrative Relationship Graph")

st.caption("Relationship Network Between Narratives")

st.divider()

DATA = Path("data")

# =====================================================
# Load Graph
# =====================================================

graph_file = DATA / "narrative_graph.gexf"

if graph_file.exists():

    G = nx.read_gexf(graph_file)

else:

    intel = get_intelligence()

    if intel.empty:

        st.warning("No intelligence data found.")

        st.stop()

    G = nx.Graph()

    # ---------------------------------------------
    # Nodes
    # ---------------------------------------------

    for _, row in intel.iterrows():

        G.add_node(

            row["Narrative"],

            score=row["Score"]

        )

    # ---------------------------------------------
    # Relationships
    # ---------------------------------------------

    rows = intel.reset_index(drop=True)

    for i in range(len(rows)):

        for j in range(i + 1, len(rows)):

            diff = abs(

                rows.loc[i, "Score"]

                -

                rows.loc[j, "Score"]

            )

            if diff < 10:

                G.add_edge(

                    rows.loc[i, "Narrative"],

                    rows.loc[j, "Narrative"]

                )

# =====================================================
# Node Size
# =====================================================

sizes = []

for node in G.nodes():

    score = G.nodes[node].get("score", 30)

    try:

        score = float(score)

    except:

        score = 30

    sizes.append(score * 25)

# =====================================================
# Draw
# =====================================================

fig = plt.figure(figsize=(12, 8))

pos = nx.spring_layout(

    G,

    seed=42

)

nx.draw_networkx(

    G,

    pos,

    with_labels=True,

    node_size=sizes,

    font_size=9,

    edge_color="gray"

)

st.pyplot(fig)

# =====================================================
# Summary
# =====================================================

st.divider()

c1, c2 = st.columns(2)

c1.metric(

    "Narratives",

    len(G.nodes)

)

c2.metric(

    "Relationships",

    len(G.edges)

)

st.caption(

    "Node size is proportional to Narrative Score."

)

footer()