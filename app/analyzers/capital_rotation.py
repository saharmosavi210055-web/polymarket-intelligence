import pandas as pd

from app.core.rotation import RotationEngine

# =====================================================
# Load Ranking
# =====================================================

df = pd.read_csv("data/narrative_ranking.csv")

# =====================================================
# Rotation Engine
# =====================================================

engine = RotationEngine(df)

rotation = engine.calculate()

rotation.to_csv(
    "data/capital_rotation.csv",
    index=False
)

events = engine.rotation_events()

events.to_csv(
    "data/capital_rotation_events.csv",
    index=False
)

# =====================================================
# Output
# =====================================================

print("\nCAPITAL ROTATION")
print("=" * 90)

print(rotation[[
    "Narrative",
    "Rotation Index",
    "Rotation State",
    "Capital Flow",
    "Leadership",
    "Confidence"
]])

print("\nSaved: data/capital_rotation.csv")
print("Saved: data/capital_rotation_events.csv")