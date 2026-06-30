from datetime import datetime
from pathlib import Path

import pandas as pd

DATA = Path("data")

ranking = pd.read_csv(DATA / "narrative_ranking.csv")
signals = pd.read_csv(DATA / "narrative_signals.csv")
forecast = pd.read_csv(DATA / "narrative_forecast.csv")
money = pd.read_csv(DATA / "money_flow.csv")
intel = pd.read_csv(DATA / "narrative_intelligence.csv")

today = datetime.now().strftime("%Y-%m-%d")

report = []

report.append("# POLYMARKET DAILY INTELLIGENCE REPORT")
report.append("")
report.append(f"Date: **{today}**")
report.append("")
report.append("---")
report.append("")

# ==========================================================
# Executive Summary
# ==========================================================

top = ranking.iloc[0]

report.append("## Executive Summary")
report.append("")

report.append(f"Top Narrative : **{top['Narrative']}**")
report.append(f"Composite Score : **{top['Score']:.2f}**")

try:
    report.append(
        f"Confidence : **{top['Confidence']:.1f}%**"
    )
except:
    pass

report.append("")

# ==========================================================
# Leaderboard
# ==========================================================

report.append("## Top Narratives")
report.append("")

for _, row in ranking.head(10).iterrows():

    report.append(
        f"{int(row['Rank'])}. "
        f"**{row['Narrative']}** "
        f"(Score {row['Score']:.2f})"
    )

report.append("")
report.append("---")
report.append("")

# ==========================================================
# Signals
# ==========================================================

report.append("## Active Signals")
report.append("")

for _, row in signals.iterrows():

    report.append(
        f"- **{row['Narrative']}** → {row['Signal']}"
    )

report.append("")
report.append("---")
report.append("")

# ==========================================================
# Forecast
# ==========================================================

report.append("## Forecast")
report.append("")

for _, row in forecast.iterrows():

    report.append(
        f"- **{row['Narrative']}** : {row['Forecast']}"
    )

report.append("")
report.append("---")
report.append("")

# ==========================================================
# Money Flow
# ==========================================================

report.append("## Capital Flow")
report.append("")

for _, row in money.head(10).iterrows():

    report.append(
        f"- **{row['Narrative']}** : "
        f"{row['Flow']}"
    )

report.append("")
report.append("---")
report.append("")

# ==========================================================
# Intelligence
# ==========================================================

report.append("## Intelligence Notes")
report.append("")

for _, row in intel.iterrows():

    report.append(
        f"### {row['Narrative']}"
    )

    report.append(
        f"- Trend : {row['Trend']}"
    )

    report.append(
        f"- Risk : {row['Risk']}"
    )

    report.append(
        f"- Drivers : {row['Drivers']}"
    )

    report.append(
        f"- Forecast : {row['Forecast']}"
    )

    report.append("")

# ==========================================================
# Save
# ==========================================================

text = "\n".join(report)

output = DATA / "executive_report.md"

with open(
    output,
    "w",
    encoding="utf-8"
) as f:

    f.write(text)

print()
print("=" * 70)
print("EXECUTIVE REPORT")
print("=" * 70)

print(text[:1500])

print()
print(f"Saved: {output}")