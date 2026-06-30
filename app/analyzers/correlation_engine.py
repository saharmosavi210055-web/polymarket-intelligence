import pandas as pd

from app.analytics.correlation_engine import build_correlation

# ==========================================================
# LOAD
# ==========================================================

df = pd.read_csv("data/intelligence.csv")

# ==========================================================
# BUILD CORRELATION
# ==========================================================

corr = build_correlation(df)

# ==========================================================
# SAVE
# ==========================================================

corr.to_csv(
    "data/correlation_matrix.csv",
    index=True
)

# ==========================================================
# CONSOLE
# ==========================================================

print("\nCORRELATION ENGINE")
print("=" * 40)
print(corr)

print("\nSaved:")
print("data/correlation_matrix.csv")