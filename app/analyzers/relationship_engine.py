import pandas as pd
import networkx as nx
from pathlib import Path

DATA = Path("data")

print("\nRELATIONSHIP ENGINE")
print("=" * 50)

# ==========================================================
# Load
# ==========================================================

df = pd.read_csv(DATA / "intelligence.csv")

# ==========================================================
# Build Graph
# ==========================================================

G = nx.Graph()

# اضافه کردن نودها
for _, row in df.iterrows():

    G.add_node(

        row["Narrative"],

        score=float(row["Score"]),

        momentum=float(row["Momentum (%)"]),

        confidence=float(row["Confidence"]),

        rating=row["Final Rating"]

    )

# ساخت ارتباط بین نریتیوهای مشابه
for i in range(len(df)):

    for j in range(i + 1, len(df)):

        a = df.iloc[i]
        b = df.iloc[j]

        score_diff = abs(a["Score"] - b["Score"])
        mom_diff = abs(a["Momentum (%)"] - b["Momentum (%)"])

        # هرچه اختلاف کمتر باشد، ارتباط بیشتر است
        similarity = 100 - score_diff - mom_diff * 10

        if similarity >= 60:

            G.add_edge(

                a["Narrative"],

                b["Narrative"],

                weight=round(similarity, 2)

            )

# ==========================================================
# Save
# ==========================================================

output = DATA / "narrative_graph.gexf"

nx.write_gexf(G, output)

print(f"Nodes : {G.number_of_nodes()}")
print(f"Edges : {G.number_of_edges()}")

print("\nSaved:")
print(output)